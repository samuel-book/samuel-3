# TRIPOD (2015) — Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis

## When to use these guidelines

> **Important:** TRIPOD 2015 has been **superseded by TRIPOD+AI (2024)**, which its authors say should be used instead for new work, whether the model uses regression or machine learning. See `TRIPOD+AI.md`.

Use this TRIPOD 2015 file only when:

- reviewing or auditing a **published or in-progress paper that was written against TRIPOD 2015**;
- a journal, funder or systematic review protocol **explicitly requires TRIPOD 2015**;
- assessing older prediction-model literature (e.g. in a systematic review) where TRIPOD 2015 was the standard at the time.

TRIPOD applies to studies that **develop, validate (internally or externally) or update** a multivariable model that predicts an individual's:

- **diagnosis** — probability that a condition is currently present, or
- **prognosis** — probability that an outcome will occur in the future.

It is not for aetiological/causal studies (use STROBE, RECORD or TARGET), and it is a **reporting** guideline, not a risk-of-bias tool (for appraisal use PROBAST / PROBAST+AI).

Study types are labelled: **D** = development, **V** = validation, **D;V** = both.

**Reference:** Collins GS, Reitsma JB, Altman DG, Moons KGM. Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis (TRIPOD): the TRIPOD statement. *BMJ* 2015;350:g7594 (and simultaneous publications). Explanation & Elaboration: Moons KGM, et al. *Ann Intern Med* 2015;162:W1–W73. Website: https://www.tripod-statement.org

---

## Key links

| Resource | Link |
|---|---|
| Official TRIPOD website (all TRIPOD checklists) | https://www.tripod-statement.org |
| EQUATOR Network — TRIPOD page | https://www.equator-network.org/reporting-guidelines/tripod-statement/ |
| TRIPOD statement (BMJ 2015;350:g7594) | https://doi.org/10.1136/bmj.g7594 |
| TRIPOD Explanation & Elaboration (Ann Intern Med 2015) | https://doi.org/10.7326/M14-0698 |
| **TRIPOD+AI (current replacement, BMJ 2024)** | https://doi.org/10.1136/bmj-2023-078378 |
| PROBAST+AI (risk-of-bias appraisal tool, BMJ 2025) | https://doi.org/10.1136/bmj-2024-082505 |

---

## Instructions for the AI

1. If the user is starting new work, recommend TRIPOD+AI and say why (TRIPOD 2015 is superseded).
2. Identify whether the study is development (D), validation (V), or both, and apply only the relevant items.
3. Do not fabricate model coefficients, sample sizes, event counts or performance statistics. Use `[TODO: ...]` placeholders.
4. When auditing, classify each item as **Reported / Partially reported / Not reported / Not applicable**, with location and action needed.

---

## Checklist (22 items, paraphrased)

### Title and abstract
- **1 Title (D;V)** — Identify the study as developing and/or validating a multivariable prediction model, the target population and the outcome predicted.
- **2 Abstract (D;V)** — Summarise objectives, design, setting, participants, sample size, predictors, outcome, analysis, results and conclusions.

### Introduction
- **3a Background (D;V)** — Explain the medical context (diagnostic or prognostic) and rationale, including references to existing models.
- **3b Objectives (D;V)** — Specify whether the study develops, validates, or both.

### Methods
- **4a Source of data (D;V)** — Describe the study design or source of data (e.g. RCT, cohort, registry), separately for development and validation datasets if applicable.
- **4b (D;V)** — Give key study dates, including start and end of accrual and, if applicable, end of follow-up.
- **5a Participants (D;V)** — Key elements of the setting (e.g. primary care, secondary care, general population), number and location of centres.
- **5b (D;V)** — Eligibility criteria.
- **5c (D;V)** — Details of treatments received, if relevant.
- **6a Outcome (D;V)** — Clearly define the predicted outcome, including how and when it was assessed.
- **6b (D;V)** — Report any actions to blind assessment of the outcome.
- **7a Predictors (D;V)** — Clearly define all predictors used, including how and when measured.
- **7b (D;V)** — Report any actions to blind assessment of predictors for the outcome and other predictors.
- **8 Sample size (D;V)** — Explain how the study size was arrived at.
- **9 Missing data (D;V)** — Describe how missing data were handled (e.g. complete-case, single or multiple imputation) with details of any imputation method.
- **10a Statistical analysis (D)** — Describe how predictors were handled in the analyses.
- **10b (D)** — Specify the type of model, all model-building procedures (including predictor selection) and the method for internal validation.
- **10c (V)** — For validation, describe how predictions were calculated.
- **10d (D;V)** — Specify all measures used to assess model performance and, if relevant, to compare multiple models.
- **10e (V)** — Describe any model updating (e.g. recalibration) arising from the validation, if done.
- **11 Risk groups (D;V)** — Give details of how risk groups were created, if done.
- **12 Development vs validation (V)** — For validation, identify any differences from the development data in setting, eligibility criteria, outcome and predictors.

### Results
- **13a Participants (D;V)** — Describe the flow of participants, including numbers with and without the outcome and, if applicable, a summary of follow-up time. A diagram may help.
- **13b (D;V)** — Describe participant characteristics (basic demographics, clinical features, available predictors), including the number with missing data for predictors and outcome.
- **13c (V)** — For validation, compare the distribution of important variables (demographics, predictors, outcome) with the development data.
- **14a Model development (D)** — Specify the number of participants and outcome events in each analysis.
- **14b (D)** — If done, report unadjusted associations between each candidate predictor and the outcome.
- **15a Model specification (D)** — Present the full prediction model so individual predictions can be made (all regression coefficients and the model intercept or baseline survival at a given time point).
- **15b (D)** — Explain how to use the prediction model.
- **16 Model performance (D;V)** — Report performance measures (with confidence intervals) for the prediction model.
- **17 Model updating (V)** — If done, report results from any model updating (model specification, model performance).

### Discussion
- **18 Limitations (D;V)** — Discuss limitations (e.g. non-representative sample, few events per predictor, missing data).
- **19a Interpretation (V)** — For validation, discuss results with reference to performance in the development data and any other validation data.
- **19b (D;V)** — Give an overall interpretation considering objectives, limitations, results from similar studies and other relevant evidence.
- **20 Implications (D;V)** — Discuss the potential clinical use of the model and implications for future research.

### Other information
- **21 Supplementary information (D;V)** — Give information about the availability of supplementary resources such as study protocol, web calculator and datasets.
- **22 Funding (D;V)** — Give the source of funding and the role of funders.

---

## Common gaps to look for

- Full model (intercept/baseline hazard plus all coefficients) not presented, so the model cannot be used or validated.
- Only discrimination (C-statistic/AUC) reported; calibration missing.
- No justification of sample size or events-per-variable.
- Predictor selection by univariable screening without acknowledgement.
- Internal validation by a single random split rather than bootstrapping/cross-validation, without discussion.
- Validation study not comparing case-mix with development data.
- No description of how to use the model in practice.
