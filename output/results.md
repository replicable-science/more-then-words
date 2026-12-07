# Results of this run

Run on 2026-12-04 09:27; 336 seconds. All numbers are recomputed from `data/pitches.csv`.

## 1. Check against the manuscript

69 of 69 reported numbers reproduced exactly (as rounded in the text).

| Section | Number | Manuscript | This run | Same |
|---|---|---|---|---|
| Pipeline at Work | Pitches, episodes | 457, 116 | 457, 116 | yes |
| Pipeline at Work | Share funded | 34% | 34% | yes |
| Pipeline at Work | Share with pitch success (second outcome) | 65% | 65% | yes |
| Pipeline at Work | VADER and NRC correlations with Loughran-McDonald negative words | .61 and .55 | .61 and .55 | yes |
| Pipeline at Work | Verbal arousal: alpha across thirds | .45 | .45 | yes |
| Contradiction | Facial energy on average (Table 2, M2): b | 0.24 | 0.24 | yes |
| Contradiction | Facial energy on average (Table 2, M2): p | = .06 | = .06 | yes |
| Contradiction | Negative words on average (Table 2, M2): b | -0.27 | -0.27 | yes |
| Contradiction | Negative words on average (Table 2, M2): p | = .014 | = .014 | yes |
| Contradiction | Facial energy x negative words (Table 2, M3): b | 0.30 | 0.30 | yes |
| Contradiction | Facial energy x negative words (Table 2, M3): p | = .002 | = .002 | yes |
| Contradiction | Slope of facial energy, 90th pct of negative words: b | 0.64 | 0.64 | yes |
| Contradiction | Slope of facial energy, 90th pct: p | < .001 | < .001 | yes |
| Contradiction | Predicted funding at 90th pct: calm, animated | 14%, 36% | 14%, 36% | yes |
| Contradiction | Slope of facial energy, 10th pct: b | -0.03 | -0.03 | yes |
| Contradiction | Slope of facial energy, 10th pct: p | = .82 | = .82 | yes |
| Contradiction | Predicted funding at 10th pct: calm, animated | 41%, 39% | 41%, 39% | yes |
| Contradiction | Raw rates, most negative third: calm, animated | 22%, 36% | 22%, 36% | yes |
| Contradiction | Raw rates, least negative third: calm, animated | 34%, 33% | 34%, 33% | yes |
| Contradiction | Slope of negative words, calm face: b | -0.68 | -0.68 | yes |
| Contradiction | Slope of negative words, calm face: p | < .001 | < .001 | yes |
| Contradiction | Calm face, few to many negative words | 41% to 14% | 41% to 14% | yes |
| Contradiction | Slope of negative words, animated face: b | -0.07 | -0.07 | yes |
| Contradiction | Slope of negative words, animated face: p | = .58 | = .58 | yes |
| Contradiction | Animated face, few to many negative words | 39% to 36% | 39% to 36% | yes |
| Contradiction | Interaction holds in the ten checks listed in the text (Table 5) | all p < .05 | all p < .05 | yes |
| Contradiction | Facial energy x positive words (Table 2, M4) | -0.05, p = .59 | -0.05, p = .59 | yes |
| Contradiction | Facial energy x negative words (Table 2, M5) | 0.31, p = .004 | 0.31, p = .004 | yes |
| Contradiction | Vocal energy x negative words (Table 2, M5) | -0.11, p = .13 | -0.11, p = .13 | yes |
| Contradiction | Verbal arousal x negative words (Table 2, M5) | 0.07, p = .52 | 0.07, p = .52 | yes |
| Contradiction | Positive-face index x negative words (Table 4, M6) | -0.02, p = .87 | -0.02, p = .87 | yes |
| Unbounded Scope | Johnson-Neyman threshold (percentile of negative words) | 65th | 65th | yes |
| Unbounded Scope | Share of pitches in which passion pays significantly | 35% | 35% | yes |
| Unbounded Scope | Share in which passion costs significantly | 0% | 0% | yes |
| Unbounded Scope | Beyond the threshold: calm, animated | 19%, 38% | 19%, 38% | yes |
| Unbounded Scope | Below the threshold: calm, animated | 35%, 38% | 35%, 38% | yes |
| Unbounded Scope | Bootstrap samples | 991 | 991 | yes |
| Unbounded Scope | Bootstrap samples with no region where passion pays | 6% | 6% | yes |
| Unbounded Scope | Bootstrap: 95% interval of the interaction | 0.12 to 0.56 | 0.12 to 0.56 | yes |
| Unbounded Scope | Bootstrap: threshold between percentiles | 38th and 90th | 38th and 90th | yes |
| Unbounded Scope | Subsets of about 100 pitches: interaction significant in | 21% | 21% | yes |
| Unbounded Scope | Subsets of about 150 pitches: interaction significant in | 32% | 32% | yes |
| Unbounded Scope | Subsets of about 230 pitches: interaction significant in | 62% | 62% | yes |
| Unbounded Scope | Subsets of about 300 pitches: interaction significant in | 80% | 80% | yes |
| Unbounded Scope | Region in which passion pays, random halves A and B | 20% and 34% | 20% and 34% | yes |
| Redundancy | Jingle: facial energy with vocal energy | .12 | .12 | yes |
| Redundancy | Jingle: facial energy with joyful words | -.01 | -.01 | yes |
| Redundancy | Jingle: vocal energy with joyful words | .05 | .05 | yes |
| Redundancy | Jangle: joy with smile | .65 | .65 | yes |
| Redundancy | Jangle: joy with positive valence | .81 | .81 | yes |
| Redundancy | Jangle: smile with positive valence | .69 | .69 | yes |
| Redundancy | Jangle: alpha of the three | .88 | .88 | yes |
| Redundancy | Joy alone (Table 4, M1) | 0.00, p = .99 | 0.00, p = .99 | yes |
| Redundancy | Smile alone (M2) | 0.06, p = .63 | 0.06, p = .63 | yes |
| Redundancy | Positive face alone (M3) | 0.15, p = .20 | 0.15, p = .20 | yes |
| Redundancy | Positive-face index (M5) | 0.07, p = .57 | 0.07, p = .57 | yes |
| Redundancy | Inverted U, squared terms | all p ≥ .10 | all p ≥ .10 | yes |
| Redundancy | Facial energy with positive expression (absolute r) | r ≤ .08 | r ≤ .08 | yes |
| Redundancy | Vocal dominance with vocal energy | .98 | .98 | yes |
| Redundancy | Vocal dominance beyond vocal energy | chi2(1) = 0.68, p = .41 | chi2(1) = 0.68, p = .41 | yes |
| Redundancy | Joy, smile, and positive face beyond their index | chi2(2) = 3.94, p = .14 | chi2(2) = 3.94, p = .14 | yes |
| Redundancy | Pooled energy x negative words, b and SE | 0.15, 0.09 | 0.15, 0.09 | yes |
| Redundancy | Pooled energy x negative words, p | = .11 | = .11 | yes |
| Redundancy | Channels apart versus pooled | chi2(2) = 7.56, p = .023 | chi2(2) = 7.56, p = .023 | yes |
| Redundancy | Verbal positivity index, b and SE | 0.09, 0.10 | 0.09, 0.10 | yes |
| Redundancy | Verbal positivity index, p | = .38 | = .38 | yes |
| Redundancy | Five verbal measures beyond their index | chi2(4) = 4.64, p = .33 | chi2(4) = 4.64, p = .33 | yes |
| Programmatic Account | McFadden pseudo R2: controls, + six cues, + joint term | .042, .066, .079 | .042, .066, .079 | yes |
| Programmatic Account | Gain in pseudo R2: joint term against six cues | about three fifths | about three fifths | yes |

Unrounded tables against the values behind the manuscript tables (max absolute difference):

| Table, model | Terms | Coefficients | SEs | Log likelihood |
|---|---|---|---|---|
| Table 2 M1 | 22 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 2 M2 | 25 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 2 M3 | 26 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 2 M4 | 28 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 2 M5 | 29 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 4, Panel B M1 | 23 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 4, Panel B M2 | 23 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 4, Panel B M3 | 23 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 4, Panel B M4 | 25 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 4, Panel B M5 | 25 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 4, Panel B M6 | 28 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 6 controls | 22 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 6 single | 28 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 6 joint | 29 | 0.0e+00 | 0.0e+00 | 0.0e+00 |
| Table 5 (13 rows) | 52 | 0.0e+00 | 0.0e+00 | 0.0e+00 |

## 2. Additional checks (not reported as manuscript numbers)

- **Zero crossing vs. significance threshold.** The estimated slope of facial energy turns positive at the 38th percentile of negative words; it becomes significant (Johnson-Neyman) at the 65th.
- **Boundary on the probability scale.** The 95% simulation band of the funding gain excludes zero from the 66th percentile on (log-odds scale: 65th).
- **Bootstrap draws without a region.** In 6% of the 991 bootstrap draws, passion pays significantly nowhere; the 38th-to-90th interval for the threshold refers to the other draws. Median share of pitches in the region: 35% (95% interval 0% to 65%).
- **Small subsets and separation.** Logit fits that did not converge or have a coefficient beyond 10 in absolute value (a dummy perfectly predicts funding), out of 400 subsets each: about 100 pitches 322; about 150 pitches 213; about 230 pitches 82; about 300 pitches 14. Share significant among the clean fits only: 18%, 34%, 61%, 79% (all fits: 21%, 32%, 62%, 80%). Older statsmodels versions (0.14) stop with an error on some of these fits and drop them, which moves two of the all-fits shares by one point. Bootstrap draws that did not converge: 54 of 991; both random-half fits converged: yes.
- **Resolution in time.** Facial energy measured in each third of the pitch, times negative words: first third b = 0.30 (0.10), p = .002; second third b = 0.24 (0.10), p = .012; last third b = 0.29 (0.10), p = .004. Facial energy correlates .79, .77, .78 across thirds.
- **Is the jingle just unreliability?** Alpha across thirds: facial energy .91, vocal energy .95, verbal arousal .45. Jingle correlations corrected for attenuation: facial energy with vocal energy .13.
- **How large could the pruned effects be?** 95% confidence intervals (log-odds per SD): joy [-0.20, 0.20]; smile [-0.18, 0.30]; positive face [-0.08, 0.37]; positive-face index [-0.16, 0.29]; index x negative words [-0.20, 0.17].
- **Events per parameter.** 156 funded pitches, 26 parameters in Table 2, Model 3 (6.0 events per parameter). Sparse controls (no industry dummies, no season effects, 12 parameters): interaction b = 0.27 (0.10), p = .005; slope at the 90th percentile 0.67, at the 10th 0.06; Johnson-Neyman share 62%.
- **BIC.** Controls 697.0, + six cues 719.7, + joint term 717.9 (lower is better). The manuscript reports the McFadden pseudo R².
- **Random half A.** Passion is significantly negative in 0% of pitches.

## 3. Table 5 as computed

| Check | Interaction b (SE), p | Slope at 90th | Slope at 10th | JN share | N (episodes) |
|---|---|---|---|---|---|
| Full sample (Table 2, Model 3) | 0.30 (0.10), p = .002 | 0.64 | -0.03 | 35% | 457 (116) |
| Random half A | 0.52 (0.16), p = .002 | 0.81 | -0.41 | 20% | 234 (58) |
| Random half B | 0.28 (0.12), p = .020 | 0.68 | 0.11 | 34% | 223 (58) |
| Episode fixed effects | 0.29 (0.12), p = .017 | 0.57 | -0.09 | 24% | 389 (98) |
| Second outcome: pitch success | 0.20 (0.08), p = .015 | 0.28 | -0.16 | 9% | 457 (116) |
| Negative words: VADER | 0.49 (0.13), p < .001 | 0.88 | -0.27 | 39% | 457 (116) |
| Negative words: NRC | 0.27 (0.10), p = .006 | 0.55 | -0.10 | 31% | 457 (116) |
| Negative words: average of the three dictionaries | 0.40 (0.11), p < .001 | 0.77 | -0.20 | 36% | 457 (116) |
| Word vectors: low verbal enthusiasm | 0.24 (0.10), p = .021 | 0.53 | -0.09 | 42% | 457 (116) |
| Facial arousal net of mouth opening | 0.24 (0.09), p = .008 | 0.42 | -0.12 | 25% | 457 (116) |
| Adding content controls | 0.27 (0.10), p = .008 | 0.62 | 0.03 | 36% | 457 (116) |
| Adding formal style x facial arousal | 0.34 (0.10), p < .001 | 0.73 | -0.01 | 36% | 457 (116) |
| Single active speaker only | 0.34 (0.11), p = .003 | 0.71 | -0.06 | 36% | 388 (116) |
| Sparse controls (no industry, no season) | 0.27 (0.10), p = .005 | 0.67 | 0.06 | 62% | 457 (116) |

Figures: `output\figures\graph1_reconciliation.png`, `output\figures\graph2_boundary.png`, `output\figures\graph3_pruning.png`
