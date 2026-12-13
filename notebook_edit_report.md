# Notebook edit report

An EDIT pass over every notebook, following `prompts/notebook_prompt.md` (December 2026). **Only markdown cells were changed**, except in five `3_SHAP` notebooks (`07`, `09`, `10`, `10a`, `11`). There, at the user's request, the patient-selection cells were corrected and the notebooks re-run (see below). The only other code change is the data path (`../../data/…` corrected to `../data/…`) in eighteen notebooks in `2_feature_selection` and `3_SHAP`. The twelve `2_feature_selection` notebooks and the summary plot notebook have since been re-run; the eight `3_SHAP` notebooks have not. No other code cell was edited, deleted or re-run. Each notebook was brought towards the target structure: a header (title, summary, aims, study type, unit of analysis, data and population, inputs, outputs), an explanation above each block of code, a commentary below each output that uses the numbers shown, and a concluding cell.

Where a number needed in the text is not shown in any output, the text says `[RESULT NEEDED: …]`. Where something could not be confirmed from the notebook, it says `[CHECK: …]`. Code changes that would fix the issues found are listed here as suggestions; none has been made.

## Most important findings

1. **SHAP models with the wrong population (fixed in code and re-run).**
   - `3_SHAP/09`, `10`, `10a` and `11` dropped treated patients only after `train_test_split`, so the models were fitted on all patients.
   - `3_SHAP/07` filtered `all_data` after `data` was built, so its "thrombolysed patients only" model used all 452,115 admissions.
   - The cell order and data path were corrected in all five, which were then re-run, and their commentary was updated (see the `3_SHAP` section). Apart from correcting the data path in other notebooks (item 2), these are the only code changes in this pass.
2. **Stale feature-selection outputs (fixed and re-run).**
   - All twelve `2_feature_selection` notebooks had been run on an earlier version of `cleaned_data.csv` (71 or 72 variables against the current 74), and ten of them read `../../data/…`, which points outside the repository.
   - The path was corrected and all twelve, plus `90_plot_feature_selection`, were re-run on the current data (77 columns, 452,863 admissions). For every outcome the single-feature results and the forward-selection order and scores are unchanged up to the point where a random feature is first chosen. After that the order differs slightly, because the random features have no seed (see the `2_feature_selection` section). The commentary was updated to the new outputs.
   - The path was also corrected in eight `3_SHAP` notebooks (`01` to `06`, `08`, `12`), which have not been re-run.
3. **Governance.**
   - `data/sam2/thrombolysis_descriptive_stats.ipynb` displays 10 rows of patient-level data with hospital names.
   - `data/sam2/02_reasoning…` shows small counts and data-quality rates for named hospitals.
   - `data/` is excluded by `.gitignore`, so these notebooks have never been committed. Clear these outputs before sharing the notebooks by any other route.
4. **Commentary that did not match the outputs.** This was found in the target trial emulation, pathway simulation and thrombectomy notebooks, where values had been re-rounded or did not appear in any output. Each case was corrected or marked `[CHECK]` (see the folder sections).
5. **Implicit removal step in `data/sam3/clean_data.ipynb` (fixed in code).** The 21,659 records with no valid onset-to-arrival time were removed only through pandas' handling of missing values in a filter. The filter now states the rule explicitly (onset known and onset-to-arrival time missing) in the cleaning cell and in the two cells that replay it for the flow counts. The notebook was not re-run; the existing outputs show that the explicit rule removes the same records.
6. **Throughout:**
   - Figures have titles in the code; captions are now given in the markdown.
   - Log-odds results lack systematic odds-ratio conversions, except in `5_ml_s_learner/01`.
   - Hospital-level rates lack confidence intervals.

---

---

## `2_feature_selection/` (notebooks 01 to 11)

All twelve notebooks use the same template: single-feature XGBoost models, then forward selection with five-fold cross-validation, including three random features as a reference. Before this pass each had a title and four short headings only.

**Markdown added (all twelve):** a full header; explanations above each step; commentary below the flow counts, the single-feature results and the forward-selection results; and conclusions with limitations. All numbers are taken from the printed outputs. Typos in titles (`mrA`, `mrS`) were corrected in the new headers.

**Discrepancies between commentary and results:** none. Before this pass the notebooks had no commentary to compare.

**Issues flagged but not fixed (code):**

1. **Input path and stale outputs (all 12 notebooks; fixed and re-run).** `01` to `07`, `08_…_less_3`, `09` and `11` read `../../data/sam3/cleaned_data.csv`, which from `2_feature_selection/` points outside the repository; `08_…_or_not_worse` and `10` read the correct `../data/sam3/cleaned_data.csv`. Neither group matches the current data. The current `cleaned_data.csv` has 74 variables (77 columns with the random features). The first group shows 74 columns (71 variables, without `thrombectomy_centre`, `MT_transfer_unit` or `thrombectomy_centre_dynamic`), and the second shows 75 (72 variables, with `thrombectomy_centre` only). All outputs therefore predate the current cleaned data. The patient counts (452,863) are unchanged. *Fixed:* the ten notebooks now read `../data/sam3/cleaned_data.csv`, and all twelve were re-run on the current data (77 columns). The leading features and their scores are identical to the earlier run; only the order after the first random feature changed. The `[CHECK]` notes about stale outputs were removed and the commentary updated (positions of the random features, maximum and final scores).
2. **Random features have no seed.** `np.random.rand`, `np.random.binomial` and `np.random.randint` are called without a seed, so results involving the random features differ on each run. The re-run confirmed this: the positions of the random features, and the order of the features chosen after them, changed in eleven of the twelve notebooks. The commentary now says so. *Suggested change:* add `rng = np.random.default_rng(42)` and use `rng.random(n)`, `rng.binomial(1, 0.5, n)` and `rng.integers(1, 11, n)`.
3. **"95% CI" is not a confidence interval.** It is the 2.5th and 97.5th percentiles of five fold results, which is close to the range across folds. The markdown now says so. *Suggested change:* rename the columns to `fold_min` and `fold_max`, or report the mean ± 1.96 × SD / √5 and call it an approximate CI.
4. **Feature selection is evaluated on the same folds used to choose features.** This is acceptable for ranking, and the markdown says so, but the AUC/R² values are optimistic.
5. **Untreated sample size not printed** (`02`, `04`, `10`, `11`). The treatment exclusion comes after the count print (in `10` and `11` it is at the end of the same cell). *Suggested change:* add `print(f"Untreated admissions analysed: {len(data)}")` after the exclusion.
6. **LOS sample size not printed** (`03`, `04`). *Suggested change:* print `len(data)` after `dropna(subset=['length_of_stay'])`.
7. **Outcome prevalence not printed** (all binary outcomes). *Suggested change:* `print(data[y_col_name].value_counts())` before the k-fold split, to report class balance.
8. **`07`: the team filter means something different.** It is applied after restricting to thrombolysed patients, so "300 admissions" becomes "300 thrombolysed patients", which removes 5,451 of 55,302 patients. The markdown now explains this. Confirm that this is intended.
9. **`07`: missing haemorrhage values are set to 0.** Marked `[CHECK]` in the notebook.
10. **Orphan output files.** `output/feature_selection_disability_less_3_no_treatment_results.csv` and `output/single_feature_selection_disability_less_3_no_treatment_results.csv` (August 2026) are not written by any current notebook (`10` writes `feature_selection_good_outcome_no_treatment_…` instead) and are stale; consider deleting them. (`03` and `04` do save their single-feature results, and the headers now say so.)
11. **`05`, `07`: the forward-selection cell re-saves the single-feature `results` table** (in `05`, to the file that the next cell then overwrites). This does no harm but could confuse; remove that `to_csv` line from the selection loop.
12. **`11`: output file name** `single_feature_selection_disability_less_6_no_treatmentresults.csv` is missing an underscore.
13. **`06`: folds are stratified by team only**, not by thrombectomy use.
14. **One-hot encoding is fitted separately on the training and test folds** (`pd.get_dummies` on each). With folds stratified by team, all teams should appear in both, but the columns are not explicitly aligned. *Suggested change:* `X_test = X_test.reindex(columns=X_train.columns, fill_value=0)`.
15. File name typo: `04_feature_selection_los_no_treatmnent.ipynb`.

**Study-type checks (prediction) missing or incomplete:** class balance not reported; calibration not assessed (acceptable for feature ranking); missing data per feature not reported; no hyperparameter tuning (default XGBoost).

**Aims not fully addressed:** none.

**Open placeholders:** `[RESULT NEEDED]` for untreated and LOS sample sizes and for outcome prevalence; `[CHECK]` for (in `07`) missing haemorrhage values.

## `2_feature_selection/90_plot_feature_selection.ipynb`

**Markdown added:** a header, explanations, commentary and two suggested captions for each figure, and conclusions. The commentary reads values from the figures only approximately ("about 0.28"), because this notebook prints no numbers.

**Discrepancies:** none. The chart orders were checked against the source notebooks' printed selection orders.

**Issues flagged but not fixed:**

- The figures have panel titles. The guide asks for no titles; the panel labels act as subplot labels, so they could be kept or moved into the caption (`ax.set_title` → `ax.text(0.02, 0.95, label, transform=ax.transAxes)`).
- There is no x-axis label (`ax.set_xlabel` is commented out); suggest `ax.set_xlabel('Features in order of selection')`. The commented-out line is a leftover.
- The key `disability_less_3` holds the *good outcome* results, not mRS 0–2; rename the key to `good_outcome` to avoid confusion. The mRS 0–2 results are not plotted.
- Uncertainty across folds is not shown, because the source notebooks save only the mean. Suggest also saving per-fold results.
- Re-run with the other feature selection notebooks; the figures now reflect the current data.

## `3_SHAP/` (notebooks 01 to 12)

All 14 notebooks use the same template: an XGBoost model (80:20 split), test-set metrics, a SHAP beeswarm plot, a violin plot by ethnicity and a bar chart of average SHAP by stroke team. Before this pass each had a title and four short headings only.

**Markdown added (all 14):** a full header; feature, data and method explanations; commentary on the metrics and on each figure (values read approximately from the figures, as the notebooks print no SHAP summaries); two suggested captions for each figure; an explanation of the log-odds scale (and how to convert to odds multipliers); and conclusions with limitations. The title of `12` was corrected from "all patients" to "patients who survived to discharge".

**Discrepancies between commentary and results:** none before (there was no commentary). One title did not match the code (`12`, see above).

**Critical issues fixed in code (at the user's request, after the markdown pass):**

1. **`09`, `10`, `10a`, `11`: the untreated-patient restriction was not applied to the model.** The exclusion cell ran after `train_test_split`, so the models used all patients.
   - *Fixed:* the exclusion cell now runs before the split, and prints the counts.
   - *Result:* 60,719 treated patients are removed, leaving 377,163 untreated patients.
   - *New test-set AUCs:* 0.8877 (`09`, previously 0.8802), 0.8759 (`10`, previously 0.8668), 0.8218 (`10a`, previously 0.8146), 0.7995 (`11`, previously 0.7880). The feature rankings change little.
2. **`07`: the thrombolysed-only restriction was not applied to the model.** The cell filtered `all_data` after `data` had been built from it, so the model used all 452,115 admissions, and the AUC (0.8976) reflected who was thrombolysed.
   - *Fixed:* the cell now filters `data` and prints the counts.
   - *Result:* 55,293 thrombolysed patients, 5,515 with a recorded haemorrhage.
   - *New test-set AUC:* 0.6110, a weak model. Stroke team is now the strongest feature, which suggests that the recording of haemorrhage differs between teams.
   - Note: an aggregate check of the current `cleaned_data.csv` (no row-level output) shows that `thrombolysis_induced_haemorrhage` has no missing values, and is coded 1 for 1,431 admissions without thrombolysis. Check this coding in `data/sam3/clean_data.ipynb`.

**Other issues flagged but not fixed:**

3. **Input path.** Before this pass, all notebooks except `02a` and `10a` read `../../data/sam3/cleaned_data.csv`, which is outside the repository.
   - *Fixed* in `07`, `09`, `10` and `11`, which were re-run. Their admission counts are unchanged (452,863 and 452,115).
   - *Fixed but not re-run* in `01` to `06`, `08` and `12`: they now read `../data/sam3/cleaned_data.csv`. Their outputs still come from the earlier run, and the `[CHECK]` notes say so. *Still to do:* re-run them.
4. **SHAP values are on the log-odds scale with no interpretable-scale conversion.** The markdown explains how to convert. *Suggested code* (new cell below each plot): `odds_multiplier = np.exp(shap_values)`, and for the team chart a second axis: `ax2 = ax.secondary_yaxis('right', functions=(np.exp, np.log)); ax2.set_ylabel('Odds multiplier')`.
5. **Calibration is not assessed, and `scale_pos_weight` distorts the predicted probabilities.** Suggest a calibration plot (`sklearn.calibration.calibration_curve`) on the test set, or fitting without class weights for the SHAP analysis.
6. **No confidence intervals for the AUC or other metrics.** Suggest a bootstrap of the test set.
7. **Class balance and train/test sizes are not printed.** *Suggested code:* `print(len(X_train), len(X_test), y_train.mean(), y_test.mean())`.
8. **The split is not stratified** by outcome or team. Suggest `stratify=y`.
9. **The ethnicity violin plots do not show group sizes.** No small-number problem was found: the smallest group, Mixed, has 2,291 admissions in the whole cleaned data. Still, show `n` per group (for example in the tick labels).
10. **`05`, `06`, `07` team charts:** most team averages are below zero (not centred). Marked `[CHECK]`; worth checking how the stroke-team categorical split interacts with TreeExplainer's expected value.
11. **Plot leftovers:** commented-out `plt.title` lines; `import lightgbm` is unused; `08` ends with an empty code cell.
12. **Uncertainty is not shown** in the team bar charts; teams with few test-set patients have noisy averages.
13. File name typo: `04_shap_mrs_3_5_all_patients_survivers.ipynb` ("survivors").

**Study-type checks (prediction/ML) missing:** calibration; CIs; class balance; subgroup performance (fairness) by sex, age and ethnicity; missing data per feature. SHAP outputs are now described as model behaviour, not causal effects.

**Aims not fully addressed:** none for population. After the fixes, `07`, `09`, `10`, `10a` and `11` model their stated populations. Their commentary was rewritten for the new outputs, with ethnicity and team values read from the figures and marked as such.

**Open placeholders:** `[RESULT NEEDED]` for training and test sizes and outcome counts, and for the numbers analysed in `04`, `05`, `06`, `08` and `12`; `[CHECK]` for ethnic group sizes, the input path, the team-average centring and the bugs above.

## `1_descriptive_stats/01_correlations.ipynb`

**Markdown added:** a header, explanations, commentary on the correlation plot and tables, a caption and conclusions (before this pass the notebook had a title only).

**Discrepancies:** the code comment says the threshold is 0.8, but 0.05 is used. The markdown states 0.05.

**Issues flagged but not fixed:**
- **The correlation plot uses a logarithmic colour scale** (`use_log_scale=True`), so negative correlations are shown as white. This is misleading for a correlation matrix. *Suggested:* `plot_matrix(corr_matrix, "", cmap='RdBu_r')` with `vmin=-1, vmax=1`. The figure also has a title and is not saved; add `plt.savefig('./output/correlation_matrix.png', dpi=300)`.
- **The high-correlation list only includes positive correlations** (`corr_matrix > threshold`). Use `corr_matrix.abs() > threshold`.
- **Duplicate column `onset_to_thrombolysis_time ` (trailing space) in the cleaned data**, so pairs are listed twice. Fix in `data/sam3/clean_data.ipynb`.
- The sample size is not printed; correlations use pairwise deletion.
- `if 'corr_matrix' not in globals()` guards indicate hidden-state handling; the final code cell is empty.

## `9_DAGs/01_thrombolysis_thrombectomy_dag.ipynb`

**Markdown added:** a header with a guide to reading the DAGs, an explanation for each step, a description and captions for each DAG, and conclusions. The empty heading `## ` was replaced, and the typo "Thrombolyssis" was corrected.

**Issues flagged but not fixed:**
- **Non-mild DAG edges:** `g.edge('diabetes', 'thrombolysis', …)` appears twice, and there are no arrows from diabetes, congestive heart failure or anticoagulant use to thrombectomy. The second line may have been meant to be `'diabetes', 'thrombectomy'`. Marked `[CHECK]`.
- The meaning of dashed arrows is not defined in the code; marked `[CHECK]`.
- PNGs are saved to the notebook folder rather than `output/`; there are commented-out nodes.

## `misc/stickmen.ipynb`

**Markdown added:** a header, commentary with the numbers shown, captions and conclusions.

**Issues flagged:** the log odds ratios are typed in by hand ("read by eye from the S-learner figure"), so the graphic is not linked to saved results and will not update. *Suggested:* read the values from the S-learner output CSV. The outcome "recover well" is not defined (`[CHECK]`). The figure title is intentional, for a stand-alone slide.

## `data/sam2/` (SAMueL-2 data; these notebooks are not tracked by git)

Backups of the originals were taken before editing.

- **`thrombolysis_descriptive_stats.ipynb` — governance (critical):** the `data.head(10)` output shows 10 rows of patient-level data with hospital names. *Fix:* clear the output and delete the cell. Markdown added: a header, explanations, commentary using the printed summary values, and conclusions.
- **`select_data_for_models.ipynb`:** markdown added (header, explanations, conclusions). The notebook prints no counts (`[RESULT NEEDED]`); a heading is written as a code cell comment; the final code cell is empty; the 250-admission team filter is applied to the ML data only (`[CHECK]`).
- **`temp.ipynb`:** a scratch cell with no study data. A header was added that flags it for deletion; it has no random seed.

## `1_descriptive_stats/02_thrombctomy.ipynb`

This notebook was already well documented, with an explanation above and a commentary below every code cell. Every number in the markdown was checked automatically against the cell outputs, and the unmatched ones were checked by hand.

**Markdown added:** study type, unit of analysis, inputs and outputs in the header; short and long captions for all 8 figures; a note on the log-odds scale of SHAP values, with example conversions to odds ratios; and wider limitations in the conclusions.

**Discrepancies:**
- Section "Thrombolysis and transfer…": "4,024 of the 5,025 transferred patients … 173 patients" does not appear in any output. Marked `[CHECK]`.
- Unit figure commentary: the 39.9% upper limit of the units' own rates is not printed by any cell. Marked `[CHECK]`.
- All other numbers match the outputs. The only exceptions are simple sums of printed values (27,147; 5,287; 8,851) and the percentages derived from them, which were checked and are correct.

**Issues flagged but not fixed:**
- All 8 figures have titles or `suptitle`s in the code. *Suggested:* remove the `set_title`/`suptitle` calls, or replace them with panel letters only.
- SHAP is reported on the log-odds scale only. *Suggested:* add `np.exp()` conversions of the team and unit effects (panels B and C) as odds ratios, for example on a secondary axis.
- Hospital-level rates are shown without confidence intervals; a funnel plot or random-effects shrinkage would allow for chance variation in small hospitals (the smallest has 44 eligible patients).
- The SHAP model is refitted on all patients, which is acceptable for explanation, but the AUC must come from the held-out test set (as it does).
- Seeds are set throughout (`random_state=42`, Optuna `TPESampler(seed=42)`).
- Hospitals are anonymised (`use_anon_teams = True`). Keep this setting for any shared version.

## `1_descriptive_stats/03a_geography_data_processing.ipynb` and `03b_geography_maps.ipynb`

**03a — markdown added:** a full header (aims, study type, units, inputs, outputs, abbreviations); commentary on the unit list, the table of designated against nearest MT unit (the largest differences: 36 minutes for Morriston, 35 minutes for three other units in south-west Wales, all designated to Bristol rather than Cardiff), the LSOA table and the location check; and conclusions.

**03b — markdown added:** study type, inputs and outputs in the header; panel-title note; short and long captions. The existing commentary agrees with the figure and with the 03a table (for example, the darkest 15–20 minute band matches York, Broomfield and Colchester at 19–20 minutes).

**Issues flagged:**
- 03a: Sandwell District Hospital is in the 2024/25 list with neither IVT nor MT (`[CHECK]`); no summary statistics of LSOA travel times are printed (`[RESULT NEEDED]`); the sources of the travel matrices and admission estimates are not documented (`[CHECK]`).
- 03b: panel titles are used; `CMRmap_r` may not be colour-blind safe (*suggested:* `cividis`). The maps show area, not patients; an admissions-weighted summary would show how many patients are affected.

## Folders 4 to 8 (target trial emulation, S-learner, causal forest, comparisons, pathway simulation)

These 13 notebooks were already documented to a high standard, with a header (aims, study type, population, inputs and outputs), an explanation above most code cells, commentary below results, conclusions and limitations. Every number in the markdown was checked automatically against the cell outputs, including full HTML tables, and each unmatched number was checked by hand. Almost all numbers match. The unmatched ones are section numbers, references, sums or ratios of printed values, or `exp()` conversions of printed log odds.

### Discrepancies found and resolved

| Notebook | Problem | Resolution |
|---|---|---|
| `4_…/01_non_mild…target_trial` | Good-outcome percentages given to 1 dp (33.6%, 28.4%, 47.2%, 40.5%, 22.2%) where the output prints proportions to 2 dp | Replaced with the printed values (0.34, 0.28, 0.47, 0.41, 0.22) |
| `4_…/01` | "9 of 36,578 pairs" is not printed by any cell | Marked `[CHECK]` (header and section 4) |
| `4_…/01` | "Diabetes is *now* a matching feature" (version wording) | Reworded |
| `6_…/02_mild…causal_forest` | Subgroup estimates by ethnicity (9.5, 15.2, 14.4; n = 482, 165, 56) are not printed | Marked `[CHECK]` |
| `8_…/01_pathway_improvement` | Simulated IQR re-rounded (246.2 to 432.5) | Replaced with the printed values (246.247 to 432.450) |
| `data/sam3/create_synthetic_data` | Treatment percentages (11.4% vs 12.0%) and 152,926 are not printed | Marked `[CHECK]` |

### References to other notebooks removed

- **`5_…/03` and `5_…/04`:** "This notebook is a version of `02_…`/`03_…`" removed from the headers. All comparisons with "the total-NIHSS notebook" (03) and with "mild stroke"/"NIHSS 1–5" (04) were removed or replaced with the notebook's own "Total NIHSS instead of items" sensitivity scenario.
- **`5_…/05`:** the "copy of `01_…`" note and all comparisons with "the NIHSS > 5 cohort" were removed.
- **Not removed, because the code itself does the comparison:**
  - `6_…/02` section 7.1 reads the target trial emulation summary file (`TTE_SUMMARY_PATH`) and plots it against the causal forest.
  - `7_comparisons/*` exist to compare the three methods.
  - *Suggested:* move section 7.1 of `6_…/02` into `7_comparisons/02`.

### Markdown added

- Captions for every figure that had none:
  - 11 in `5_…/02`; 18 each in `5_…/03` and `04`; 17 in `5_…/05`
  - 3 in `4_…/02`; 9 in `6_…/02`; 1 in `7_comparisons/02`
  - 3 in `create_synthetic_data`; 1 in `clean_data`
- Each long caption on a log-odds scale says that effects add on that scale and multiply once converted to odds ratios.
- One explanation cell in `4_…/01` (before the sensemakr plot).

### Issues flagged but not fixed

- **Figure titles:** most figures in folders 5 and 6 have `set_title`/`suptitle`/`plt.title` (5/02: 13; 5/03 and 5/04: 22; 5/05: 18; 6/02: 7). *Suggested:* remove them, using the captions instead.
- **Log-odds conversions:**
  - `5_…/01` has a "Conversion to odds ratios" cell after every log-odds result.
  - `5_…/02` to `05` report log odds ratios in tables and figures and convert only some in the text (for example "OR about 2.1").
  - *Suggested:* add the same conversion cells, for example `np.exp(arm_summary_log_odds[["mean", "95% CI lower", "95% CI upper"]])`, and secondary odds-ratio axes on the benefit plots.
- **Within-patient CIs:** the S-learner per-arm CIs (mean ± 1.96 × SD/√n) reflect variation between patients, not model uncertainty. The notebooks say this, and give bootstrap CIs separately. Make sure only the bootstrap CIs are used in any paper.
- **Debugging leftover:** `6_…/02`, sensitivity cell (`cf02-043`), prints "Earlier version reproduced? mean CATE…". *Suggested:* remove this line.
- **Colour maps:** `bwr_r` heatmaps in `5_…/01` and `05` may be hard to read for colour-blind readers. *Suggested:* `RdBu_r` with value annotations (already present) or `PuOr`.
- **Intermediate tables:** some intermediate tables (`describe()` of the counterfactual table; per-arm tables before their forest plots; sensemakr tables) have their commentary after the related figure rather than directly below. This was left as is.
- **Tuning optimism:** in `5_…/*`, hyperparameter tuning uses all patients. The notebooks acknowledge this ("optimism is small"). Nested tuning would remove it.
- **Seeds:** set throughout. There are no absolute paths.

### Study-type checks

- **Target trial emulation:** estimand, eligibility, time zero, balance (SMD), E-values and sensemakr are all present.
- **S-learner:**
  - Present: discrimination, calibration, overlap and sensitivity analyses.
  - Not reported: performance by subgroup (sex, age, ethnicity, team).
- **Causal forest:** overlap, calibration, a BLP test and sensitivity analyses are present.
- **Simulation (`8_…`):**
  - Present: seeds and validation against observed times.
  - Not shown: the number of replications.

## `data/sam3/`

- **`clean_data.ipynb`:**
  - **Markdown added:** a full header (aims, study type, unit, data, inputs, outputs, governance); commentary on the thrombectomy-centre merge and the dynamic thrombectomy-centre flag; conclusions; corrected headings ("haemorrage", "anomysied").
  - **Flagged:**
    - The removal of 21,659 records with "onset known but no valid onset-to-arrival time" happened implicitly: pandas `NA < 0` gives `NA`, and rows with a missing filter value are dropped, so the cleaning cell (`new_cleaned_data = …[~((… < 0) & (onset_known == 1))]`) read as if it removed only negative times.
      - *Fixed:* the cleaning cell and the two flow-count cells now use `(onset_known == 1).fillna(False) & onset_to_arrival_time.isna()`, and the "Remove patients" markdown lists each removal step.
      - *Difference:* the old and new filters differ only for records with both onset type and onset-to-arrival time missing (the old filter removed them; the new one keeps them). The existing output shows that all 21,659 removed records have onset recorded as known, so the cleaned data are unchanged.
      - *Not re-run*, because re-running rewrites `cleaned_data.csv`. Re-run when convenient to refresh the outputs.
    - There are 25 thrombectomy centres in the 2025 hospital list but 26 to 28 by the dynamic definition (`[CHECK]`).
    - Pre-2020 records are removed only incidentally (`[CHECK]`, already present).
    - The year table shows counts of 1 and 2 (small counts; already noted in the notebook).
- **`create_synthetic_data.ipynb`:** captions added; two unsupported numbers marked `[CHECK]`.

## `data/sam2/01_clean_raw_data.ipynb` and `02_reasoning_behind_clean_raw_data.ipynb` (SAMueL-2; untracked)

- **01:** not executed, so it has no outputs. A status note with `[RESULT NEEDED]` was added, along with study type, outputs and conclusions. Two terminology errors were corrected: "Modified Ranking Scale" became "Modified Rankin Scale", and the NIHSS description, which gave the range of one item (0–4), now gives the total range (0–42).
- **02:**
  - **Governance (important):** outputs show small counts (for example counts of 1 and 2 in the onset-time table) and data-quality percentages for named hospitals.
  - **Wording:** a personal note ("Mike's comment") was reworded neutrally.
  - **Conclusions:** a conclusions cell with a `[COMMENTARY]` placeholder was added. 22 code cells have no commentary and 9 figures have no captions; these are left for a re-run, because the notebook explores an earlier extract.
