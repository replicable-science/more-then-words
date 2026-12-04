# Results of this run

Run on 2026-12-04 09:27; 336 seconds. All numbers are recomputed from `data/pitches.csv`.

## 1. Check against the manuscript

33 of 83 reported numbers reproduced exactly (as rounded in the text).

**Mismatches:**

- Pipeline at Work: Correlations of the three negative-word dictionaries: manuscript **.55 to .66**, this run **.55 to .67**
- Pipeline at Work: Verbal arousal: alpha across thirds: manuscript **.44**, this run **.45**
- Contradiction: Facial energy on average (Table 2, M2): b: manuscript **0.23**, this run **0.24**
- Contradiction: Facial energy on average (Table 2, M2): p: manuscript **= .08**, this run **= .06**
- Contradiction: Negative words on average (Table 2, M2): b: manuscript **-0.26**, this run **-0.27**
- Contradiction: Negative words on average (Table 2, M2): p: manuscript **= .015**, this run **= .014**
- Contradiction: Facial energy x negative words (Table 2, M3): b: manuscript **0.31**, this run **0.30**
- Contradiction: Slope of facial energy, 90th pct of negative words: b: manuscript **0.63**, this run **0.64**
- Contradiction: Predicted funding at 90th pct: calm, animated: manuscript **15%, 36%**, this run **14%, 36%**
- Contradiction: Slope of facial energy, 10th pct: b: manuscript **-0.04**, this run **-0.03**
- Contradiction: Slope of facial energy, 10th pct: p: manuscript **= .77**, this run **= .82**
- Contradiction: Slope of negative words, calm face: b: manuscript **-0.67**, this run **-0.68**
- Contradiction: Slope of negative words, animated face: b: manuscript **-0.06**, this run **-0.07**
- Contradiction: Slope of negative words, animated face: p: manuscript **= .63**, this run **= .58**
- Contradiction: Facial energy x positive words (Table 2, M4): manuscript **-0.06, p = .54**, this run **-0.05, p = .59**
- Contradiction: Vocal energy x negative words (Table 2, M5): manuscript **-0.10, p = .18**, this run **-0.11, p = .13**
- Contradiction: Verbal arousal x negative words (Table 2, M5): manuscript **0.04, p = .72**, this run **0.07, p = .52**
- Contradiction: Positive-face index x negative words (Table 4, M6): manuscript **0.00, p = .96**, this run **-0.02, p = .87**
- Unbounded Scope: Below the threshold: calm, animated: manuscript **36%, 37%**, this run **35%, 38%**
- Unbounded Scope: Bootstrap: interaction positive in: manuscript **994 of 1,000**, this run **985 of 991**
- Unbounded Scope: Bootstrap: 95% interval of the interaction: manuscript **0.08 to 0.57**, this run **0.12 to 0.56**
- Unbounded Scope: Bootstrap: threshold between percentiles: manuscript **38th and 92nd**, this run **38th and 90th**
- Unbounded Scope: Subsets of about 100 pitches: interaction significant in (one of five): manuscript **19%**, this run **21%**
- Unbounded Scope: Subsets of about 150 pitches: interaction significant in (Table 3, Panel C): manuscript **28%**, this run **32%**
- Unbounded Scope: Subsets of about 230 pitches: interaction significant in (nearly three of four): manuscript **61%**, this run **62%**
- Unbounded Scope: Subsets of about 300 pitches: interaction significant in (nine of ten): manuscript **78%**, this run **80%**
- Unbounded Scope: Region in which passion pays, random halves A and B: manuscript **16% and 34%**, this run **20% and 34%**
- Redundancy: Joy alone (Table 4, M1): manuscript **0.01, p = .89**, this run **0.00, p = .99**
- Redundancy: Smile alone (M2): manuscript **0.05, p = .66**, this run **0.06, p = .63**
- Redundancy: Positive face alone (M3): manuscript **0.15, p = .19**, this run **0.15, p = .20**
- Redundancy: Together (M4): joy: manuscript **-0.27, p = .12**, this run **-0.30, p = .08**
- Redundancy: Together (M4): positive face: manuscript **0.39, p = .050**, this run **0.40, p = .046**
- Redundancy: Positive-face index (M5): manuscript **0.06, p = .58**, this run **0.07, p = .57**
- Redundancy: Inverted U, squared terms: p (joy, smile, positive face, index): manuscript **.13, .88, .08, .19**, this run **.10, .91, .10, .16**
- Redundancy: Table 4 note: joyful words on funding: manuscript **0.13, p = .23**, this run **0.13, p = .22**
- Redundancy: Table 4 note: joyful words x negative words: manuscript **0.04, p = .72**, this run **0.05, p = .69**
- Redundancy: Vocal dominance beyond vocal energy: manuscript **chi2(1) = 0.83, p = .36**, this run **chi2(1) = 0.68, p = .41**
- Redundancy: Joy, smile, and positive face beyond their index: manuscript **chi2(2) = 3.64, p = .16**, this run **chi2(2) = 3.94, p = .14**
- Redundancy: Pooled energy x negative words, b and SE: manuscript **0.14, 0.09**, this run **0.15, 0.09**
- Redundancy: Pooled energy x negative words, p: manuscript **= .13**, this run **= .11**
- Redundancy: Channels apart versus pooled: manuscript **chi2(2) = 7.39, p = .025**, this run **chi2(2) = 7.56, p = .023**
- Redundancy: Verbal positivity index, p: manuscript **= .40**, this run **= .38**
- Redundancy: Five verbal measures beyond their index: manuscript **chi2(4) = 3.69, p = .45**, this run **chi2(4) = 4.64, p = .33**
- Programmatic Account: McFadden pseudo R2: controls, + six cues, + joint term: manuscript **.038, .060, .074**, this run **.042, .066, .079**
- Programmatic Account: Gain in pseudo R2: joint term against six cues: manuscript **.014 against .022**, this run **.014 against .024**
- Programmatic Account: LR test, six single cues: manuscript **chi2(6) = 13.05, p = .04**, this run **chi2(6) = 14.02, p = .03**
- Programmatic Account: LR test, joint term: manuscript **chi2(1) = 8.12, p = .004**, this run **chi2(1) = 8.00, p = .005**
- Programmatic Account: AIC: controls, + six cues, + joint term: manuscript **608.7, 607.7, 601.5**, this run **606.3, 604.3, 598.3**
- Programmatic Account: Cross-validated AUC: controls, + six cues, + joint term: manuscript **.51, .53, .55**, this run **.52, .54, .56**
- Programmatic Account: Half split: the other direction: manuscript **.55 with and without**, this run **.54 with and without**

| Section | Number | Manuscript | This run | Same |
|---|---|---|---|---|
| Pipeline at Work | Pitches, episodes | 457, 116 | 457, 116 | yes |
| Pipeline at Work | Share funded | 34% | 34% | yes |
| Pipeline at Work | Share with pitch success (second outcome) | 65% | 65% | yes |
| Pipeline at Work | Correlations of the three negative-word dictionaries | .55 to .66 | .55 to .67 | **NO** |
| Pipeline at Work | Verbal arousal: alpha across thirds | .44 | .45 | **NO** |
| Contradiction | Facial energy on average (Table 2, M2): b | 0.23 | 0.24 | **NO** |
| Contradiction | Facial energy on average (Table 2, M2): p | = .08 | = .06 | **NO** |
| Contradiction | Negative words on average (Table 2, M2): b | -0.26 | -0.27 | **NO** |
| Contradiction | Negative words on average (Table 2, M2): p | = .015 | = .014 | **NO** |
| Contradiction | Facial energy x negative words (Table 2, M3): b | 0.31 | 0.30 | **NO** |
| Contradiction | Facial energy x negative words (Table 2, M3): p | = .002 | = .002 | yes |
| Contradiction | Slope of facial energy, 90th pct of negative words: b | 0.63 | 0.64 | **NO** |
| Contradiction | Slope of facial energy, 90th pct: p | < .001 | < .001 | yes |
| Contradiction | Predicted funding at 90th pct: calm, animated | 15%, 36% | 14%, 36% | **NO** |
| Contradiction | Slope of facial energy, 10th pct: b | -0.04 | -0.03 | **NO** |
| Contradiction | Slope of facial energy, 10th pct: p | = .77 | = .82 | **NO** |
| Contradiction | Predicted funding at 10th pct: calm, animated | 41%, 39% | 41%, 39% | yes |
| Contradiction | Raw rates, most negative third: calm, animated | 22%, 36% | 22%, 36% | yes |
| Contradiction | Raw rates, least negative third: calm, animated | 34%, 33% | 34%, 33% | yes |
| Contradiction | Slope of negative words, calm face: b | -0.67 | -0.68 | **NO** |
| Contradiction | Slope of negative words, calm face: p | < .001 | < .001 | yes |
| Contradiction | Calm face, few to many negative words | 43% to 17% | 43% to 17% | yes |
| Contradiction | Slope of negative words, animated face: b | -0.06 | -0.07 | **NO** |
| Contradiction | Slope of negative words, animated face: p | = .63 | = .58 | **NO** |
| Contradiction | Animated face, few to many negative words | 39% to 36% | 39% to 36% | yes |
| Contradiction | Interaction holds in the ten checks listed in the text (Table 5) | all p < .05 | all p < .05 | yes |
| Contradiction | Facial energy x positive words (Table 2, M4) | -0.06, p = .54 | -0.05, p = .59 | **NO** |
| Contradiction | Vocal energy x negative words (Table 2, M5) | -0.10, p = .18 | -0.11, p = .13 | **NO** |
| Contradiction | Verbal arousal x negative words (Table 2, M5) | 0.04, p = .72 | 0.07, p = .52 | **NO** |
| Contradiction | Positive-face index x negative words (Table 4, M6) | 0.00, p = .96 | -0.02, p = .87 | **NO** |
| Unbounded Scope | Johnson-Neyman threshold (percentile of negative words) | 65th | 65th | yes |
| Unbounded Scope | Share of pitches in which passion pays significantly | 35% | 35% | yes |
| Unbounded Scope | Share in which passion costs significantly | 0% | 0% | yes |
| Unbounded Scope | Beyond the threshold: calm, animated | 19%, 38% | 19%, 38% | yes |
| Unbounded Scope | Below the threshold: calm, animated | 36%, 37% | 35%, 38% | **NO** |
| Unbounded Scope | Bootstrap: interaction positive in | 994 of 1,000 | 985 of 991 | **NO** |
| Unbounded Scope | Bootstrap: 95% interval of the interaction | 0.08 to 0.57 | 0.12 to 0.56 | **NO** |
| Unbounded Scope | Bootstrap: threshold between percentiles | 38th and 92nd | 38th and 90th | **NO** |
| Unbounded Scope | Subsets of about 100 pitches: interaction significant in (one of five) | 19% | 21% | **NO** |
| Unbounded Scope | Subsets of about 150 pitches: interaction significant in (Table 3, Panel C) | 28% | 32% | **NO** |
| Unbounded Scope | Subsets of about 230 pitches: interaction significant in (nearly three of four) | 61% | 62% | **NO** |
| Unbounded Scope | Subsets of about 300 pitches: interaction significant in (nine of ten) | 78% | 80% | **NO** |
| Unbounded Scope | Region in which passion pays, random halves A and B | 16% and 34% | 20% and 34% | **NO** |
| Redundancy | Jingle: facial energy with vocal energy | .12 | .12 | yes |
| Redundancy | Jingle: facial energy with joyful words | -.01 | -.01 | yes |
| Redundancy | Jingle: vocal energy with joyful words | .05 | .05 | yes |
| Redundancy | Jangle: joy with smile | .65 | .65 | yes |
| Redundancy | Jangle: joy with positive valence | .81 | .81 | yes |
| Redundancy | Jangle: smile with positive valence | .69 | .69 | yes |
| Redundancy | Jangle: alpha of the three | .88 | .88 | yes |
| Redundancy | Joy alone (Table 4, M1) | 0.01, p = .89 | 0.00, p = .99 | **NO** |
| Redundancy | Smile alone (M2) | 0.05, p = .66 | 0.06, p = .63 | **NO** |
| Redundancy | Positive face alone (M3) | 0.15, p = .19 | 0.15, p = .20 | **NO** |
| Redundancy | Together (M4): joy | -0.27, p = .12 | -0.30, p = .08 | **NO** |
| Redundancy | Together (M4): positive face | 0.39, p = .050 | 0.40, p = .046 | **NO** |
| Redundancy | Positive-face index (M5) | 0.06, p = .58 | 0.07, p = .57 | **NO** |
| Redundancy | Inverted U, squared terms: p (joy, smile, positive face, index) | .13, .88, .08, .19 | .10, .91, .10, .16 | **NO** |
| Redundancy | Second outcome, positive-expression terms | all p > .12 | all p > .12 | yes |
| Redundancy | Facial energy with positive expression (absolute r) | r ≤ .08 | r ≤ .08 | yes |
| Redundancy | Table 4 note: joyful words M, SD | 2.76, 1.77 | 2.76, 1.77 | yes |
| Redundancy | Table 4 note: joyful words on funding | 0.13, p = .23 | 0.13, p = .22 | **NO** |
| Redundancy | Table 4 note: joyful words x negative words | 0.04, p = .72 | 0.05, p = .69 | **NO** |
| Redundancy | Vocal dominance with vocal energy | .98 | .98 | yes |
| Redundancy | Vocal dominance beyond vocal energy | chi2(1) = 0.83, p = .36 | chi2(1) = 0.68, p = .41 | **NO** |
| Redundancy | Joy, smile, and positive face beyond their index | chi2(2) = 3.64, p = .16 | chi2(2) = 3.94, p = .14 | **NO** |
| Redundancy | Pooled energy x negative words, b and SE | 0.14, 0.09 | 0.15, 0.09 | **NO** |
| Redundancy | Pooled energy x negative words, p | = .13 | = .11 | **NO** |
| Redundancy | Channels apart versus pooled | chi2(2) = 7.39, p = .025 | chi2(2) = 7.56, p = .023 | **NO** |
| Redundancy | Verbal positivity index, b and SE | 0.09, 0.10 | 0.09, 0.10 | yes |
| Redundancy | Verbal positivity index, p | = .40 | = .38 | **NO** |
| Redundancy | Five verbal measures beyond their index | chi2(4) = 3.69, p = .45 | chi2(4) = 4.64, p = .33 | **NO** |
| Redundancy | Table 4 note: joy with smile in the two halves | .65 and .66 | .65 and .66 | yes |
| Redundancy | Table 4 note: joy with positive face in the two halves | .80 and .81 | .80 and .81 | yes |
| Redundancy | Table 4 note: smile with positive face in the two halves | .69 and .70 | .69 and .70 | yes |
| Programmatic Account | McFadden pseudo R2: controls, + six cues, + joint term | .038, .060, .074 | .042, .066, .079 | **NO** |
| Programmatic Account | Gain in pseudo R2: joint term against six cues | .014 against .022 | .014 against .024 | **NO** |
| Programmatic Account | LR test, six single cues | chi2(6) = 13.05, p = .04 | chi2(6) = 14.02, p = .03 | **NO** |
| Programmatic Account | LR test, joint term | chi2(1) = 8.12, p = .004 | chi2(1) = 8.00, p = .005 | **NO** |
| Programmatic Account | AIC: controls, + six cues, + joint term | 608.7, 607.7, 601.5 | 606.3, 604.3, 598.3 | **NO** |
| Programmatic Account | Cross-validated AUC: controls, + six cues, + joint term | .51, .53, .55 | .52, .54, .56 | **NO** |
| Programmatic Account | Joint term beats six cues in every repetition | 20 of 20 | 20 of 20 | yes |
| Programmatic Account | Half split: one direction improves | .54 to .55 | .54 to .55 | yes |
| Programmatic Account | Half split: the other direction | .55 with and without | .54 with and without | **NO** |

Unrounded tables against the values behind the manuscript tables (max absolute difference):

| Table, model | Terms | Coefficients | SEs | Log likelihood |
|---|---|---|---|---|
| Table 2 M1 | 22 | 3.5e-01 | 2.3e-01 | 1.2e+00 |
| Table 2 M2 | 25 | 5.8e-01 | 2.4e-01 | 1.6e+00 |
| Table 2 M3 | 26 | 5.8e-01 | 2.5e-01 | 1.6e+00 |
| Table 2 M4 | 28 | 6.0e-01 | 2.5e-01 | 1.6e+00 |
| Table 2 M5 | 29 | 7.0e-01 | 2.6e-01 | 1.8e+00 |
| Table 4, Panel B M1 | 23 | 3.6e-01 | 2.2e-01 | 1.2e+00 |
| Table 4, Panel B M2 | 23 | 3.4e-01 | 2.2e-01 | 1.2e+00 |
| Table 4, Panel B M3 | 23 | 3.0e-01 | 2.2e-01 | 1.2e+00 |
| Table 4, Panel B M4 | 25 | 3.1e-01 | 2.4e-01 | 1.3e+00 |
| Table 4, Panel B M5 | 25 | 3.7e-01 | 2.4e-01 | 1.5e+00 |
| Table 4, Panel B M6 | 28 | 5.8e-01 | 2.5e-01 | 1.6e+00 |
| Table 6 controls | 22 | 3.5e-01 | 2.3e-01 | 1.2e+00 |
| Table 6 single | 28 | 6.1e-01 | 2.3e-01 | 1.7e+00 |
| Table 6 joint | 29 | 6.1e-01 | 2.5e-01 | 1.6e+00 |
| Table 5 (13 rows) | 52 | 1.6e-01 | 1.6e-01 | 0.0e+00 |

## 2. Additional checks (not reported as manuscript numbers)

- **Zero crossing vs. significance threshold.** The estimated slope of facial energy turns positive at the 38th percentile of negative words; it becomes significant (Johnson-Neyman) at the 65th.
- **Boundary on the probability scale.** The 95% simulation band of the funding gain excludes zero from the 6600th percentile on (log-odds scale: 65th).
- **Bootstrap draws without a region.** In 6% of the 991 bootstrap draws, passion pays significantly nowhere; the 38th-to-90th interval for the threshold refers to the other draws. Median share of pitches in the region: 35% (95% interval 0% to 65%).
- **Small subsets and separation.** Logit fits that did not converge or have a coefficient beyond 10 in absolute value (a dummy perfectly predicts funding), out of 400 subsets each: about 100 pitches 322; about 150 pitches 213; about 230 pitches 82; about 300 pitches 14. Share significant among the clean fits only: 18%, 34%, 61%, 79% (all fits: 21%, 32%, 62%, 80%). Older statsmodels versions (0.14) stop with an error on some of these fits and drop them, which moves two of the all-fits shares by one point. Bootstrap draws that did not converge: 54 of 991; both random-half fits converged: yes.
- **Resolution in time.** Facial energy measured in each third of the pitch, times negative words: first third b = 0.30 (0.10), p = .002; second third b = 0.24 (0.10), p = .012; last third b = 0.29 (0.10), p = .004. Facial energy correlates .79, .77, .78 across thirds.
- **Is the jingle just unreliability?** Alpha across thirds: facial energy .91, vocal energy .95, verbal arousal .45. Jingle correlations corrected for attenuation: facial energy with vocal energy .13.
- **How large could the pruned effects be?** 95% confidence intervals (log-odds per SD): joy [-0.20, 0.20]; smile [-0.18, 0.30]; positive face [-0.08, 0.37]; positive-face index [-0.16, 0.29]; index x negative words [-0.20, 0.17].
- **Events per parameter.** 156 funded pitches, 26 parameters in Table 2, Model 3 (6.0 events per parameter). Sparse controls (no industry dummies, no season effects, 12 parameters): interaction b = 0.27 (0.10), p = .005; slope at the 90th percentile 0.67, at the 10th 0.06; Johnson-Neyman share 62%.
- **BIC.** Controls 697.0, + six cues 719.7, + joint term 717.9 (lower is better; the manuscript reports AIC only).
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
