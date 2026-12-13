# TRIPOD+AI (2024) — Reporting clinical prediction models that use regression or machine learning methods

## When to use these guidelines

Use TRIPOD+AI when writing, reviewing or auditing any study that **develops a prediction model, evaluates its performance (internal or external validation), or updates it**, for an individual's:

- **diagnosis** (probability a condition is present now), or
- **prognosis** (probability of a future outcome).

It applies **regardless of the modelling method** — logistic/Cox regression, penalised regression, tree ensembles (XGBoost, random forests), neural networks, deep learning on images or text, etc.

TRIPOD+AI **supersedes TRIPOD 2015** for new work (see `TRIPOD.md` only for legacy papers).

**Use something else when:**

| Situation | Use |
|---|---|
| Aim is causal/aetiological (effect of an exposure or treatment) | STROBE / RECORD / TARGET |
| Clustered data (multicentre, IPD meta-analysis) | TRIPOD+AI **plus TRIPOD-Cluster** |
| Large language model studies | TRIPOD-LLM |
| Randomised trial evaluating an AI intervention | CONSORT-AI / SPIRIT-AI |
| Early-stage live clinical evaluation of AI decision support | DECIDE-AI |
| Appraising risk of bias in a prediction model study | PROBAST / PROBAST+AI (appraisal, not reporting) |

Item labels: **D** = applies to development studies, **E** = applies to evaluation (validation) studies, **D;E** = both.

**Reference:** Collins GS, Moons KGM, Dhiman P, Riley RD, Beam AL, Van Calster B, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ* 2024;385:e078378. Also see the TRIPOD+AI for Abstracts checklist and the expanded checklist in the BMJ supplement. Website: https://www.tripod-statement.org

---

## Key links

| Resource | Link |
|---|---|
| Official TRIPOD website (TRIPOD+AI and abstract checklists) | https://www.tripod-statement.org |
| TRIPOD+AI statement (BMJ 2024;385:e078378) | https://doi.org/10.1136/bmj-2023-078378 |
| TRIPOD+AI full text (PubMed Central) | https://pmc.ncbi.nlm.nih.gov/articles/PMC11019967/ |
| TRIPOD+AI expanded checklist ("E&E light", BMJ supplement PDF) | https://www.bmj.com/content/bmj/suppl/2024/04/18/bmj-2023-078378.DC6/colg078378.wt1.pdf |
| TRIPOD-Cluster (clustered / multicentre data, BMJ 2023) | https://doi.org/10.1136/bmj-2022-071018 |
| TRIPOD-LLM (large language models, Nat Med 2025) | https://doi.org/10.1038/s41591-024-03425-5 |
| TRIPOD-LLM interactive checklist | https://tripod-llm.vercel.app/ |
| PROBAST+AI (risk-of-bias appraisal, BMJ 2025) | https://doi.org/10.1136/bmj-2024-082505 |
| Riley et al. — minimum sample size for prediction models (BMJ 2020) | https://doi.org/10.1136/bmj.m441 |
| EQUATOR Network library (search for TRIPOD family) | https://www.equator-network.org |

---

## Instructions for the AI

1. Determine whether the study is development, evaluation, or both. Apply only relevant items (D, E, D;E).
2. TRIPOD+AI emphasises **fairness, open science, data leakage and usability** more than TRIPOD 2015 — give these items explicit attention.
3. For ML models, check particularly: data partitioning and leakage (12a), hyperparameter tuning (12c), class-imbalance methods and their effect on calibration (13), and how the model can be accessed (22).
4. Never fabricate performance metrics, sample sizes, hyperparameters, code links or ethics details. Use `[TODO: ...]` placeholders.
5. When auditing, classify each item as **Reported / Partially reported / Not reported / Not applicable**, with location and action needed.
6. The abstract has its own checklist (TRIPOD+AI for Abstracts) — flag if it has not been followed.

---

## Checklist (27 items, 52 sub-items, paraphrased)

### Title
- **1 (D;E)** — Identify the study as developing or evaluating a multivariable prediction model, the target population and the outcome predicted.

### Abstract
- **2 (D;E)** — Follow the TRIPOD+AI for Abstracts checklist.

### Introduction
- **3a Background (D;E)** — Healthcare context (including diagnostic vs prognostic) and rationale for developing/evaluating the model, with reference to existing models.
- **3b (D;E)** — Target population and intended purpose of the model in the care pathway, including its intended users (clinicians, patients, public).
- **3c (D;E)** — Known health inequalities between sociodemographic groups.
- **4 Objectives (D;E)** — Specific objectives, including whether the study develops, evaluates, or both.

### Methods
- **5a Data (D;E)** — Data sources, separately for development and evaluation (e.g. RCT, cohort, routine care, registry), the rationale for using them, and their representativeness. Describe any synthetic data.
- **5b (D;E)** — Dates of collected participant data, including start and end of accrual and, where applicable, end of follow-up.
- **6a Participants (D;E)** — Setting (e.g. primary care, secondary care, general population), including number and location of centres.
- **6b (D;E)** — Eligibility criteria, including any restrictions on continuous variables (e.g. age range).
- **6c (D;E)** — Details of any treatments received and how they were handled during development or evaluation.
- **7 Data preparation (D;E)** — Any data pre-processing, cleaning and quality checking, including whether these were similar across relevant sociodemographic groups.
- **8a Outcome (D;E)** — Clearly define the outcome, including the time horizon, how and when assessed, the rationale for the assessment method, and whether it is consistent across sociodemographic groups.
- **8b (D;E)** — If outcome assessment needs subjective interpretation, the qualifications and demographics of assessors.
- **8c (D;E)** — Any actions to blind outcome assessment.
- **9a Predictors (D)** — Choice of initial predictors (e.g. literature, earlier models, all available) and any pre-selection before model building.
- **9b (D;E)** — Clearly define all predictors, including how and when measured, and any actions to blind assessment.
- **9c (D;E)** — If predictor measurement needs subjective interpretation, the qualifications and demographics of assessors.
- **10 Sample size (D;E)** — How the study size was arrived at, separately for development and evaluation, with justification that it was sufficient, including any sample size calculation.
- **11 Missing data (D;E)** — How missing data were handled; reasons for omitting any data.
- **12a Analytical methods (D)** — How data were used for development and evaluation (e.g. partitioning, including sample size considerations), and whether data leakage was avoided.
- **12b (D)** — How predictors were handled (functional form, rescaling, transformation, standardisation).
- **12c (D)** — Model type, rationale, all model-building steps including hyperparameter tuning, and internal validation method.
- **12d (D;E)** — How heterogeneity in estimates and performance across clusters (hospitals, countries) was handled and quantified (see TRIPOD-Cluster).
- **12e (D;E)** — Performance measures (with rationale) and plots used to assess model performance (e.g. discrimination, calibration, clinical utility), and, if relevant, how models were compared.
- **12f (E)** — Any model updating (e.g. recalibration) arising from evaluation, overall or for particular groups or settings.
- **12g (E)** — How model predictions were calculated for evaluation (e.g. formula, code, object, API).
- **13 Class imbalance (D;E)** — If class-imbalance methods were used, state why and how, and any methods used to recalibrate predictions afterwards.
- **14 Fairness (D;E)** — Any approaches used to address model fairness and their rationale.
- **15 Model output (D)** — Specify the output (probabilities, classification). Give details and rationale for any classification and how thresholds were identified.
- **16 Training vs evaluation (D;E)** — Identify any differences between development and evaluation data in healthcare setting, eligibility, outcome and predictors.
- **17 Ethical approval (D;E)** — Name the ethics committee that approved the study and describe participant consent or the waiver.

### Open science
- **18a Funding (D;E)** — Funding sources and funders' role.
- **18b Conflicts of interest (D;E)** — Any conflicts of interest and financial disclosures for all authors.
- **18c Protocol (D;E)** — Where the protocol can be accessed, or state none was prepared.
- **18d Registration (D;E)** — Registry and registration number, or state not registered.
- **18e Data sharing (D;E)** — Data availability, including whether and how data can be accessed and any restrictions.
- **18f Code sharing (D;E)** — Analytical code availability, including how it can be accessed and under what conditions.

### Patient and public involvement
- **19 (D;E)** — Describe any patient and public involvement during design, conduct, reporting, interpretation or dissemination, or state none.

### Results
- **20a Participants (D;E)** — Flow of participants, including numbers with and without the outcome and, where applicable, summary of follow-up time. A diagram may help.
- **20b (D;E)** — Characteristics overall and, where applicable, for each data source or setting, including key dates, predictors, treatments, sample size, number of outcome events, follow-up time and missing data. Report important demographic differences.
- **20c (E)** — For evaluation, compare the distribution of important predictors (demographics, predictors, outcome) with the development data.
- **21 Model development (D;E)** — Number of participants and outcome events in each analysis (development, hyperparameter tuning, evaluation).
- **22 Model specification (D)** — Details of the full model (formula, code, object, API) so predictions can be made for new individuals and independent evaluation/implementation is possible, including any access restrictions (e.g. freely available, proprietary).
- **23a Model performance (D;E)** — Performance estimates with confidence intervals, including for key subgroups (e.g. sociodemographic). Consider plots.
- **23b (D;E)** — If examined, heterogeneity in model performance across clusters.
- **24 Model updating (E)** — Results from any model updating, including the updated model and its performance.

### Discussion
- **25 Interpretation (D;E)** — Overall interpretation of the main results, including fairness considerations in the context of the objectives and previous studies.
- **26 Limitations (D;E)** — Limitations (e.g. non-representative sample, sample size, overfitting, missing data) and their effects on bias, statistical uncertainty and generalisability.
- **27a Usability in context (D)** — How poor-quality or unavailable input data (e.g. missing predictor values) should be assessed and handled when the model is used.
- **27b (D)** — Whether users need to interact with the model in handling input data or using it, and what expertise is required.
- **27c (D;E)** — Next steps for future research, with a view to applicability and generalisability.

---

## Common gaps to look for

- **Data leakage:** preprocessing, imputation, feature selection or oversampling done before the train/test split.
- Random train/test split used where a temporal or geographic split would better reflect intended use; not justified.
- Hyperparameter search space and tuning procedure not reported.
- Calibration missing or only a Hosmer–Lemeshow test; no calibration plot.
- No clinical utility assessment (e.g. decision curve analysis) when the model is intended to guide decisions.
- SMOTE/undersampling used without addressing the resulting miscalibration.
- No subgroup performance by sex, age, ethnicity, deprivation — fairness not addressed.
- Sample size not justified (e.g. no reference to Riley et al. minimum sample size criteria).
- Model not made available (no code, object, equation or API).
- No patient and public involvement statement.
- Abstract not following TRIPOD+AI for Abstracts.

## Suggested audit output format

| Item | D/E | Requirement (short) | Status | Location | Action needed |
|---|---|---|---|---|---|
| 12a | D | Partitioning; no leakage | Partial | Methods 2.4 | State imputation was fitted on training fold only |
