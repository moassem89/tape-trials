# Confirmatory study for "Tracing or Guessing?": pre-registration

**Status: approved for registration (14 November 2026).** Drafted with Claude's assistance at the first author's request, from the claims in the paper's version of 13 November 2026. Reviewed by the author who runs the study, whose three comments are incorporated (sections 2, 3 and 6), and approved by the first author. Section 4 amended the same day, before registration (see the amendment there). After registration nothing in it changes; any departure is reported as a deviation. Register it on OSF (Open-Ended Registration, this file attached, under embargo, with an anonymized view-only link for reviewers) **before any model is run on holdout v2**.

Authors: the paper's three authors, withheld here for double-blind review and listed as contributors on the OSF registration. Registration date: as recorded by OSF.

## 1. Why this study

The paper's results come from an exploratory study planned and run by an autonomous research agent (Primus) and later audited by the authors. This study tests the paper's main claims on new items, with a plan fixed in advance, run and verified by the authors.

## 2. Data

- **Items.** Holdout v2: 1,962 items over 500 programs, minted on 6 November 2026 by the paper's generator and filters from a different, unpublished seed, so it is a new set, separate from the paper's 1,960-item corpus. Its row ids follow the same pattern (`APH-XX-NNNN_iN`) but the programs differ; identity is the content, never the id. The item count differs from 1,960 only because of how many rows survived the filters and duplicate removal (5 duplicates dropped here, 4 in the original). It was minted from a seed whose SHA-256 commitment is recorded in the repository (`sealed-holdout/STATUS.md`). No model has been run on it. The file must hash to `0c5929f5ce5bc4da29a3e584c3c92a1efac54065db2434848ca3defeba7f2e61`.
- **Half used.** `split_v2.py` sorts the 500 programs by `sha256("tape-trials route B split v1|" + program_id)`. The first 250 programs form half A, which this study uses. The other 250 form half B, which stays sealed for later models. Every row of a program goes to the same half.
- **Exclusions.** None. A missing or unparseable reply counts as wrong.

## 3. Conditions

The paper's eight configurations, with its settings unchanged (`core/eval-command.sh`), plus three planned additions. The label in the first column is the one used in the paper, the README commands and the result files (where `0.5B` and `1.5B` appear as `0_5B` and `1_5B`).

| Label | Model | Prompt | Output limit |
|---|---|---|---|
| 0.5B | Qwen2.5-0.5B-Instruct | answer-only (`P1_frozen.txt`, digest `81b16855739150d6`) | 4,096 |
| 1.5B | Qwen2.5-1.5B-Instruct | answer-only | 4,096 |
| 3B | Qwen2.5-3B-Instruct | answer-only | 4,096 |
| 7B | Qwen2.5-7B-Instruct | answer-only | 4,096 |
| 14B | Qwen2.5-14B-Instruct | answer-only | 4,096 |
| 7B-R | DeepSeek-R1-Distill-Qwen-7B | answer-only | 16,384 |
| 14B-R | DeepSeek-R1-Distill-Qwen-14B | answer-only | 16,384 |
| 14B-CoT | Qwen2.5-14B-Instruct | tracing (`C3_cot.txt`, digest `fc138ea2ab2e2e3c`) | 16,384 |
| 7B-CoT (new) | Qwen2.5-7B-Instruct | tracing | 16,384 |
| 3B-CoT (new) | Qwen2.5-3B-Instruct | tracing | 16,384 |
| 0.5B-CoT (new) | Qwen2.5-0.5B-Instruct | tracing | 16,384 |

Greedy decoding, one reply per item, the released runner and scorer. The first eight replicate the paper's configurations on new items. The three marked "new" were not run in the paper: they test on new items whether the tracing prompt also raises accuracy at smaller sizes (H8). They are run after the main eight; if time runs out, any not run is reported as a deviation.

**Serving software:** torch 2.13.0, vLLM 0.27.1, transformers 5.15.1, as in the original runs. Any other versions are recorded and reported.

## 4. Setup checks (must pass before any run on holdout v2)

On public items, against the released replies:

- **3B on all 1,180 public items** (`check_public.py`): exact match within 3 points of the released replies, and the same grade on at least 85% of items.
- **14B-CoT and 7B-R on 200 public items** (`check_structure.py`): exact match within 5 points (3 points if 1,000 or more items are run); the share of replies that close their reasoning, the share cut off at the output limit and the share with a parseable answer each within 5 points of the released replies; and the median reply length within 20%.

If a check fails, no run on holdout v2 starts until the cause is found and recorded.

**Amendment before registration (14 November 2026).** The approved draft applied the 85% same-grade rule to all three checks. On an RTX A6000 (the L40S used originally was unavailable on RunPod; versions exactly as pinned), the checks gave:

| Configuration | Items | Exact match (new / released) | Same grade | Character-identical replies |
|---|---|---|---|---|
| 3B | 1,180 | 9.2 / 9.4 | 99.5% | 85.8% |
| 14B-CoT | 200 | 85.0 / 89.0 | 87.0% | 13.0% |
| 7B-R | 200 | 74.0 / 77.0 | 71.0% (fail) | 0.5% |

The 85% rule came from repeat runs on the original hardware, where 6.6–11% of grades changed between runs. On different hardware, greedy decoding diverges at the first token where the arithmetic differs, so long replies part company early. Identical replies fall from 85.8% for 3B's short answers to 0.5% for 7B-R's long reasoning. For the reasoning configurations, per-item agreement therefore measures numerical noise, not the setup. In 7B-R's case the disagreements run both ways (32 items right only in the released run, 26 only in the new one), and exact match is within 3 points. The amended check for 14B-CoT and 7B-R tests what a setup error would change: accuracy and reply structure. Its criteria were fixed before the structure of the new replies was looked at. The original result, this amendment and the change of GPU are reported as deviations.

## 5. Measures

- **Exact match** (primary): every variable right. **Per-variable accuracy** and **changed-variable accuracy** are secondary.
- **Bare-JSON rate:** the share of replies that parse whole as one JSON object.
- **Within-program drop:** for each program with at least two items of different step counts, the exact match on its fewest-step item minus that on its most-step item, averaged over programs.
- **Intervals:** program-level paired bootstrap, 2,000 draws, seed 20261024, 2.5th and 97.5th percentiles (`analyze.py`, identical to the paper's method).

## 6. Hypotheses and decision rules

Each is decided by `analyze.py` exactly as written. All are reported whether supported or not.

| | Prediction | Supported if |
|---|---|---|
| H1 | The tracing prompt raises 14B's exact match | 95% CI of 14B-CoT − 14B lies above 0 |
| H1r | The gain is of the size the paper reports | that CI overlaps the paper's [51.4, 63.7] |
| H2 | Under the answer-only prompt every Qwen2.5-Instruct model scores low | all five exact-match estimates below 30% |
| H3 | From 1.5B up, the answer-only replies are bare JSON | bare-JSON rate at least 95% at 1.5B, 3B, 7B and 14B |
| H4 | Under the answer-only prompt, 14B scores above 0.5B | 95% CI of 14B − 0.5B lies above 0 |
| H5 | 14B loses accuracy from a program's smallest to its largest input, under either prompt | the within-program drop's CI lies above 0 for both 14B and 14B-CoT |
| H6 | The distilled models lose less within programs than 14B | both distilled drops below 14B's (point estimates) |
| H7 | The order of the eight configurations is the paper's | Kendall tau against the paper's order at least 0.85 (at most two neighbouring swaps) |
| H8 (new conditions) | The tracing prompt raises exact match at 7B and at 3B | each 95% CI (7B-CoT − 7B, 3B-CoT − 3B) above 0 |

## 7. Reported without a prediction

The gap between 7B-R and 14B-CoT; the per-variable and changed-variable contrasts (prompt against size); the size of each within-program drop; the tracing gain at 0.5B (0.5B-CoT − 0.5B), reported as exploratory.

**How results are reported.** H1–H7 test the paper's existing claims on new items (replication). H8 is a new confirmatory test of conditions the paper did not run, reported as a new result, not a replication. Everything in this section is exploratory. The paper's paraphrase and confidence experiments are not repeated, and remain results of the exploratory study.

## 8. Runs, reruns and deviations

Each configuration runs once on half A. A run that crashes or is cut short by the machine is rerun in full; the reason is recorded. No run is repeated because of its result. Any change from this plan (software versions, a failed setup check, a rerun, a configuration not run) goes on a dated list of deviations reported with the results.

## 9. Who does what

One author runs the study (environment, rebuild, split, setup checks, runs, analysis). A second author verifies it independently (a separate rebuild of holdout v2 and its halves, the run checks, a rerun of the analysis, a hand check of 20 graded replies per configuration checked). The first author approves this plan and receives the results. Holdout v2 items and model replies are never entered into an AI tool, a repository or cloud storage.
