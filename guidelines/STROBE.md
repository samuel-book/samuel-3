# STROBE — Strengthening the Reporting of Observational Studies in Epidemiology

## When to use these guidelines

Use STROBE when writing, reviewing or auditing a report of an **observational study** where the investigators did not assign the exposure. It covers the three main designs:

- **Cohort studies** (prospective or retrospective)
- **Case-control studies**
- **Cross-sectional studies**

Apply it to manuscripts, analysis write-ups, notebook summaries intended for publication, protocols-to-paper drafts and peer review comments.

**Use a more specific guideline instead of, or in addition to, STROBE when:**

| Situation | Use |
|---|---|
| Study uses routinely collected data (EHR, registries, claims, audit data such as SSNAP, HES, CPRD) | **RECORD** (extends STROBE — use both) |
| Study explicitly emulates a target trial to estimate a causal effect of an intervention | **TARGET** (standalone; STROBE/RECORD can supplement) |
| Study develops or validates a diagnostic/prognostic prediction model | **TRIPOD+AI** |
| Randomised trial | CONSORT (not covered here) |
| Systematic review / meta-analysis | PRISMA (not covered here) |

STROBE is a **reporting** guideline, not a tool for judging study quality or risk of bias.

**Reference:** von Elm E, Altman DG, Egger M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement. *Lancet* 2007;370:1453–7 (also PLoS Med, BMJ, Ann Intern Med, Epidemiology). Explanation & Elaboration: Vandenbroucke JP, et al. *PLoS Med* 2007;4:e297. Website: https://www.strobe-statement.org

---

## Key links

| Resource | Link |
|---|---|
| Official STROBE website | https://www.strobe-statement.org |
| STROBE checklists (cohort, case-control, cross-sectional, combined) | https://www.strobe-statement.org/checklists/ |
| EQUATOR Network — STROBE page (incl. extensions) | https://www.equator-network.org/reporting-guidelines/strobe/ |
| EQUATOR interactive STROBE checklist | https://resources.equator-network.org/reporting-guidelines/strobe/strobe-checklist.html |
| STROBE statement (PLoS Med 2007, open access) | https://doi.org/10.1371/journal.pmed.0040296 |
| STROBE Explanation & Elaboration (PLoS Med 2007) | https://doi.org/10.1371/journal.pmed.0040297 |
| STROBE statement (Ann Intern Med 2007) | https://doi.org/10.7326/0003-4819-147-8-200710160-00010 |
| STROBE extensions list | https://www.strobe-statement.org/links/ |
| RECORD (extension for routinely collected data) | https://www.record-statement.org |

---

## Instructions for the AI

1. Identify the design (cohort, case-control, cross-sectional). Several items have design-specific wording — apply the right variant.
2. Check whether RECORD, TARGET or TRIPOD+AI also applies (see table above) and flag it.
3. When **writing**, make sure each item below is addressed somewhere in the manuscript. Do not invent details (dates, numbers, ethics approvals, funding) — insert a clearly marked placeholder such as `[TODO: recruitment dates]` instead.
4. When **auditing**, go item by item and classify each as: **Reported** (give location), **Partially reported** (say what is missing), **Not reported**, or **Not applicable** (say why).
5. Prefer the substance of the item over its position — items can be met in supplementary material if the main text points there.
6. Items marked * should be given separately for cases and controls (case-control), or for exposed and unexposed groups (cohort and cross-sectional) where relevant.

---

## Checklist (22 items, paraphrased)

### Title and abstract
- **1a** — Name the study design in the title or abstract using a commonly recognised term.
- **1b** — Give an informative, balanced abstract summarising what was done and what was found.

### Introduction
- **2 Background/rationale** — Explain the scientific background and why the study was done.
- **3 Objectives** — State specific objectives, including any pre-specified hypotheses.

### Methods
- **4 Study design** — Present the key design elements early in the paper.
- **5 Setting** — Describe the setting, locations and relevant dates: recruitment, exposure, follow-up and data collection periods.
- **6 Participants**
  - *Cohort:* eligibility criteria, sources and methods of selecting participants, and methods of follow-up. For matched studies, give matching criteria and the number exposed and unexposed.
  - *Case-control:* eligibility criteria, sources and methods for identifying cases and selecting controls, and the rationale for the choice of cases and controls. For matched studies, give matching criteria and number of controls per case.
  - *Cross-sectional:* eligibility criteria, sources and methods of selecting participants.
- **7 Variables** — Clearly define all outcomes, exposures, predictors, potential confounders and effect modifiers. Give diagnostic criteria where applicable.
- **8\* Data sources/measurement** — For each variable, give the data source and how it was measured or assessed. Describe comparability of assessment methods if there is more than one group.
- **9 Bias** — Describe efforts to address potential sources of bias.
- **10 Study size** — Explain how the study size was arrived at.
- **11 Quantitative variables** — Explain how quantitative variables were handled in the analysis; if grouped, say which groupings were chosen and why.
- **12 Statistical methods**
  - (a) All statistical methods, including those used to control for confounding.
  - (b) Methods used to examine subgroups and interactions.
  - (c) How missing data were addressed.
  - (d) *Cohort:* how loss to follow-up was addressed. *Case-control:* how matching of cases and controls was addressed. *Cross-sectional:* analytical methods accounting for the sampling strategy, if relevant.
  - (e) Any sensitivity analyses.

### Results
- **13\* Participants**
  - (a) Numbers of individuals at each stage — potentially eligible, examined for eligibility, confirmed eligible, included, completing follow-up and analysed.
  - (b) Reasons for non-participation at each stage.
  - (c) Consider a flow diagram.
- **14\* Descriptive data**
  - (a) Characteristics of participants (demographic, clinical, social) and information on exposures and potential confounders.
  - (b) Number of participants with missing data for each variable of interest.
  - (c) *Cohort:* summarise follow-up time (e.g. average and total).
- **15\* Outcome data** — *Cohort:* number of outcome events or summary measures over time. *Case-control:* numbers in each exposure category, or summary measures of exposure. *Cross-sectional:* number of outcome events or summary measures.
- **16 Main results**
  - (a) Unadjusted estimates and, if applicable, confounder-adjusted estimates with their precision (e.g. 95% CI). Make clear which confounders were adjusted for and why they were included.
  - (b) Category boundaries when continuous variables were categorised.
  - (c) If relevant, consider translating relative risk estimates into absolute risk for a meaningful time period.
- **17 Other analyses** — Report other analyses done (subgroups, interactions, sensitivity analyses).

### Discussion
- **18 Key results** — Summarise key results with reference to study objectives.
- **19 Limitations** — Discuss limitations, considering sources of potential bias or imprecision, and both the direction and magnitude of any potential bias.
- **20 Interpretation** — Give a cautious overall interpretation considering objectives, limitations, multiplicity of analyses, results from similar studies and other relevant evidence.
- **21 Generalisability** — Discuss the external validity of the results.

### Other information
- **22 Funding** — Give the source of funding and the role of funders for this study and, if applicable, for the original study on which this article is based.

---

## Common gaps to look for

- Design not named in title/abstract, or mislabelled (e.g. "retrospective study" with no design).
- Dates of the study period missing.
- Confounders listed without saying how they were chosen (e.g. DAG, prior literature).
- Only adjusted estimates reported; unadjusted estimates omitted.
- Only relative measures given — no absolute risks or risk differences.
- Missing data mentioned only as "complete case analysis" with no counts per variable.
- Causal language ("effect", "reduces") used in conclusions without justification for causal interpretation.
- Limitations listed without discussing the likely direction and size of bias.
- Flow of participants not reported, so readers cannot see how the analytic sample was derived.

## Suggested audit output format

| Item | Requirement (short) | Status | Location | Action needed |
|---|---|---|---|---|
| 1a | Design in title/abstract | Partial | Abstract l.2 | Add "retrospective cohort" to title |
