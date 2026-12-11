# SAMueL-3: Stroke Audit Machine Learning

Causal machine learning and target trial emulation to estimate the effects of intravenous thrombolysis (IVT) and mechanical thrombectomy (MT) on outcomes at hospital discharge after ischaemic stroke, and how those effects vary with stroke severity and patient characteristics. The analyses use national stroke audit (SSNAP) data for England and Wales.

Project repository: https://github.com/samuel-book/samuel-3

Unless stated otherwise, a **good outcome** is a discharge modified Rankin Scale (mRS) of 0–2, or a discharge mRS no worse than the pre-stroke mRS. Notebooks also report mRS 0–2 alone and other outcome definitions as sensitivity analyses.

Within each folder, notebooks are numbered in the order they are intended to be run.

**Notebook review (December 2026).** Every notebook has been through a markdown-only edit pass against `prompts/notebook_prompt.md`. Each now has a header (aims, study type, population, inputs and outputs), explanations, commentary that matches the outputs, suggested figure captions and conclusions. Problems found in the code or outputs were not fixed; they are listed, with suggested code, in [`notebook_edit_report.md`](notebook_edit_report.md). Text marked `[CHECK: …]` or `[RESULT NEEDED: …]` in a notebook still needs attention. The main problems are:

- **`3_SHAP/07`, `09`, `10`, `10a` and `11`:** the patient selection (thrombolysed patients only, or untreated patients only) is applied after the model data are built, so these models are fitted on all patients. The results do not yet describe the population in the notebook titles.
- **`2_feature_selection/`:** the outputs come from an earlier version of `cleaned_data.csv`, and most notebooks read `../../data/…` rather than `../data/…`. Re-run them after correcting the path.
- **`data/sam2/`:** two notebooks display patient-level rows or small counts with hospital names. Clear these outputs before sharing.

## Folders

### `1_descriptive_stats/`

Descriptive statistics.

- `01_correlations.ipynb`: correlations between variables in the data.
- `02_thrombctomy.ipynb`: thrombectomy use, and variation between stroke teams in transfer for thrombectomy.
- `03a_geography_data_processing.ipynb`: prepares the geographical data for `03b`: finds the nearest mechanical thrombectomy (MT) unit for each stroke unit and each small area (LSOA), with road travel times, using the 2024/25 stroke unit list.
- `03b_geography_maps.ipynb`: maps road travel time from every LSOA in England to an MT centre under three pathways (direct to the nearest MT centre; to the nearest thrombolysis unit then its designated MT centre; to the nearest thrombolysis unit then the MT centre nearest to it), the extra time each transfer pathway adds, and where designated transfers send patients further than the nearest MT centre.

Results are saved in `output/`.

### `2_feature_selection/`

Forward feature selection for outcomes and for treatment use, for all patients and for untreated patients.

- `01_feature_selection_disability.ipynb`: disability (mRS) at discharge.
- `02_feature_selection_disability_no_treatment.ipynb`: disability (mRS) at discharge, untreated patients.
- `03_feature_selection_los.ipynb`: length of stay.
- `04_feature_selection_los_no_treatmnent.ipynb`: length of stay, untreated patients.
- `05_feature_selection_thrombolysis.ipynb`: use of thrombolysis.
- `06_feature_selection_thrombectomy.ipynb`: use of thrombectomy.
- `07_feature_selection_thrombolysis_induced_haemorrhage.ipynb`: thrombolysis-induced haemorrhage, in patients who received thrombolysis.
- `08_feature_selection_disability_less_3.ipynb`: mRS 0–2 at discharge.
- `08_feature_selection_disability_less_3_or_not_worse.ipynb`: good outcome (mRS 0–2, or not worse than pre-stroke) at discharge.
- `09_feature_selection_disability_less_6.ipynb`: mRS 0–5 (survival) at discharge.
- `10_feature_selection_disability_less_3_no_treatment.ipynb`: good outcome (mRS 0–2, or not worse than pre-stroke) at discharge, untreated patients.
- `11_feature_selection_disability_less_6_no_treatment.ipynb`: mRS 0–5 (survival) at discharge, untreated patients.
- `90_plot_feature_selection.ipynb`: plots the feature selection results.

### `3_SHAP/`

Outcome and treatment-use models explained with SHAP values.

- `01_shap_survival_all_patients.ipynb`: survival, all patients.
- `02_shap_mrs_0_2_all_patients.ipynb`: mRS 0–2 at discharge, all patients.
- `02a_shap_good_outcome_all_patients.ipynb`: good outcome at discharge, all patients.
- `03_shap_mrs_3_5_all_patients.ipynb`: mRS 3–5 at discharge, all patients.
- `04_shap_mrs_3_5_all_patients_survivers.ipynb`: mRS 3–5 at discharge, all surviving patients.
- `05_thrombolysis_use_all_patients.ipynb`: use of thrombolysis.
- `06_thrombectomy_use_all_patients.ipynb`: use of thrombectomy.
- `07_thrombolysis_induced_haemorrhages.ipynb`: thrombolysis-induced haemorrhage, intended for patients who received thrombolysis (the current outputs use all patients; see the review note above).
- `08_shap_los_all_patients.ipynb`: length of stay, all patients.
- `09_shap_survival_untreated_patients.ipynb`: survival, untreated patients (the current outputs for `09` to `11` use all patients; see the review note above).
- `10_shap_mrs_0_2_untreated_patients.ipynb`: mRS 0–2 at discharge, untreated patients.
- `10a_shap_good_outcome_untreated_patients.ipynb`: good outcome at discharge, untreated patients.
- `11_shap_mrs_3_5_untreated_patients.ipynb`: mRS 3–5 at discharge, untreated patients.
- `12_shap_los_surviving_patients.ipynb`: length of stay, surviving patients.

### `4_target_trial_emulation/`

Target trial emulation, matching treated and untreated patients exactly. `trial_groups.csv` defines the trial groups; `output/` holds result tables and charts.

- `01_non_mild_thrombolysis_thrombectomy_target_trial_good_outcome.ipynb`: IVT and MT strategies in non-mild stroke arriving within 6 hours.
- `02_mild_thrombolysis_by_nihss_1_to_5_target_trial_good_outcome.ipynb`: thrombolysis in mild stroke (NIHSS 1–5) arriving within 4 hours, by individual NIHSS score.
- `03_target_trials_all_patients_treatments.ipynb`: IVT and MT across all stroke severities, with good outcome, death, discharge disability, length of stay and discharge destination as outcomes, plus sensitivity analyses. Each figure is saved in portrait for the journal and, with a `_landscape` suffix, at 16:9 slide size for presentations (the flow diagram is portrait only).

### `5_ml_s_learner/`

S-learner analyses: a single outcome model with treatment as a feature, with effects estimated by switching treatment on and off.

- `01_non_mild_thrombolysis_thrombectomy_s_learner_good_outcome.ipynb`: IVT and MT in non-mild stroke arriving within 6 hours.
- `02_mild_thrombolysis_s_learner_mRS_2.ipynb`: thrombolysis in mild stroke (NIHSS 1–5) arriving within 4 hours. Bootstrap estimates are given overall, by NIHSS score and, for comparison with folders 4 and 6, by onset-to-thrombolysis window (0–180, 180–270 and 270–360 minutes).
- `03_mild_thrombolysis_s_learner_mRS_2_nihss_detail.ipynb`: as `02`, but the models use the 15 NIHSS item scores in place of the total, to show which deficits affect outcome and where thrombolysis is most effective.
- `04_mild_moderate_thrombolysis_s_learner_mRS_2_nihss_detail.ipynb`: as `03`, for moderate stroke (NIHSS 6–10) arriving within 4 hours.
- `05_nihss_over_10_thrombolysis_thrombectomy_s_learner_good_outcome.ipynb`: IVT and MT, and how soon after onset they are given, in stroke with NIHSS > 10 (or a recorded large vessel occlusion) arriving within 6 hours, at stroke teams giving at least 10 thrombectomies.

### `6_ml_double_robust_causal_forest/`

Doubly robust causal forest analyses (EconML) of heterogeneous treatment effects. Results can be compared with folders 4 and 5 (see folder 7).

- `01_non_mild_thrombolysis_thrombectomy_causal_forest_good_outcome.ipynb`: IVT and MT in non-mild stroke arriving within 6 hours.
- `02_mild_thrombolysis_causal_forest_good_outcome.ipynb`: thrombolysis in mild stroke (NIHSS 1–5) arriving within 4 hours.

### `7_comparisons/`

Side-by-side comparison of the causal methods. No new analysis; results are saved in `output/`.

- `01_non_mild_method_comparison_forest_plot.ipynb`: forest plot of the effect of each IVT and MT strategy (early against late treatment) on good outcome in non-mild stroke arriving within 6 hours, as estimated by target trial emulation, causal forest and S-learner.
- `02_mild_method_comparison_forest_plot.ipynb`: the same comparison for thrombolysis in mild stroke (NIHSS 1–5) arriving within 4 hours: forest plots by NIHSS score, and by NIHSS score and onset-to-thrombolysis window (portrait, plus a landscape version for presentations).

### `8_clinical_pathway_simulation/`

Simulation of each stroke team's emergency pathway in England and Wales, replicating the SAMueL-2 hospital improvement model, with outcomes calculated using the `stroke-outcome` package. Helper code is in `pathway_utils/`; results are saved in `output/`.

- `01_pathway_improvement.ipynb`: estimates each team's current pathway from SSNAP data, then the change in thrombolysis use and in discharge disability (mRS), for each team and nationally, with faster arrival-to-scan and scan-to-thrombolysis times, more patients with a known onset time, thrombolysis decisions made as by benchmark teams and earlier arrival by ambulance, alone and combined. Thrombectomy is modelled separately for ischaemic stroke with NIHSS > 5 arriving within 6 hours of known onset.

### `9_DAGs/`

Directed acyclic graphs (DAGs) of the key determinants of treatment use and outcome.

- `01_thrombolysis_thrombectomy_dag.ipynb`: draws the DAGs with Graphviz and saves them as PNGs for non-mild and mild stroke with early arrival.

### `methods/`

A written description of the causal methods ([PDF](methods/samuel_3_causal_methods_description.pdf)) and a plain-language [glossary](methods/causal_methods_glossary.md) of the terms and abbreviations used.

The folder also holds `def_calculate_real_probability.py`, a helper function used by the notebooks.

### `guidelines/`

Reporting guideline checklists in Markdown (STROBE, RECORD, TARGET, TRIPOD, TRIPOD+AI), used to check the notebooks and papers (also bundled in `guidelines.zip`).

### `prompts/`

Prompts used with AI assistants for writing notebooks (`notebook_prompt.md`) and papers (`clinical_data_science_paper_prompt.md`).

### `misc/`

Figures for presentations: a visual abstract, a pathway infographic, patient and public involvement (PPI) images, and `stickmen.ipynb`, which draws the stick-figure infographic of recovery with thrombolysis and thrombectomy by time to treatment.

### `data/`

Input data: SSNAP-derived datasets (`sam2/`, `sam3/`) and SSNAP annual reports. The patient-level data come from the Sentinel Stroke National Audit Programme (SSNAP) and are not publicly available; access is through the data controller, the Healthcare Quality Improvement Partnership (HQIP). The environment includes `cryptpandas` for reading encrypted DataFrames, although none of the current notebooks uses it.

- `sam3/clean_data.ipynb`: cleans the SAMueL-3 extract (2020–2025) and writes `cleaned_data.csv` and `cleaned_data_anon_teams.csv`, the inputs to the analysis notebooks, with a record of the cleaning steps and numbers excluded.
- `sam3/create_synthetic_data.ipynb`: builds a shareable synthetic version of the cleaned data (in `sam3/synthetic_data/`), with outcomes related to patient characteristics and treatment as in the real data, for demonstrating the S-learner code without access to the real data.
- `sam2/`: notebooks from the earlier SAMueL-2 data (`01_clean_raw_data.ipynb`, `02_reasoning_behind_clean_raw_data.ipynb`, `select_data_for_models.ipynb`, `thrombolysis_descriptive_stats.ipynb`, and `temp.ipynb`, a scratch file that can be deleted). These are not used by the SAMueL-3 analyses.
- `geography/`: travel-time matrices, 2025 admission estimates by LSOA, and boundary files used by `1_descriptive_stats/03a` and `03b`.

The `data/` folder is excluded from the git repository (see `.gitignore`), apart from a few files added explicitly.

## Setting up the environment

The conda environment is defined in `sam_3_environment.yml` (Python 3.12):

```bash
conda env create -f sam_3_environment.yml
conda activate sam3
jupyter lab
```

## Licence

MIT — see [LICENSE](LICENSE).
