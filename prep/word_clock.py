#!/usr/bin/env python3
"""Time the problem words and business-case words in the methods paragraph.

A token's time is its character position inside its transcript segment.
The early and late thirds are the first and last third of each pitch's own
word times. The rise or fall is the change in the hit rate, divided by the
standard deviation of the whole-pitch hit rate.

    python prep/word_clock.py
    python prep/word_clock.py --lm path/to/Loughran-McDonald_MasterDictionary_1993-2025.csv

The business-case lists are the words named in the paragraph. Problem-word
times use the Loughran-McDonald negative list, without the four disrupt
forms. The manuscript counts use the 1993-2025 file. That dictionary is not
in this package (see verbal/lexicons/README.md).
The 0.80 drop is separate: it is read from w_lm_neg_t1 and w_lm_neg_t3.
"""
import argparse
import re
from pathlib import Path

import numpy as np
import pandas as pd

PKG = Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"[A-Za-z][A-Za-z']*")
JARGON = {"disrupt", "disrupting", "disruptive", "disruption"}
MARKET = {"market", "markets", "marketplace"}
TRACTION = {"sales", "sale", "revenue", "sold", "customer", "customers", "user", "users",
            "growth", "order", "orders", "profit", "profitable"}
MONEY = {"valuation", "raise", "raising", "seeking", "million", "dollar", "dollars", "equity"}
BUSINESS = {"sales", "sale", "customer", "customers", "market", "markets", "valuation"}


def find_lm(given):
    if given is not None:
        return given
    folder = PKG / "verbal" / "lexicons"
    found = list(folder.glob("*MasterDictionary*.csv")) + list(folder.glob("LM.csv"))
    return found[0] if found else None


def negative_words(path):
    lm = pd.read_csv(path, low_memory=False)
    column = "Negative" if "Negative" in lm.columns else "negative"
    words = lm.loc[pd.to_numeric(lm[column], errors="coerce") > 0, "Word"].astype(str).str.lower()
    return set(words) - JARGON


def tokens(asr):
    rows = []
    for sid, start, end, text in zip(asr.sid, asr.t_start_s, asr.t_end_s, asr.text.fillna("")):
        text = str(text)
        if not text.strip() or not (end > start):
            continue
        for match in TOKEN.finditer(text):
            word = match.group(0)
            at = (match.start() + 0.5 * len(word)) / len(text)
            rows.append((sid, start + (end - start) * at, word.lower()))
    return pd.DataFrame(rows, columns=["sid", "t", "w"])


def clock(tok, words):
    """Median time, and the early-to-late change in hit rate, in SD units."""
    span = tok.groupby("sid").t.agg(["min", "max"])
    base = tok.join(span, on="sid")
    width = base["max"] - base["min"]
    base = base[width > 0].copy()
    base["prop"] = (base.t - base["min"]) / (base["max"] - base["min"])
    n_all = base.groupby("sid").size()
    sub = base[base.w.isin(words)].copy()

    def rate(lo, hi):
        n = base[(base.prop >= lo) & (base.prop < hi)].groupby("sid").size()
        k = sub[(sub.prop >= lo) & (sub.prop < hi)].groupby("sid").size()
        return k.reindex(n_all.index).fillna(0) / n.reindex(n_all.index)

    change = rate(2 / 3, 1.01) - rate(0, 1 / 3)
    whole = sub.groupby("sid").size().reindex(n_all.index).fillna(0) / n_all
    return sub.t.median(), change.mean() / whole.std(ddof=1)


def stored_problem_drop(pitches):
    early = pitches.w_lm_neg_t1.mean()
    late = pitches.w_lm_neg_t3.mean()
    return (early - late) / pitches.w_lm_neg.std(ddof=1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lm", type=Path, help="Loughran-McDonald master dictionary CSV")
    args = parser.parse_args()

    pitches = pd.read_csv(PKG / "data" / "pitches.csv")
    ids = set(pitches.subsegment_id)
    asr = pd.read_csv(PKG / "data" / "inputs" / "mediaflow" / "per_frame" / "voice_asr.csv")
    asr["sid"] = asr.video_id.astype(str).str.replace("\\", "/", regex=False).str.split("/").str[-1]
    tok = tokens(asr[asr.sid.isin(ids)])

    print(f"Stored problem-word drop, early third to late third: {stored_problem_drop(pitches):.2f} SD")

    groups = [
        ("business-case terms", BUSINESS),
        ("market", MARKET),
        ("traction", TRACTION),
        ("money and the ask", MONEY),
    ]
    lm = find_lm(args.lm)
    if lm is None:
        print("Problem-word times skipped. Pass --lm or put the dictionary in verbal/lexicons/.")
    else:
        groups.insert(0, ("problem words", negative_words(lm)))

    timed = {}
    for label, words in groups:
        median, change = clock(tok, words)
        timed[label] = (median, change)
        print(f"{label}: median {median:.1f}s, early to late {change:+.2f} SD")

    if "problem words" in timed:
        problem = tok[tok.w.isin(negative_words(lm))].groupby("sid").t.median()
        business = tok[tok.w.isin(BUSINESS)].groupby("sid").t.median()
        both = pd.concat([problem.rename("problem"), business.rename("business")], axis=1).dropna()
        share = (both.problem < both.business).mean()
        print(f"Problem first: {share:.0%} of {len(both)} pitches")


if __name__ == "__main__":
    main()
