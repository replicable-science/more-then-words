#!/usr/bin/env python3
"""Rebuild the 40 measurement columns and write data/pitches_measures.csv.

Run from the package folder:

    python prep/rebuild_pitch_measures.py
    python prep/rebuild_pitch_measures.py --merge

The first command rebuilds the measurements, checks them against data/pitches.csv,
and writes data/pitches_measures.csv. The second command does no rebuilding: it
joins data/pitches_coded.csv and data/pitches_measures.csv on subsegment_id and
writes data/pitches.csv, which is the file run_all.py reads.

The coded file holds the 11 columns this script does not rebuild: subsegment_id,
vid_id, random_half, funding_success, pitch_success, race, founder_count,
n_active_speakers, dress_formality, industry_cat, gender.

Inputs in this package:
  data/presenter.csv
  data/inputs/mediaflow/per_frame/body_frames.parquet
  data/inputs/mediaflow/per_frame/voice_chunks.parquet
  data/inputs/mediaflow/per_frame/voice_asr.csv

Also required, and not required by run_all.py:
  spaCy en_core_web_lg (word-vector axes and the number count) and wordfreq
  spaCy en_core_web_sm (Analytic score and NRC emotion counts)
  vaderSentiment (whole-pitch VADER, one score on the joined transcript)
  NRC-VAD lexicon and NRC Emotion Lexicon. Put them in verbal/lexicons/
  (see verbal/lexicons/README.md) or pass --nrc-vad and --nrc-emotion.
  In this study checkout the NRC-VAD file is also read from ../data/.

Rules, copied from the study pipeline and from the checks that already match:
  * Vocal and visual energy, and word energy, are a global min-max of the
    five-second chunk scores, then the mean of those normalized chunks.
    Thirds use the chunk midpoint against that pitch's voice-chunk span.
  * Visual energy averages every face in the chunk window. Joy, smile,
    positive face, and the mouth-opening residual use the presenting founder only.
  * Vocal dominance and word valence are means of the raw chunk scores.
  * Word valence and word energy use NRC-VAD on overlapping transcript text,
    tokens matched by the regular expression \\b[a-zA-Z]+\\b.
  * Loughran-McDonald rates sum the segment counts already on voice_asr.csv.
    A third is blank when that third has no words. Segment thirds use the
    same voice-chunk span; a segment before the first chunk is left out,
    and a segment past the last chunk stays in the last third.
  * Whole-pitch VADER is one score on the segments joined with spaces.
  * The two composites are z((z(VADER) + z(Loughran-McDonald) + z(NRC)) / 3)
    with the sample standard deviation.

Known weakness, kept so the stored traction scores reproduce: the retailer
list contains the bare words "target", "amazon", "nike", and "crate", so
"target market" counts as distribution.
"""
import argparse
import csv
import glob
import json
import os
import re
import sys

import numpy as np
import pandas as pd
import statsmodels.api as sm

MEASURES = [
    "arousal_visual_norm", "arousal_visual_norm_t1", "arousal_visual_norm_t2", "arousal_visual_norm_t3",
    "face_artic_free", "face_joy_pf", "face_smile_au_pf", "face_valence_pf",
    "arousal_vocal_norm", "arousal_vocal_norm_t1", "arousal_vocal_norm_t2", "arousal_vocal_norm_t3",
    "dominance_vocal",
    "arousal_text_norm", "arousal_text_norm_t1", "arousal_text_norm_t2", "arousal_text_norm_t3",
    "valence_text",
    "w_vader_neg", "w_vader_pos",
    "w_lm_neg", "w_lm_pos",
    "w_lm_neg_t1", "w_lm_neg_t2", "w_lm_neg_t3",
    "w_lm_pos_t1", "w_lm_pos_t2", "w_lm_pos_t3",
    "w_nrc_negative", "w_nrc_positive", "w_nrc_joy",
    "Analytic",
    "verbal_enthusiasm_axis", "mission_vs_commercial_axis",
    "numbers_per100", "traction_score_0to5", "ask_usd", "any_revenue_figure",
    "comp_negative_z", "comp_positive_z",
]

# Column order of data/pitches.csv. The coded columns come first.
CODED = [
    "subsegment_id", "vid_id", "random_half", "funding_success", "pitch_success",
    "race", "founder_count", "n_active_speakers", "dress_formality", "industry_cat", "gender",
]
PITCH_COLUMNS = CODED + [
    "arousal_visual_norm", "arousal_visual_norm_t1", "arousal_visual_norm_t2", "arousal_visual_norm_t3",
    "face_artic_free", "face_joy_pf", "face_smile_au_pf", "face_valence_pf",
    "arousal_vocal_norm", "arousal_vocal_norm_t1", "arousal_vocal_norm_t2", "arousal_vocal_norm_t3",
    "arousal_text_norm", "arousal_text_norm_t1", "arousal_text_norm_t2", "arousal_text_norm_t3",
    "w_vader_neg", "w_lm_neg", "w_nrc_negative", "comp_negative_z",
    "w_vader_pos", "w_lm_pos", "w_nrc_positive", "comp_positive_z",
    "w_nrc_joy", "Analytic", "verbal_enthusiasm_axis", "numbers_per100", "traction_score_0to5",
    "mission_vs_commercial_axis", "ask_usd", "any_revenue_figure", "dominance_vocal", "valence_text",
    "w_lm_neg_t1", "w_lm_neg_t2", "w_lm_neg_t3", "w_lm_pos_t1", "w_lm_pos_t2", "w_lm_pos_t3",
]
MEASURE_COLUMNS = [c for c in PITCH_COLUMNS if c not in CODED]
assert set(MEASURES) == set(MEASURE_COLUMNS)

TOK = re.compile(r"\b[a-zA-Z]+\b")


def first(*patterns):
    for p in patterns:
        hits = sorted(glob.glob(p))
        if hits:
            return hits[0]
    return None


def load_vad(path):
    lex = {}
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f):
            if i == 0 and line.lower().startswith("word"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 4 and parts[0]:
                lex[parts[0].lower()] = (float(parts[1]), float(parts[2]))
    return lex


def load_emotion(path):
    if path.endswith(".json"):
        with open(path, encoding="utf-8") as f:
            return {k.lower(): set(v) for k, v in json.load(f).items()}
    emo = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) == 3 and parts[2].strip() == "1":
                emo.setdefault(parts[0].lower(), set()).add(parts[1])
    return emo


def minmax(s):
    return (s - s.min()) / (s.max() - s.min())


def pitch_mean(chunks, col):
    return chunks.groupby("sid")[col].mean()


def third_mean(chunks, col, k):
    return chunks.loc[chunks.third == k].groupby("sid")[col].mean()


def windows(voice, body, asr, lex):
    """Chunk scores, then the pitch means. lex is word -> (valence, arousal) or None."""
    voice = voice.sort_values(["sid", "t_start_s"])
    body = body.sort_values(["sid", "t_s"])
    asr = asr.sort_values(["sid", "t_start_s"])
    body_g = {sid: g for sid, g in body.groupby("sid", sort=False)}
    asr_g = {sid: g for sid, g in asr.groupby("sid", sort=False)}
    rows = []
    for sid, ch in voice.groupby("sid", sort=False):
        t0 = float(ch.t_start_s.min())
        t1 = float(ch.t_end_s.max())
        width = (t1 - t0) / 3.0
        fr = body_g.get(sid)
        if fr is not None:
            ts = fr.t_s.to_numpy()
            bv = fr.valence.to_numpy()
            ba = fr.arousal.to_numpy()
        segs = asr_g.get(sid)
        if segs is not None:
            ss = segs.t_start_s.to_numpy()
            se = segs.t_end_s.to_numpy()
            texts = segs.text.tolist()
        for a, b, vv, va, vd in zip(
            ch.t_start_s.to_numpy(), ch.t_end_s.to_numpy(),
            ch.vad_valence.to_numpy(), ch.vad_arousal.to_numpy(), ch.vad_dominance.to_numpy(),
        ):
            if fr is None or len(fr) == 0:
                visual_a = np.nan
            else:
                i0 = np.searchsorted(ts, a, side="left")
                i1 = np.searchsorted(ts, b, side="left")
                visual_a = np.nanmean(ba[i0:i1]) if i1 > i0 else np.nan
            if lex is None or segs is None:
                tv = ta = np.nan
            else:
                if len(segs):
                    hit = np.where((ss < b) & (se > a))[0]
                    text = " ".join(str(texts[i]) for i in hit if isinstance(texts[i], str) and str(texts[i]).strip())
                else:
                    text = ""
                words = TOK.findall(text.lower())
                scored = [lex[w] for w in words if w in lex]
                if scored:
                    tv = float(np.mean([h[0] for h in scored]))
                    ta = float(np.mean([h[1] for h in scored]))
                else:
                    tv = ta = np.nan
            rel = ((a + b) / 2.0) - t0
            third = 1 if rel < width else 2 if rel < 2 * width else 3
            rows.append((sid, third, va, vd, visual_a, tv, ta))
    ck = pd.DataFrame(rows, columns=["sid", "third", "va", "vd", "ba", "tv", "ta"])
    ck["va_n"] = minmax(ck.va)
    ck["ba_n"] = minmax(ck.ba)
    ck["ta_n"] = minmax(ck.ta)
    out = pd.DataFrame({"subsegment_id": ck.sid.unique()})
    out = out.set_index("subsegment_id")
    out["arousal_vocal_norm"] = pitch_mean(ck, "va_n")
    out["dominance_vocal"] = pitch_mean(ck, "vd")
    out["arousal_visual_norm"] = pitch_mean(ck, "ba_n")
    out["arousal_text_norm"] = pitch_mean(ck, "ta_n")
    out["valence_text"] = pitch_mean(ck, "tv")
    for k in (1, 2, 3):
        out[f"arousal_vocal_norm_t{k}"] = third_mean(ck, "va_n", k)
        out[f"arousal_visual_norm_t{k}"] = third_mean(ck, "ba_n", k)
        out[f"arousal_text_norm_t{k}"] = third_mean(ck, "ta_n", k)
    return out


def lm_and_vader(asr, voice):
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

    span = voice.groupby("sid").agg(t0=("t_start_s", "min"), t1=("t_end_s", "max"))
    g = asr.merge(span, left_on="sid", right_index=True, how="left")
    g["width"] = (g.t1 - g.t0) / 3.0
    g["rel"] = (g.t_start_s + g.t_end_s) / 2.0 - g.t0
    g["third"] = np.where(g.rel < 0, 0, np.where(g.rel < g.width, 1, np.where(g.rel < 2 * g.width, 2, 3)))
    rows = []
    for sid, sub in g.groupby("sid", sort=False):
        row = {"subsegment_id": sid}
        nw = sub.n_words.sum()
        for pol, src in (("neg", "lm_neg"), ("pos", "lm_pos")):
            row[f"w_lm_{pol}"] = 100.0 * sub[src].sum() / nw if nw else np.nan
            for k in (1, 2, 3):
                part = sub[sub.third == k]
                n = part.n_words.sum()
                row[f"w_lm_{pol}_t{k}"] = 100.0 * part[src].sum() / n if n else np.nan
        rows.append(row)
    out = pd.DataFrame(rows).set_index("subsegment_id")
    vader = SentimentIntensityAnalyzer()
    joined = asr.groupby("sid").text.apply(
        lambda s: " ".join(str(x).strip() for x in s if isinstance(x, str) and str(x).strip())
    )
    scores = joined.map(lambda t: vader.polarity_scores(t) if t else {"neg": np.nan, "pos": np.nan})
    out["w_vader_neg"] = scores.map(lambda d: round(d["neg"], 3) if d["neg"] == d["neg"] else np.nan)
    out["w_vader_pos"] = scores.map(lambda d: round(d["pos"], 3) if d["pos"] == d["pos"] else np.nan)
    return out


def face_measures(body, presenter):
    b = body.copy()
    b = b[b.person_id == b.sid.map(presenter)].copy()
    b["smile"] = np.minimum(b.au_AU6, b.au_AU12)
    pf = b.groupby("sid").agg(
        face_joy_pf=("emo_happiness", "mean"),
        face_smile_au_pf=("smile", "mean"),
        face_valence_pf=("valence", "mean"),
    )
    bp = b.dropna(subset=["arousal", "au_AU25", "au_AU26"])
    fit = sm.OLS(bp.arousal, sm.add_constant(bp[["au_AU25", "au_AU26"]])).fit()
    pf["face_artic_free"] = bp.assign(resid=fit.resid).groupby("sid").resid.mean()
    print(f"face: {len(bp):,} presenter frames, {pf.shape[0]} pitches")
    print(f"  mouth-opening regression: const {fit.params['const']:.6f}, AU25 {fit.params['au_AU25']:.6f}, AU26 {fit.params['au_AU26']:.6f}")
    pf.index.name = "subsegment_id"
    return pf


def clean_text(t):
    t = t or ""
    for _ in range(3):
        t = re.sub(r"(\d) (\d{3})\b", r"\1\2", t)
    t = re.sub(r"(\d) %", r"\1%", t)
    t = re.sub(r" -(\w)", r"-\1", t)
    return t


MULT = {
    "k": 1e3, "thousand": 1e3, "grand": 1e3, "m": 1e6, "mil": 1e6, "million": 1e6,
    "b": 1e9, "billion": 1e9,
}
WORDNUM = {
    "a": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
    "eight": 8, "nine": 9, "ten": 10, "half a": 0.5, "quarter of a": 0.25, "twenty": 20,
    "fifty": 50, "hundred": 100, "one hundred": 100, "two hundred": 200, "three hundred": 300,
    "five hundred": 500,
}
MONEY = re.compile(
    r"(?:\$\s?(?P<n1>\d[\d,]*(?:\.\d+)?)\s*(?P<m1>k|thousand|grand|million|mil|m|billion|b)?\b)"
    r"|(?:\b(?P<n2>\d[\d,]*(?:\.\d+)?)\s*(?:(?P<m2>k)\b|(?P<m2b>thousand|million|billion)\s+dollars\b))"
    r"|(?:\b(?P<w3>half a|quarter of a|a|one|two|three|four|five|six|seven|eight|nine|ten|twenty|fifty|one hundred|two hundred|three hundred|five hundred|hundred)\s+(?P<m3>thousand|million|billion)\s*(?:dollars)?)"
    r"|(?:\b(?P<n4>\d[\d,]*(?:\.\d+)?)\s*dollars\b)",
    re.I,
)
ASKCUE = re.compile(
    r"\b(seeking|asking for|ask is|ask today|looking for|we're raising|we are raising|raising|to raise|requesting|presenting (?:today )?a|investment of|in exchange for)\b",
    re.I,
)
TRACTCUE = re.compile(
    r"\b(revenue|sales|sold|in sales|run rate|arr|mrr|profit|profitable|grossed|generated|booked|orders|pre-?orders|earned)\b",
    re.I,
)
RETAIL = (
    r"walmart|target|costco|whole foods|kroger|sprouts|amazon|best buy|home depot|lowe'?s|cvs|walgreens|"
    r"sephora|ulta|nordstrom|macy'?s|bed bath|qvc|hsn|publix|wegmans|safeway|albertsons|trader joe'?s|"
    r"dick'?s sporting|rei\b|petco|petsmart|staples|kohl'?s|jcpenney|tj ?maxx|marshalls|saks|neiman|"
    r"bloomingdale|barnes|gnc|vitamin shoppe|7-eleven|starbucks|h-e-b|meijer|bj'?s|sam'?s club|"
    r"urban outfitters|anthropologie|nike|foot locker|ace hardware|tractor supply|williams-sonoma|crate|"
    r"pottery barn|wayfair|buy buy baby|babies r us|toys r us"
)
PAT = {
    "distribution": r"\b(stores|retailers|retail locations|doors|grocery|supermarkets|distributors|distribution|nationwide|shelves|carried in|sold in|available in)\b",
    "units_users": r"\b\d[\d,]*\+?\s*(units|customers|users|subscribers|downloads|members|orders|clients|students|patients|families|schools|locations|stores|retailers|restaurants|cities|countries|partners|hospitals)\b",
    "growth": r"\b(grew|growth|growing|doubled|tripled|quadrupled|month over month|year over year|mom|yoy)\b",
    "profit": r"\b(profitable|profitability|profit margin|margins?|break[- ]even|cash[- ]flow positive|ebitda)\b",
}


def money_spans(t):
    out = []
    for m in MONEY.finditer(t):
        g = m.groupdict()
        try:
            if g["n1"]:
                v = float(g["n1"].replace(",", "")) * MULT.get((g["m1"] or "").lower(), 1)
            elif g["n2"]:
                v = float(g["n2"].replace(",", "")) * MULT[(g["m2"] or g["m2b"]).lower()]
            elif g["w3"]:
                v = WORDNUM[g["w3"].lower()] * MULT[g["m3"].lower()]
            else:
                v = float(g["n4"].replace(",", ""))
        except Exception:
            continue
        if v >= 100:
            out.append((m.start(), m.end(), v))
    return out


def ask_info(t):
    ms = money_spans(t)
    if not ms:
        return np.nan, 0

    def isval(s, e):
        return bool(re.search(r"valuation|valued at|pre-?money|post-?money|\bcap\b", t[max(0, s - 30):e + 30], re.I))

    cand = [(s, e, v) for s, e, v in ms if not isval(s, e)]
    ask = None
    askpos = None
    for s, e, v in cand:
        if re.match(
            r"\s*(?:in (?:a |an )?(?:convertible note|safe note|safe|equity)\s*)?(?:for|at|in exchange for)\s+(?:a\s+)?\d+(?:\.\d+)?\s*(?:%|percent)",
            t[e:e + 60],
            re.I,
        ):
            ask, askpos = v, s
            break
    if ask is None:
        for c in ASKCUE.finditer(t):
            near = [(s, e, v) for s, e, v in cand if 0 <= s - c.end() <= 40]
            if near:
                ask, askpos = near[0][2], near[0][0]
                break
    if ask is None:
        for s, e, v in cand:
            if re.search(r"convertible note|safe note|\bsafe\b|investment", t[max(0, s - 40):e + 40], re.I):
                ask, askpos = v, s
                break
    tm = sum(1 for s, e, v in cand if s != askpos and TRACTCUE.search(t[max(0, s - 60):e + 40]))
    return (ask if ask else np.nan), tm


def text_codes(full):
    """Number count, ask, traction, and the two word-vector axes. full has subsegment_id and text."""
    import spacy
    from wordfreq import word_frequency

    nlp = spacy.load("en_core_web_lg")
    docs = list(nlp.pipe(full.text.tolist(), batch_size=32))
    rows = []
    for sid, t, d in zip(full.subsegment_id, full.text, docs):
        n = max(sum(x.is_alpha for x in d), 1)
        tl = t.lower()
        ask, tm = ask_info(t)
        c = {k: len(re.findall(p, tl, re.I)) for k, p in PAT.items()}
        retail = len(re.findall(RETAIL, tl, re.I))
        rows.append(dict(
            subsegment_id=sid,
            ask_usd=ask,
            any_revenue_figure=int(tm > 0),
            traction_score_0to5=int(tm > 0) + int(c["units_users"] > 0) + int(c["growth"] > 0) + int(c["profit"] > 0) + int(retail + c["distribution"] > 0),
            numbers_per100=100 * sum(x.like_num or x.ent_type_ in ("MONEY", "PERCENT", "CARDINAL", "QUANTITY") for x in d) / n,
        ))
    T = pd.DataFrame(rows).set_index("subsegment_id")

    def sif(doc, a=1e-3):
        vs, ws = [], []
        for x in doc:
            if x.has_vector and x.is_alpha and not x.is_stop:
                vs.append(x.vector)
                ws.append(a / (a + word_frequency(x.lower_, "en")))
        return np.average(np.array(vs), axis=0, weights=ws) if vs else np.full(300, np.nan)

    D = np.vstack([sif(d) for d in docs])
    u = np.linalg.svd(D, full_matrices=False)[2][0]
    D = D - np.outer(D @ u, u)
    Dn = D / np.linalg.norm(D, axis=1, keepdims=True)
    axes = {
        "verbal_enthusiasm_axis": (
            ["excited", "thrilled", "passionate", "love", "amazing", "incredible", "exciting", "awesome"],
            ["bored", "dull", "boring", "indifferent", "tedious", "mundane", "tired", "uninterested"],
        ),
        "mission_vs_commercial_axis": (
            ["community", "people", "help", "mission", "impact", "planet", "health", "families"],
            ["profit", "revenue", "margin", "sales", "market", "money", "valuation", "return"],
        ),
    }
    for k, (pos, neg) in axes.items():
        ax = np.mean([nlp.vocab[w].vector for w in pos], axis=0) - np.mean([nlp.vocab[w].vector for w in neg], axis=0)
        T[k] = Dn @ (ax / np.linalg.norm(ax))
    return T


I_ = set("i me my mine myself".split())
WE = set("we us our ours ourselves".split())
YOU = set("you your yours yourself yourselves".split())
SHEHE = set("he him his himself she her hers herself".split())
THEY = set("they them their theirs themselves".split())
IPRON = set("it its itself this that these those something anything everything nothing someone anyone everyone nobody somebody anybody everybody what which who whom whose whatever whichever one ones another other others".split())
NEG = set("no not never n't none nothing nobody neither nor nowhere without cannot".split())


def grammar_counts(words):
    c = {
        "g_article": 0, "g_preposition": 0, "g_pron_i": 0, "g_pron_we": 0, "g_pron_you": 0,
        "g_pron_shehe": 0, "g_pron_they": 0, "g_pron_impersonal": 0, "g_auxiliary": 0,
        "g_conjunction": 0, "g_adverb": 0, "g_negation": 0,
    }
    for t in words:
        lo, po = t.lower_, t.pos_
        if lo in ("a", "an", "the"):
            c["g_article"] += 1
        elif po == "ADP":
            c["g_preposition"] += 1
        if lo in I_:
            c["g_pron_i"] += 1
        elif lo in WE:
            c["g_pron_we"] += 1
        elif lo in YOU:
            c["g_pron_you"] += 1
        elif lo in SHEHE:
            c["g_pron_shehe"] += 1
        elif lo in THEY:
            c["g_pron_they"] += 1
        elif lo in IPRON and po in ("PRON", "DET"):
            c["g_pron_impersonal"] += 1
        if po == "AUX":
            c["g_auxiliary"] += 1
        if po in ("CCONJ", "SCONJ"):
            c["g_conjunction"] += 1
        if po == "ADV" and lo not in NEG:
            c["g_adverb"] += 1
        if lo in NEG:
            c["g_negation"] += 1
    return c


def cdi(c, n):
    if n == 0:
        return np.nan
    p = lambda k: 100.0 * c[k] / n
    ppron = sum(p(k) for k in ("g_pron_i", "g_pron_we", "g_pron_you", "g_pron_shehe", "g_pron_they"))
    return 30 + p("g_article") + p("g_preposition") - ppron - p("g_pron_impersonal") - p("g_auxiliary") - p("g_conjunction") - p("g_adverb") - p("g_negation")


def analytic_and_nrc(asr, emo):
    import spacy

    # The parser retags some words. The stored Analytic score uses the tagger
    # with the parser and the named-entity recognizer turned off.
    nlp = spacy.load("en_core_web_sm", disable=["ner", "parser"])
    texts = asr.text.fillna("").astype(str).tolist()
    docs = nlp.pipe(texts, batch_size=64)
    acc = {}
    for sid, n, doc in zip(asr.sid, asr.n_words, docs):
        bucket = acc.setdefault(sid, {"n": 0, "g": None, "negative": 0, "positive": 0, "joy": 0})
        words = [t for t in doc if not t.is_space and not t.is_punct]
        g = grammar_counts(words)
        if bucket["g"] is None:
            bucket["g"] = g
        else:
            for k, v in g.items():
                bucket["g"][k] += v
        bucket["n"] += int(n) if n == n else 0
        if emo is not None:
            for t in words:
                hit = emo.get(t.lower_) or emo.get(t.lemma_.lower())
                if not hit:
                    continue
                if "negative" in hit:
                    bucket["negative"] += 1
                if "positive" in hit:
                    bucket["positive"] += 1
                if "joy" in hit:
                    bucket["joy"] += 1
    rows = []
    for sid, bucket in acc.items():
        n = bucket["n"]
        row = {"subsegment_id": sid, "Analytic": cdi(bucket["g"], n)}
        if emo is not None and n:
            row["w_nrc_negative"] = 100.0 * bucket["negative"] / n
            row["w_nrc_positive"] = 100.0 * bucket["positive"] / n
            row["w_nrc_joy"] = 100.0 * bucket["joy"] / n
        elif emo is not None:
            row["w_nrc_negative"] = row["w_nrc_positive"] = row["w_nrc_joy"] = np.nan
        rows.append(row)
    return pd.DataFrame(rows).set_index("subsegment_id")


def zscore(s):
    s = s.astype(float)
    return (s - s.mean()) / s.std(ddof=1)


def composites(df):
    need = ["w_vader_neg", "w_lm_neg", "w_nrc_negative", "w_vader_pos", "w_lm_pos", "w_nrc_positive"]
    if any(c not in df.columns for c in need):
        return df
    df = df.copy()
    df["comp_negative_z"] = zscore((zscore(df.w_vader_neg) + zscore(df.w_lm_neg) + zscore(df.w_nrc_negative)) / 3.0)
    df["comp_positive_z"] = zscore((zscore(df.w_vader_pos) + zscore(df.w_lm_pos) + zscore(df.w_nrc_positive)) / 3.0)
    return df


def compare(built, stored):
    failed = []
    print(f"\ncomparison with pitches.csv ({len(stored)} pitches)")
    for c in MEASURES:
        if c not in built.columns:
            print(f"  {c:28s} NOT REBUILT")
            failed.append(c)
            continue
        x = built[c].reindex(stored.index).astype(float)
        y = stored[c].astype(float)
        diff = (x - y).abs()
        md = float(np.nanmax(diff.to_numpy())) if diff.notna().any() else 0.0
        bad = ~(np.isclose(x.to_numpy(), y.to_numpy(), rtol=1e-6, atol=1e-6, equal_nan=True))
        both = x.notna() & y.notna()
        r = float(np.corrcoef(x[both], y[both])[0, 1]) if both.sum() > 2 else float("nan")
        flag = "FAIL" if bad.any() else "ok"
        if bad.any():
            failed.append(c)
        print(f"  {c:28s} {flag:4s}  max abs {md:.4g}   mismatches {int(bad.sum()):3d}   r = {r:.6f}")
    return failed


def read_csv_rows(path):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"{path} has no header")
        return list(reader.fieldnames), list(reader)


def write_csv_rows(path, fieldnames, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({c: row.get(c, "") for c in fieldnames})


def merge_pitch_files(coded_path, measures_path, out_path):
    """Join the coded columns and the measurement columns on subsegment_id."""
    coded_cols, coded_rows = read_csv_rows(coded_path)
    measure_cols, measure_rows = read_csv_rows(measures_path)
    missing = [c for c in CODED if c not in coded_cols]
    if missing:
        raise SystemExit(f"{coded_path} is missing {', '.join(missing)}")
    missing = [c for c in ["subsegment_id"] + MEASURE_COLUMNS if c not in measure_cols]
    if missing:
        raise SystemExit(f"{measures_path} is missing {', '.join(missing)}")
    by_id = {}
    for row in measure_rows:
        sid = row["subsegment_id"]
        if sid in by_id:
            raise SystemExit(f"duplicate subsegment_id in {measures_path}: {sid}")
        by_id[sid] = row
    merged = []
    seen = set()
    for row in coded_rows:
        sid = row["subsegment_id"]
        if sid in seen:
            raise SystemExit(f"duplicate subsegment_id in {coded_path}: {sid}")
        seen.add(sid)
        if sid not in by_id:
            raise SystemExit(f"{sid} is in the coded file and not in the measures file")
        joined = {c: row[c] for c in CODED}
        joined.update({c: by_id[sid][c] for c in MEASURE_COLUMNS})
        merged.append(joined)
    extra = sorted(set(by_id) - seen)
    if extra:
        raise SystemExit(f"{len(extra)} pitches are in the measures file and not in the coded file")
    write_csv_rows(out_path, PITCH_COLUMNS, merged)
    print(f"merged {len(merged)} pitches into {out_path}")
    return len(merged)


def format_measure(value):
    if value is None or (isinstance(value, float) and value != value):
        return ""
    if isinstance(value, (int, np.integer)):
        return str(int(value))
    return format(float(value), ".16g")


def write_measures(built, path, stored_rows):
    """Write pitches_measures.csv. Keep a stored cell when the rebuilt value matches it."""
    stored = {row["subsegment_id"]: row for row in stored_rows}
    order = [row["subsegment_id"] for row in stored_rows] if stored_rows else list(built.index)
    rows = []
    for sid in order:
        if sid not in built.index:
            raise SystemExit(f"rebuilt measures have no row for {sid}")
        previous = stored.get(sid, {})
        row = {"subsegment_id": sid}
        for c in MEASURE_COLUMNS:
            old = previous.get(c, "")
            new = built.at[sid, c]
            if old == "" and (new is None or (isinstance(new, float) and new != new)):
                row[c] = ""
                continue
            try:
                old_num = float(old) if old != "" else np.nan
            except ValueError:
                old_num = np.nan
            if old != "" and np.isclose(float(new), old_num, rtol=1e-6, atol=1e-6, equal_nan=True):
                row[c] = old
            else:
                row[c] = format_measure(new)
        rows.append(row)
    write_csv_rows(path, ["subsegment_id"] + MEASURE_COLUMNS, rows)
    print(f"written: {path} ({len(rows)} pitches, {len(MEASURE_COLUMNS)} measures)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--replication", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--out", default=None, help="where to write the measures; default is data/pitches_measures.csv")
    ap.add_argument("--compare", default=None, help="joined pitches.csv to check; default is data/pitches.csv")
    ap.add_argument("--nrc-vad", default=None, help="NRC-VAD lexicon (tab-separated)")
    ap.add_argument("--nrc-emotion", default=None, help="NRC Emotion Lexicon (.json or word-level .txt)")
    ap.add_argument("--lexicons", default=None, help="folder to search; default is verbal/lexicons")
    ap.add_argument("--merge", action="store_true", help="join pitches_coded.csv and pitches_measures.csv into pitches.csv, and do not rebuild")
    a = ap.parse_args()
    data = os.path.join(a.replication, "data")
    if a.merge:
        merge_pitch_files(
            os.path.join(data, "pitches_coded.csv"),
            os.path.join(data, "pitches_measures.csv"),
            os.path.join(data, "pitches.csv"),
        )
        return 0
    pf = os.path.join(data, "inputs", "mediaflow", "per_frame")
    lexicons = a.lexicons or os.path.join(a.replication, "verbal", "lexicons")
    parent_data = os.path.join(os.path.dirname(a.replication), "data")

    frame_path = os.path.join(data, "analysis_frame.parquet")
    if os.path.exists(frame_path):
        af = pd.read_parquet(frame_path, columns=["subsegment_id", "presenter_person_id"])
    else:
        af = pd.read_csv(os.path.join(data, "presenter.csv"))
    presenter = dict(zip(af.subsegment_id, af.presenter_person_id))
    pitches = set(presenter)

    vad_path = a.nrc_vad or first(
        os.path.join(lexicons, "NRC-VAD-Lexicon*.txt"),
        os.path.join(parent_data, "NRC-VAD-Lexicon*.txt"),
    )
    emo_path = a.nrc_emotion or first(
        os.path.join(lexicons, "nrc_emolex.json"),
        os.path.join(lexicons, "NRC-Emotion-Lexicon-Wordlevel*.txt"),
    )
    lex = None
    if vad_path:
        lex = load_vad(vad_path)
        print(f"NRC-VAD: {vad_path} ({len(lex):,} words)")
    else:
        print("SKIPPED word valence and word energy: no NRC-VAD lexicon")
    emo = None
    if emo_path:
        emo = load_emotion(emo_path)
        print(f"NRC Emotion: {emo_path} ({len(emo):,} words)")
    else:
        print("SKIPPED NRC emotion rates and the two composites: no NRC Emotion Lexicon")

    body = pd.read_parquet(
        os.path.join(pf, "body_frames.parquet"),
        columns=["video_id", "t_s", "person_id", "valence", "arousal", "emo_happiness", "au_AU6", "au_AU12", "au_AU25", "au_AU26"],
    )
    body["sid"] = body.video_id.str.split("/").str[-1]
    body = body[body.sid.isin(pitches)].copy()

    voice = pd.read_parquet(
        os.path.join(pf, "voice_chunks.parquet"),
        columns=["video_id", "t_start_s", "t_end_s", "vad_valence", "vad_arousal", "vad_dominance"],
    )
    voice["sid"] = voice.video_id.str.split("/").str[-1]
    voice = voice[voice.sid.isin(pitches)].copy()

    asr = pd.read_csv(os.path.join(pf, "voice_asr.csv"))
    asr["sid"] = asr.video_id.str.split("/").str[-1]
    asr = asr[asr.sid.isin(pitches)].copy()

    print(f"windows: {len(voice):,} voice chunks, {len(body):,} face rows, {len(asr):,} transcript segments")
    built = windows(voice, body, asr, lex)
    built = built.join(lm_and_vader(asr, voice), how="outer")
    built = built.join(face_measures(body, presenter), how="outer")

    full = asr.sort_values(["sid", "t_start_s"]).groupby("sid").text.apply(
        lambda s: " ".join(str(x).strip() for x in s if isinstance(x, str) and str(x).strip())
    ).rename("full_text").reset_index()
    full["text"] = full.full_text.map(clean_text)
    full = full.rename(columns={"sid": "subsegment_id"})
    print("scoring transcripts (spaCy large model, then small model)")
    built = built.join(text_codes(full), how="outer")
    built = built.join(analytic_and_nrc(asr.sort_values(["sid", "t_start_s"]), emo), how="outer")
    built = composites(built)
    built.index.name = "subsegment_id"

    compare_path = a.compare
    if compare_path is None:
        default = os.path.join(data, "pitches.csv")
        compare_path = default if os.path.exists(default) else None
    stored_rows = []
    if compare_path:
        stored = pd.read_csv(compare_path).set_index("subsegment_id")
        _, stored_rows = read_csv_rows(compare_path)
        failed = compare(built, stored)
    else:
        print("no pitches.csv to compare")
        failed = []
        stored = None
    print(f"\n{len(MEASURES) - len(failed)} of {len(MEASURES)} measurement columns match within 1e-6")
    if failed:
        print("pitches_measures.csv was not written")
        return 1
    out_path = a.out or os.path.join(data, "pitches_measures.csv")
    if not stored_rows:
        stored_rows = [{"subsegment_id": sid} for sid in built.index]
    write_measures(built, out_path, stored_rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
