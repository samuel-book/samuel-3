# Review report: `03_target_trials_all_patients_treatments.ipynb`

**Mode:** REVIEW (no cells changed). Assessed against the notebook review guidelines (`prompts/notebook_prompt.md`) and the TARGET statement (`guidelines/TARGET.md`), since this notebook is a comparative/causal target trial emulation.

**Overall:** this is a strong, carefully built notebook. The header's numeric claims were spot-checked against every downstream results cell and all matched exactly — a genuine strength, given 39 trial groups × 5 outcomes × 14 sensitivity analyses. The target-trial-vs-emulation table (cell 1), the flow diagram with explicit unique-patient vs matched-pair counts (cell 51), and the sensitivity/E-value/Sensemakr package (section 8) go beyond what is typically seen in an analysis notebook. The findings below are about closing specific gaps, not about the soundness of the overall design.

Cell numbers below are 0-indexed positions in the notebook as currently saved (e.g. "cell 31" is the 32nd cell).

---

## Findings by severity

### Critical

**C1. No small-count suppression check on subgroup/categorical breakdowns**
- **Where:** Section 6.5 Discharge destination, code cell 47 (`discharge_destination_results = analyse_outcome(...)`); also any outcome table for the smallest trial groups (e.g. group 39, NIHSS 21–25: IVT late + MT late (perfusion), 51 pairs).
- **Issue:** `analyse_outcome`/`categorical_stats` (cell 28) compute and save percentages in up to 6 destination categories for each of 34 groups, with no check for small cells. For the smaller groups (down to 51 pairs), a single patient in a category is ~2% — a count below the stated default suppression threshold of 10 — and is fully recoverable by back-calculating from the published percentage and `n_pairs` (both are in the same saved CSV/chart). The same risk applies to any binary/continuous subgroup output for the smallest groups where `treated_events`/discordant-pair counts could be small.
- **Fix:** add a check (e.g. flag or suppress any category/cell with fewer than 10 patients) before `results.to_csv(...)` / `display(...)` in `analyse_outcome`, and before saving `discharge_destination_stats.csv`. At minimum, flag this for manual review before the tables/figures leave the project.

### Important

**I1. Figures lack the required short/long captions**
- **Where:** notebook-wide — every figure (cells 31, 35, 39, 43, 47, 51, 117, 121 ×2, 125 ×5).
- **Issue:** `SHOW_FIGURE_TITLES = False` correctly removes in-figure titles, but none of the "Results" cells below a figure provide the two suggested captions (a short one for presentations, a long self-contained one for a paper) required by the Figures rule.
- **Fix:** add a short "Suggested captions" sub-bullet under each figure's Results cell.

**I2. Abstract/header does not state that data are observational or that patients were not randomised, and omits immortal-time bias from the top-line caveats**
- **Where:** cell 0 (Summary/header).
- **Issue:** TARGET 1a/1b expect the abstract itself to state that observational data were used and that individuals were not randomly assigned. The header says "Design: Emulation of 39 target trials..." without this explicit caveat (it only appears, implicitly, in the protocol-vs-emulation table in cell 1). Separately, the single biggest design limitation — that "treated" is based on treatment received at any point in the admission, so patients who died or deteriorated before they could be treated are counted as untreated (flagged candidly in section 9's Limitations as "immortal time bias, favours treatment") — is not mentioned in the header's conclusion, even though it is the limitation most likely to inflate the treatment benefit.
- **Fix:** add one sentence to the header stating the data are observational/non-randomised, and one clause in the Conclusion noting that whole-admission treatment ascertainment biases toward treatment benefit (partially tested by the section 8.5 landmark analysis).

**I3. No pre-matching baseline comparison**
- **Where:** Section 5, code cell 24.
- **Issue:** TARGET item 9 and the comparative/causal study-type check ask for balance "ideally before and after adjustment." Only the post-match SMDs are shown; there is no baseline comparison of treated patients against the full untreated pool before matching, so a reader cannot see how much imbalance the exact matching actually removed.
- **Fix:** add an unmatched-SMD column (treated vs. the full untreated pool in the same band) alongside the existing post-match SMD.

**I4. Concluding cell does not address the perfusion-imaging dimension of the stated aim**
- **Where:** cell 127 (Section 9) vs. cell 0 (Aim).
- **Issue:** The Aim explicitly includes "...and, for late treatment, the use of perfusion imaging." Section 6 results touch on perfusion-imaging subgroups in passing (e.g. cell 32), but section 9's Observations/Conclusions never synthesise whether perfusion imaging made a difference.
- **Fix:** add one Observation/Conclusion bullet summarising the perfusion-imaging comparisons (e.g. "late MT with perfusion imaging" vs. without, where both exist).

**I5. No clustering by stroke team in the variance estimates**
- **Where:** Section 6 methods (cell 27) and all paired tests in cell 28; the clustering structure only surfaces later, in sensitivity analysis 8.9 (cell 93), which reports 116 stroke teams.
- **Issue:** Patients are nested within ~116 stroke teams, which plausibly share unmeasured site-level factors (protocols, case mix, thrombectomy access). McNemar/paired-t/Wilcoxon tests treat pairs as independent and do not account for this clustering, so confidence intervals may be somewhat too narrow. This is analogous to the control-reuse non-independence that the notebook already discloses for sensitivity analysis 8.7, but it isn't raised for the primary analysis or listed in the Limitations (cell 127), which lists "unaccounted... clustering" nowhere even though the REVIEW checklist specifically asks for it.
- **Fix:** add a line to Limitations noting that stroke-team clustering is not accounted for in the paired variance estimators; optionally add a cluster-robust sensitivity check.

**I6. Package versions are not recorded**
- **Where:** Section 1 Set-up (cells 2–3).
- **Issue:** Random seeds are set (good), but there is no record of pandas/numpy/scipy/statsmodels/matplotlib versions, which matters here because cell 111 explicitly notes PySensemakr is incompatible with pandas 3 — i.e. package versions are already known to affect behaviour in this notebook.
- **Fix:** add a cell printing `pd.__version__`, `np.__version__`, `scipy.__version__`, `statsmodels.__version__`, `matplotlib.__version__`.

**I7. No plausibility checks on treatment-time variables**
- **Where:** Section 2, code cell 12 (`onset_to_thrombolysis_time`, `onset_to_thrombectomy_time`); reused throughout section 8.
- **Issue:** The early/late classification (and the whole trial-group design) depends on these minute-denominated times, but there is no assertion on plausible ranges (e.g. non-negative, below some clinically plausible ceiling). An uncaught data error (e.g. a time of 100,000 minutes, or a negative value from a data-entry mistake) would silently be classed as "late" without being caught.
- **Fix:** add assertions, e.g. `assert (data["onset_to_thrombolysis_time"].dropna() >= 0).all()` and a sanity ceiling check, reporting counts of any failures rather than hard-failing if out-of-range values are expected to occur in real registry data.

**I8. Sensemakr validation claim has no visible supporting cell**
- **Where:** cell 111 markdown ("The implementation reproduces the package's published Darfur example") and cell 113 (`sensemakr_analysis`).
- **Issue:** Per the Accuracy rule, claims should be traceable to a visible output. This is a methodological validation claim rather than a reported result, but as written a reader cannot verify it from the notebook — there is no cell reproducing the Darfur numbers alongside the published values.
- **Fix:** either add a short validation cell comparing this implementation's output on the Darfur example to the published sensemakr values, or rephrase as "validated separately against the sensemakr R package's Darfur example (not shown)" and point to where that validation lives.

**I9. Identifying assumptions are implicit rather than named and justified**
- **Where:** cell 1 (Methods, point 4 "Matching") and cell 18.
- **Issue:** TARGET 6g/7g ask for the identifying assumption (conditional exchangeability given the matching variables) to be stated explicitly, with justification for the chosen variable set. The notebook gives a one-line rationale ("related to both the likelihood of treatment and outcome") but does not name the assumption or justify the specific five variables (e.g. via a DAG or explicit subject-matter reasoning for why these five and not others).
- **Fix:** add a sentence naming the assumption (conditional exchangeability given `MATCHING_FEATURES`, consistency, positivity) and briefly justifying the variable set; this can point to the sensitivity analyses (8.2, 8.4, 8.12) as the empirical check on this assumption.

**I10. TARGET items 17–21 (ethics, registration, data/code sharing, funding, conflicts of interest) are entirely absent**
- **Where:** not present anywhere in the notebook.
- **Issue:** Expected at the manuscript stage, not necessarily in the analysis notebook itself, but flagged here as a reporting-readiness gap per the REVIEW mode instructions.
- **Fix:** no notebook change needed now; ensure the eventual manuscript includes these five items.

### Minor

**M1. Cell 17 states an unverified result as settled fact, one cell before it is confirmed**
- **Where:** Section 3, code cell 16 → markdown cell 17.
- **Issue:** Cell 17 says the five "IVT late (perfusion)" groups "contain no patients" — this is a result of the later matching step (cell 20), not of cell 16 (which only displays the static `trial_groups.csv` definitions). Cell 14 correctly hedges the same statement ("expected to be empty"); cell 17 should use the same hedge, or move the claim to sit after cell 20's output where it is first evidenced.

**M2. `ALL_FEATURES = list(set(...))` relies on Python set ordering**
- **Where:** Section 1, code cell 9.
- **Issue:** Harmless for correctness (column order doesn't affect any downstream calculation here), but set iteration order is not guaranteed stable across interpreter runs, which sits oddly in a notebook that is otherwise careful about reproducibility (fixed seeds throughout). Use `list(dict.fromkeys(...))` for a deterministic, order-preserving union.

**M3. Chart significance markers don't distinguish "not significant" from "no valid p-value"**
- **Where:** `plot_paired_results`, code cell 28 (`sig = (res["p_value_holm"] < 0.05)`).
- **Issue:** Groups with `p_value_holm` = NaN (no discordant pairs, failed test, etc.) render identically to genuinely non-significant groups (both unfilled markers). A reader can't tell the two apart from the chart alone (the saved CSV does distinguish them).

**M4. Background/rationale and data-source description are thin (TARGET items 2, 4, 5)**
- **Where:** cell 1 (References) and cell 10/11.
- **Issue:** Acceptable for an analysis notebook, but the eventual paper will need: prior trial evidence motivating the 270-minute cut-off and the choice of strategies (only the target-trial framework and E-value/Sensemakr references are cited, not IVT/MT efficacy trials), and SSNAP's original purpose/geography/setting/data-quality metrics (currently just "SSNAP stroke admissions in England and Wales, 2020–2025").

---

## TARGET checklist (21 items)

| # | Item | Status | Location | Action needed |
|---|---|---|---|---|
| 1a | Abstract: observational data emulating a target trial; summary of eligibility/strategies/EOF/outcomes/contrasts; avoid "trial" implying randomisation | Partially reported | Cell 0 | Add explicit "observational, not randomised" statement (I2) |
| 1b | Abstract: data sources named; not randomly assigned | Partially reported | Cell 0 | As above |
| 1c | Abstract: key assumptions, methods, precision, conclusions | Partially reported | Cell 0 | Point estimates and ranges given; CIs and assumptions not summarised at abstract level |
| 2 | Background / knowledge gap | Not reported (notebook-appropriate) | — | Add to manuscript only |
| 3 | Causal question (PICO-style) | Reported | Cell 0 (Aim) | — |
| 4 | Rationale for this data/design; prior trials | Partially reported | Cell 4 (one-line), cell 1 (references) | Cite IVT/MT efficacy trials motivating strategies/cut-off |
| 5 | Data sources: purpose, type, geography, setting, period, quality | Partially reported | Cell 0, cell 10 | Add SSNAP purpose/quality-metric detail for manuscript |
| 6a–6h | Target trial specification (eligibility, strategies, assignment, follow-up, outcomes, contrasts, assumptions, analysis plan) | Reported (strong) | Cell 1 (table), cell 1 (methods list) | 6g: name the exchangeability assumption explicitly (I9) |
| 7a–7f | Emulation mapping (eligibility, strategies, assignment, follow-up, outcomes, contrasts) | Reported (strong) | Cells 1, 10–20 | — |
| 7g | Identifying assumptions: justification for variable set | Partially reported | Cells 1, 18 | Add justification/DAG reasoning (I9) |
| 7h(i) | Modifications for observational data, models, software | Reported | Cells 20, 28 | — |
| 7h(ii) | All sensitivity analyses with biases addressed | Reported (strong) | Section 8 (14 analyses) | — |
| 8 | Participant selection, flow diagram, units distinguished | Reported (strong) | Cell 51 | — |
| 9 | Baseline data, before/after adjustment | Partially reported | Cell 24 | Add pre-match comparison (I3) |
| 10 | Follow-up length/reasons ended | Reported | Cell 1 (table) | — |
| 11 | Missing data | Reported | Cells 53–55 | — |
| 12 | Outcome frequency/distribution by strategy | Reported | Section 6 | — |
| 13 | Effect estimates with precision | Reported (strong) | Section 6 | — |
| 14 | Additional analyses | Reported (strong) | Section 8 | — |
| 15 | Interpretation | Reported | Cell 127 | Add perfusion-imaging synthesis (I4) |
| 16 | Limitations | Reported (strong) | Cell 127 | Add clustering (I5), sharpen immortal-time framing (I2) |
| 17 | Ethics | Not reported | — | Add to manuscript |
| 18 | Registration | Not reported | — | Add to manuscript |
| 19 | Data/code sharing | Not reported | — | Add to manuscript |
| 20 | Funding | Not reported | — | Add to manuscript |
| 21 | Conflicts of interest | Not reported | — | Add to manuscript |

---

## Study-type checks (comparative/causal, target trial emulation)

| Check | Status |
|---|---|
| Estimand stated (population, strategies, outcome, contrast, time zero) | Met — cell 1 table |
| Confounding approach explicit, with balance diagnostics and positivity/overlap | Met for post-match balance; pre-match balance missing (I3) |
| Immortal time, time-varying confounding, selection bias at entry | Immortal time disclosed and partially tested (8.5); not surfaced in header (I2) |
| Sensitivity analyses (unmeasured confounding, E-values) | Exceeded — 14 analyses including E-values and Sensemakr |

---

## Reproducibility

- Execution counts are sequential (1–34), consistent with a clean top-to-bottom run.
- Relative paths used throughout; no absolute paths found.
- Random seeds fixed and recorded (`RANDOM_SEED = 42`; sensitivity seeds `1_000_003 * i`).
- Key assertions present (NIHSS band contiguity, flow-count consistency with `data`).
- Gaps: package versions not recorded (I6); no range/plausibility assertions on treatment-time variables (I7); `ALL_FEATURES` ordering is non-deterministic (M2, cosmetic only).

---

## Discrepancies between commentary and results

None found. The header's numeric claims (matching rate, good-outcome differences by band/treatment, death differences, sensitivity-analysis summaries, E-values) were checked against every downstream results cell they summarise and matched in every case.

## Open placeholders

None found (`[RESULT NEEDED]`, `[CHECK]`, `[COMMENTARY: to be written after run]` do not appear anywhere in the notebook).

## Aims not fully addressed

- The perfusion-imaging dimension of the stated Aim is analysed in section 6 but not synthesised in the concluding cell (I4).
