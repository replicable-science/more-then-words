# Results of this run

Run on 2026-12-07 16:14; 125 seconds. All numbers are recomputed from `data/pitches.csv`.

## 1. Check against the manuscript

69 of 69 reported numbers reproduced exactly (as rounded in the text).

| Section | Number | Manuscript | This run | Same |
|---|---|---|---|---|
| Pipeline at Work | Pitches, episodes | 457, 116 | 457, 116 | yes |
| Pipeline at Work | Share funded | 34% | 34% | yes |
| Pipeline at Work | Share with pitch success (second outcome) | 65% | 65% | yes |
| Pipeline at Work | VADER and NRC correlations with Loughran-McDonald negative words | .60 and .55 | .60 and .55 | yes |
| Pipeline at Work | Verbal arousal: alpha across thirds | .45 | .45 | yes |
| Contradiction | Facial energy on average (Table 2, M2): b | 0.25 | 0.25 | yes |
| Contradiction | Facial energy on average (Table 2, M2): p | = .06 | = .06 | yes |
| Contradiction | Negative words on average (Table 2, M2): b | -0.26 | -0.26 | yes |
| Contradiction | Negative words on average (Table 2, M2): p | = .020 | = .020 | yes |
| Contradiction | Facial energy x negative words (Table 2, M3): b | 0.30 | 0.30 | yes |
| Contradiction | Facial energy x negative words (Table 2, M3): p | = .003 | = .003 | yes |
| Contradiction | Slope of facial energy, 90th pct of negative words: b | 0.66 | 0.66 | yes |
| Contradiction | Slope of facial energy, 90th pct: p | < .001 | < .001 | yes |
| Contradiction | Predicted funding at 90th pct: calm, animated | 14%, 36% | 14%, 36% | yes |
| Contradiction | Slope of facial energy, 10th pct: b | -0.02 | -0.02 | yes |
| Contradiction | Slope of facial energy, 10th pct: p | = .90 | = .90 | yes |
| Contradiction | Predicted funding at 10th pct: calm, animated | 40%, 39% | 40%, 39% | yes |
| Contradiction | Raw rates, most negative third: calm, animated | 20%, 37% | 20%, 37% | yes |
| Contradiction | Raw rates, least negative third: calm, animated | 31%, 37% | 31%, 37% | yes |
| Contradiction | Slope of negative words, calm face: b | -0.68 | -0.68 | yes |
| Contradiction | Slope of negative words, calm face: p | < .001 | < .001 | yes |
| Contradiction | Calm face, few to many negative words | 40% to 14% | 40% to 14% | yes |
| Contradiction | Slope of negative words, animated face: b | -0.07 | -0.07 | yes |
| Contradiction | Slope of negative words, animated face: p | = .58 | = .58 | yes |
| Contradiction | Animated face, few to many negative words | 39% to 36% | 39% to 36% | yes |
| Contradiction | Interaction holds in the ten checks listed in the text (Table 5) | all p < .05 | all p < .05 | yes |
| Contradiction | Facial energy x positive words (Table 2, M4) | -0.07, p = .55 | -0.07, p = .55 | yes |
| Contradiction | Facial energy x negative words (Table 2, M5) | 0.31, p = .006 | 0.31, p = .006 | yes |
| Contradiction | Vocal energy x negative words (Table 2, M5) | -0.13, p = .09 | -0.13, p = .09 | yes |
| Contradiction | Verbal arousal x negative words (Table 2, M5) | 0.08, p = .50 | 0.08, p = .50 | yes |
| Contradiction | Positive-face index x negative words (Table 4, M6) | -0.01, p = .89 | -0.01, p = .89 | yes |
| Unbounded Scope | Johnson-Neyman threshold (percentile of negative words) | 67th | 67th | yes |
| Unbounded Scope | Share of pitches in which passion pays significantly | 33% | 33% | yes |
| Unbounded Scope | Share in which passion costs significantly | 0% | 0% | yes |
| Unbounded Scope | Beyond the threshold: calm, animated | 18%, 38% | 18%, 38% | yes |
| Unbounded Scope | Below the threshold: calm, animated | 35%, 38% | 35%, 38% | yes |
| Unbounded Scope | Bootstrap samples | 1000 | 1000 | yes |
| Unbounded Scope | Bootstrap samples with no region where passion pays | 7% | 7% | yes |
| Unbounded Scope | Bootstrap: 95% interval of the interaction | 0.09 to 0.59 | 0.09 to 0.59 | yes |
| Unbounded Scope | Bootstrap: threshold between percentiles | 40th and 90th | 40th and 90th | yes |
| Unbounded Scope | Subsets of about 100 pitches: interaction significant in | 20% | 20% | yes |
| Unbounded Scope | Subsets of about 150 pitches: interaction significant in | 27% | 27% | yes |
| Unbounded Scope | Subsets of about 230 pitches: interaction significant in | 55% | 55% | yes |
| Unbounded Scope | Subsets of about 300 pitches: interaction significant in | 76% | 76% | yes |
| Unbounded Scope | Region in which passion pays, random halves A and B | 17% and 31% | 17% and 31% | yes |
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
| Redundancy | Pooled energy x negative words, b and SE | 0.14, 0.09 | 0.14, 0.09 | yes |
| Redundancy | Pooled energy x negative words, p | = .13 | = .13 | yes |
| Redundancy | Channels apart versus pooled | chi2(2) = 8.17, p = .017 | chi2(2) = 8.17, p = .017 | yes |
| Redundancy | Verbal positivity index, b and SE | 0.09, 0.10 | 0.09, 0.10 | yes |
| Redundancy | Verbal positivity index, p | = .35 | = .35 | yes |
| Redundancy | Five verbal measures beyond their index | chi2(4) = 3.98, p = .41 | chi2(4) = 3.98, p = .41 | yes |
| Programmatic Account | McFadden pseudo R2: controls, + six cues, + joint term | .042, .064, .078 | .042, .064, .078 | yes |
| Programmatic Account | Gain in pseudo R2: joint term against six cues | about three fifths | about three fifths | yes |

Unrounded tables against the values behind the manuscript tables (max absolute difference):

| Table, model | Terms | Coefficients | SEs | Log likelihood |
|---|---|---|---|---|
| Table 2 M1 | 22 | 2.8e-15 | 1.8e-14 | 0.0e+00 |
| Table 2 M2 | 25 | 2.2e-15 | 1.0e-14 | 0.0e+00 |
| Table 2 M3 | 26 | 5.0e-16 | 1.1e-14 | 0.0e+00 |
| Table 2 M4 | 28 | 4.4e-16 | 3.2e-15 | 0.0e+00 |
| Table 2 M5 | 29 | 4.7e-16 | 9.2e-15 | 0.0e+00 |
| Table 4, Panel B M1 | 23 | 5.8e-16 | 1.2e-14 | 0.0e+00 |
| Table 4, Panel B M2 | 23 | 1.7e-15 | 9.9e-15 | 0.0e+00 |
| Table 4, Panel B M3 | 23 | 6.5e-16 | 1.6e-15 | 0.0e+00 |
| Table 4, Panel B M4 | 25 | 1.6e-15 | 1.4e-14 | 0.0e+00 |
| Table 4, Panel B M5 | 25 | 1.0e-15 | 9.9e-15 | 0.0e+00 |
| Table 4, Panel B M6 | 28 | 6.7e-16 | 4.3e-15 | 0.0e+00 |
| Table 6 controls | 22 | 2.8e-15 | 1.8e-14 | 0.0e+00 |
| Table 6 single | 28 | 4.7e-16 | 6.0e-15 | 5.7e-14 |
| Table 6 joint | 29 | 1.1e-15 | 6.4e-15 | 5.7e-14 |
| Table 5 (13 rows) | 52 | 3.4e-10 | 3.4e-10 | 0.0e+00 |

## 2. Additional checks (not reported as manuscript numbers)

- **Zero crossing vs. significance threshold.** The estimated slope of facial energy turns positive at the 40th percentile of negative words; it becomes significant (Johnson-Neyman) at the 67th.
- **Boundary on the probability scale.** The 95% simulation band of the funding gain excludes zero from the 68th percentile on (log-odds scale: 67th).
- **Bootstrap draws without a region.** In 7% of the 1,000 bootstrap draws, passion pays significantly nowhere; the 40th-to-90th interval for the threshold refers to the other draws. Median share of pitches in the region: 33% (95% interval 0% to 64%).
- **Small subsets and separation.** Logit fits that did not converge or have a coefficient beyond 10 in absolute value (a dummy perfectly predicts funding), out of 400 subsets each: about 100 pitches 322; about 150 pitches 213; about 230 pitches 82; about 300 pitches 14. Share significant among the clean fits only: 18%, 28%, 55%, 75% (all fits: 20%, 27%, 55%, 76%). These numbers are from statsmodels 0.15.0. Version 0.14.2 drops some of these fits, which changes the bootstrap count, the threshold interval, and the share for subsets of about 150 pitches. Bootstrap draws that did not converge: 63 of 1,000; both random-half fits converged: yes.
- **Resolution in time.** Facial energy measured in each third of the pitch, times negative words: first third b = 0.30 (0.10), p = .003; second third b = 0.25 (0.10), p = .012; last third b = 0.27 (0.10), p = .007. Facial energy correlates .79, .77, .78 across thirds.
- **Is the jingle just unreliability?** Alpha across thirds: facial energy .91, vocal energy .95, verbal arousal .45. Jingle correlations corrected for attenuation: facial energy with vocal energy .13.
- **How large could the pruned effects be?** 95% confidence intervals (log-odds per SD): joy [-0.20, 0.20]; smile [-0.18, 0.30]; positive face [-0.08, 0.37]; positive-face index [-0.16, 0.29]; index x negative words [-0.20, 0.18].
- **Events per parameter.** 156 funded pitches, 26 parameters in Table 2, Model 3 (6.0 events per parameter). Sparse controls (no industry dummies, no season effects, 12 parameters): interaction b = 0.27 (0.10), p = .007; slope at the 90th percentile 0.68, at the 10th 0.08; Johnson-Neyman share 60%.
- **BIC.** Controls 697.0, + six cues 720.6, + joint term 718.7 (lower is better). The manuscript reports the McFadden pseudo R².
- **Random half A.** Passion is significantly negative in 0% of pitches.

## 3. Table 5 as computed

| Check | Interaction b (SE), p | Slope at 90th | Slope at 10th | JN share | N (episodes) |
|---|---|---|---|---|---|
| Full sample (Table 2, Model 3) | 0.30 (0.10), p = .003 | 0.66 | -0.02 | 33% | 457 (116) |
| Random half A | 0.50 (0.17), p = .004 | 0.78 | -0.38 | 17% | 234 (58) |
| Random half B | 0.27 (0.13), p = .036 | 0.67 | 0.13 | 31% | 223 (58) |
| Episode fixed effects | 0.28 (0.12), p = .022 | 0.57 | -0.07 | 24% | 389 (98) |
| Second outcome: pitch success | 0.21 (0.08), p = .010 | 0.31 | -0.16 | 10% | 457 (116) |
| Negative words: VADER | 0.49 (0.13), p < .001 | 0.88 | -0.27 | 39% | 457 (116) |
| Negative words: NRC | 0.27 (0.10), p = .006 | 0.55 | -0.10 | 31% | 457 (116) |
| Negative words: average of the three dictionaries | 0.40 (0.11), p < .001 | 0.76 | -0.19 | 36% | 457 (116) |
| Word vectors: low verbal enthusiasm | 0.24 (0.10), p = .021 | 0.53 | -0.09 | 42% | 457 (116) |
| Facial arousal net of mouth opening | 0.25 (0.09), p = .007 | 0.45 | -0.12 | 26% | 457 (116) |
| Adding content controls | 0.26 (0.11), p = .014 | 0.62 | 0.05 | 36% | 457 (116) |
| Adding formal style x facial arousal | 0.33 (0.10), p = .001 | 0.74 | 0.01 | 36% | 457 (116) |
| Single active speaker only | 0.35 (0.12), p = .004 | 0.75 | -0.05 | 34% | 388 (116) |
| Sparse controls (no industry, no season) | 0.27 (0.10), p = .007 | 0.68 | 0.08 | 60% | 457 (116) |

Figures: `output\figures\graph1_reconciliation.png`, `output\figures\graph2_boundary.png`, `output\figures\graph3_pruning.png`
