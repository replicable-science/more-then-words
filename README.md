# More than words

Replication package for the manuscript *More than words: Testing programmatic theory with AI-based multimodal video analysis.*

Authors withheld for blind review.

One command reproduces the tables and figures from `data/pitches.csv`. Pitch videos are not included.

Run the commands from the folder that contains this file.

## Run

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate      # macOS or Linux
pip install -r requirements.txt
python run_all.py
```

`python run_all.py --quick` uses fewer repetitions and skips the checks that depend on them. A full run takes a few minutes and writes `output/results.md`, `output/results.json`, and `output/figures/`. The `output/` folder already in this package is that reference run. Running the script replaces it.

Use statsmodels 0.15.0, the only version named in `requirements.txt`. The manuscript and the included output were produced with that version. Version 0.14.2 drops some small-sample fits, which changes the bootstrap count, the threshold interval, and the share for subsets of about 150 pitches.

## What the check compares

`run_all.py` compares each printed number with the manuscript and compares the unrounded coefficients with `reference/manuscript_tables.json`. The main result is facial energy × Loughran–McDonald negative words: b = 0.30 (SE 0.10), p = .003 (Table 2, Model 3). Negative words in that model are the Loughran–McDonald list alone. VADER and the three-dictionary average appear only as robustness rows.

The included run matches 69 of 69 reported numbers. The full list is in `output/results.md`.

## Data

| File | What it is |
|---|---|
| `data/pitches.csv` | 457 pitches, the file `run_all.py` reads. It is `pitches_coded.csv` joined to `pitches_measures.csv` on `subsegment_id`. The models do not rescore the transcripts. |
| `data/pitches_coded.csv` | The 11 columns that are not rebuilt from the recording: ids, the two outcomes, race, gender, founder count, dress, industry, the random half, and the speaker count. |
| `data/pitches_measures.csv` | The other 40 columns. `prep/rebuild_pitch_measures.py` regenerates this file. |
| `data/transcripts.csv` | Transcript of each pitch. `run_all.py` reads this file for the examples. |
| `data/presenter.csv` | Presenter id for each pitch. Two columns only. |
| `data/inputs/mediaflow/per_frame/body_frames.parquet` | Frame-level face measures. Used by `prep/build_face_measures.py` and `prep/rebuild_pitch_measures.py`. Stored with Git LFS because of its size. |
| `data/inputs/mediaflow/per_frame/voice_chunks.parquet` | Five-second voice scores: acoustics, and vocal valence, arousal, and dominance. Not read by `run_all.py`. |
| `data/inputs/mediaflow/per_frame/voice_asr.csv` | Timestamped transcript segments. Each segment has the full VADER output. The Loughran–McDonald positive and negative counts are from the 1993–2025 dictionary. `data/pitches.csv` keeps only the positive and negative scores the paper uses. |

`python prep/build_face_measures.py` rebuilds joy, smile, and positive face from the frame table and checks them against `data/pitches.csv`. That file comes through Git LFS, so install Git LFS and run `git lfs pull` before this check. `python run_all.py` does not need it.

`python prep/rebuild_pitch_measures.py` rebuilds those 40 columns from the frame table, the five-second voice scores, and the transcript, checks them against `data/pitches.csv`, and writes `data/pitches_measures.csv`. It leaves the coded file alone. `python prep/rebuild_pitch_measures.py --merge` joins `data/pitches_coded.csv` and `data/pitches_measures.csv` and writes `data/pitches.csv`. The rebuild needs spaCy `en_core_web_lg`, spaCy `en_core_web_sm`, `wordfreq`, and `vaderSentiment`, plus the two NRC lexicons (see `verbal/lexicons/README.md`). None of that is required for `python run_all.py`. The traction count treats the bare words "target", "amazon", "nike", and "crate" as retailers, so "target market" counts as distribution. `python prep/build_face_measures.py` checks the four face summaries on their own.

`python prep/word_clock.py` times the methods paragraph: a problem word at about 20 seconds, a business-case term at about 40, and market, traction, and money inside that stretch. Pass `--lm` with the Loughran–McDonald file for the problem-word times. The 0.80 standard-deviation drop is read from the stored third counts and does not need that file.

The NRC word list is not included. The NRC scores used in the robustness rows are already in `data/pitches.csv`. The Loughran–McDonald counts in that file were computed from the 1993–2025 master dictionary on the Notre Dame page. A token counts when its word form is on the list, and otherwise when its lemma is. The dictionary itself is not included. Download pages for both lists are in `verbal/lexicons/README.md`.

## What lines up with the manuscript

| Manuscript | This package |
|---|---|
| Table 2, the joint test | `code/step1_reconciliation.py` |
| Table 3, where the effect holds | `code/step2_boundary.py` |
| Table 4, which measures overlap | `code/step3_pruning.py` |
| Table 5, robustness | `code/step5_robustness.py` |
| Table 6, what the joint term adds | `code/step4_ladder.py` |
| Figure 2 | `figures/figure2.png` |
| Figure 3 | `output/figures/graph1_reconciliation.png` |
| Figure 4 | `output/figures/graph2_boundary.png` |
| Figure 5 | `output/figures/graph3_pruning.png` |

`figures/figure2.png` is the methods diagram from the manuscript. The code does not redraw it. Figure 1 is a drawing format this page cannot display. `python run_all.py` writes Figures 3, 4, and 5 to `output/figures/`.

## Manuscript figures

![Figure 2 from the manuscript](figures/figure2.png)

![Figure 3 from the manuscript](output/figures/graph1_reconciliation.png)

![Figure 4 from the manuscript](output/figures/graph2_boundary.png)

![Figure 5 from the manuscript](output/figures/graph3_pruning.png)

## Layout

`code/` holds the six steps. `run_all.py` runs them in order. `reference/` holds the unrounded coefficients behind the manuscript tables. `LICENSE` is the MIT license; the copyright line names no person.
