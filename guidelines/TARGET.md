# TARGET — Transparent Reporting of Observational Studies Emulating a Target Trial

## When to use these guidelines

Use TARGET when writing, reviewing or auditing an **observational study that estimates the causal effect of an intervention (treatment strategy) by explicitly emulating a target trial** — the hypothetical pragmatic randomised trial that would ideally answer the question.

Use it when the study:

- specifies a target trial protocol (eligibility, treatment strategies, assignment, follow-up, outcomes, causal contrasts, analysis plan), and
- maps each component onto observational data (EHR, registry, audit, claims, cohort data), and
- relies on adjustment for baseline (and possibly time-varying) confounders, e.g. via weighting, standardisation/g-formula, cloning-censoring-weighting, sequential trials.

**Scope limits:** TARGET is designed for emulations of **parallel-group, individually randomised** target trials. It does not specifically cover instrumental-variable analyses or other non-adjustment approaches to confounding — these need extra reporting detail beyond TARGET.

**Relationship to other guidelines:**

- TARGET is **standalone** — it was built from CONSORT and STROBE but captures target-trial nuances they miss. Use TARGET as the primary checklist.
- If the data are routinely collected, RECORD items on code lists, linkage and data cleaning are a useful supplement (see `RECORD.md`).
- If the study is a descriptive or associational observational study without an explicit target trial, use STROBE (± RECORD) instead.
- TARGET is a **reporting** guideline, not a risk-of-bias tool (though good TARGET reporting supports appraisal with tools such as ROBINS-I/ROBINS-E).

**Reference:** Cashin AG, Hansford HJ, Hernán MA, Swanson SA, Lee H, Jones MD, Dahabreh IJ, Dickerman BA, et al. Transparent reporting of observational studies emulating a target trial — the TARGET statement. *BMJ* 2025;390:e087179 and *JAMA* 2025;334(12):1084–1093. Website: https://target-guideline.org

---

## Key links

| Resource | Link |
|---|---|
| Official TARGET website (checklist download) | https://target-guideline.org/ |
| EQUATOR Network — TARGET page | https://www.equator-network.org/reporting-guidelines/22462/ |
| TARGET statement, BMJ 2025;390:e087179 (PubMed) | https://pubmed.ncbi.nlm.nih.gov/40903028/ |
| TARGET statement, JAMA 2025;334(12):1084–1093 | https://doi.org/10.1001/jama.2025.13350 |
| TARGET statement, open-access accepted manuscript (Southampton) | https://eprints.soton.ac.uk/507347/1/Revised_TARGET_Statement_Clean.pdf |
| TARGET development protocol (BMJ Open 2023) | https://doi.org/10.1136/bmjopen-2023-074626 |
| Hernán & Robins 2016 — Using big data to emulate a target trial (Am J Epidemiol) | https://doi.org/10.1093/aje/kwv254 |
| ROBINS-I (risk of bias for non-randomised studies of interventions) | https://www.riskofbias.info/welcome/home |
| RECORD (supplement for routinely collected data) | https://www.record-statement.org |

---

## Instructions for the AI

1. Check that the study really is a target trial emulation. If it only uses the phrase loosely, flag this and recommend STROBE (± RECORD).
2. Insist on a clear **two-column structure**: what the *target trial* would do (item 6) vs how it was *emulated* in the data (item 7). A side-by-side table of protocol vs emulation is strongly recommended (not mandatory).
3. Watch for **time-zero alignment**: eligibility, treatment assignment and start of follow-up should coincide. Misalignment (immortal time, prevalent-user bias) is the most common failure.
4. Avoid wording that implies randomisation actually occurred. Do not call the study an "emulated trial" or "trial" without qualification; state explicitly that individuals were not randomised.
5. Never fabricate estimands, assumptions, codes, sample sizes or registration details. Use `[TODO: ...]` placeholders.
6. When auditing, classify each item as **Reported / Partially reported / Not reported / Not applicable**, with location and action needed.

---

## Checklist (21 items, six sections, paraphrased)

### Abstract
- **1a** — Say that observational data were used to emulate a target trial. State the objectives and summarise the target trial: eligibility, treatment strategies, end of follow-up, outcomes and causal contrasts. Avoid labels like "emulated trial" that could be read as a real randomised trial.
- **1b** — Name the data sources and state that individuals were not randomly assigned.
- **1c** — Summarise key assumptions, statistical methods, results (with precision) and conclusions.

### Introduction
- **2 Background** — Scientific background and the knowledge gap.
- **3 Causal question** — Summarise the causal question: target population, treatment strategies, end of follow-up, outcomes (a PICO-style frame is fine).
- **4 Rationale** — Explain why emulating a target trial with these data suits the question. Cite any randomised trials that informed the target trial design.

### Methods
- **5 Data sources** — For each data source: original purpose, type, geography, setting and time period. Explain any linkage or pooling. Report data-quality metrics where available.

- **6 Target trial specification** — Describe the hypothetical pragmatic randomised trial, including estimands, assumptions and analysis plan:
  - **6a Eligibility** — target population and enrolment criteria.
  - **6b Treatment strategies** — strategies in enough detail to implement them: dose, timing, duration, rules for starting/stopping, grace periods, concomitant treatment, monitoring. Define "usual care" or "no initiation" if used.
  - **6c Assignment** — eligible individuals would be randomly assigned and may be aware of their allocation.
  - **6d Follow-up** — starts at assignment; specify when and why it ends (administrative end, loss to follow-up, death).
  - **6e Outcomes** — how and when outcomes would be measured; identify the primary outcome where relevant.
  - **6f Causal contrasts** — the effects of interest (e.g. intention-to-treat, per-protocol) and how competing events are handled; absolute and relative measures where applicable.
  - **6g Identifying assumptions** — assumptions needed to identify each estimand and the variables involved, including for loss to follow-up, non-adherence and competing events.
  - **6h Analysis plan** — for each estimand: procedures, models and functional forms, missing-data handling, planned subgroup and sensitivity analyses.

- **7 Target trial emulation** — How each component was mapped to the observational data, including how all variables were measured:
  - **7a Eligibility** — how eligibility was operationalised, noting any imperfect mapping.
  - **7b Treatment strategies** — how strategies were operationalised (codes, dictionaries) and what information was used to determine adherence.
  - **7c Assignment** — how people were classified to strategies at baseline. If strategies cannot be distinguished at time zero, describe the approach (e.g. cloning).
  - **7d Follow-up** — follow-up starts at classification; how end of follow-up and its causes were ascertained. For "no action" comparators, explain how start of follow-up was set for each group.
  - **7e Outcomes** — how outcomes were ascertained (codes, algorithms, validation) and differences from the target trial.
  - **7f Causal contrasts** — observational analogues of each contrast and effect measure; how competing events were ascertained and handled.
  - **7g Identifying assumptions** — (i) assumptions for each estimand, especially conditional exchangeability given baseline covariates, with justification for the chosen variables (and those for loss to follow-up, non-adherence, competing events); (ii) how those variables were defined and ascertained in the data.
  - **7h Analysis** — (i) modifications needed for observational data (confounding adjustment, sequential trials, cloning), all models, and software/packages; (ii) all sensitivity analyses with the biases they address (e.g. negative controls, quantitative bias analysis).

### Results
- **8 Participant selection** — Numbers assessed, eligible and assigned to each strategy, with reasons for exclusion. A flow diagram is strongly recommended. Distinguish unique individuals from analysed units (e.g. clones, person-trials).
- **9 Baseline data** — Baseline characteristics by strategy, ideally before and after adjustment (e.g. weighted vs unweighted, with standardised differences).
- **10 Follow-up** — Length of follow-up and reasons it ended, for each strategy and contrast, including numbers censored.
- **11 Missing data** — Extent of missing data for all variables, by strategy where applicable.
- **12 Outcomes** — Outcome frequency or distribution by strategy, including absolute risks over time for time-to-event outcomes (e.g. cumulative incidence curves).
- **13 Effect estimates** — Estimates for each contrast with precision; absolute and relative measures where applicable.
- **14 Additional analyses** — Results of all sensitivity analyses (operationalisation choices, assumptions, analysis choices).

### Discussion
- **15 Interpretation** — Interpret key findings in light of precision and identifying assumptions.
- **16 Limitations** — Discuss differences between the target trial and its emulation, problems mapping components to the data, plausibility of assumptions (especially no unmeasured baseline confounding), and what the sensitivity analyses show.

### Other information
- **17 Ethics** — Ethics committee and approval number(s), if relevant.
- **18 Registration** — Whether, when and where the protocol was registered.
- **19 Sharing** — Whether and how data, code and other materials can be accessed.
- **20 Funding** — Funding sources and funders' roles.
- **21 Conflicts of interest** — Conflicts and financial interests for all authors.

---

## Suggested protocol-vs-emulation table

| Component | Target trial (6) | Emulation (7) | Deviations / imperfect mapping |
|---|---|---|---|
| Eligibility | | | |
| Treatment strategies | | | |
| Assignment | Randomised | Classified at time zero by observed data; adjustment for confounders | |
| Start / end of follow-up | | | |
| Outcomes | | | |
| Causal contrasts | ITT / per-protocol | Observational analogue | |
| Identifying assumptions | | | |
| Analysis plan | | | |

## Common gaps to look for

- Time zero not defined, or eligibility, assignment and follow-up start at different times (immortal time bias).
- Treatment strategies described as "exposed vs unexposed" rather than as implementable strategies with timing and grace periods.
- Estimand unclear — no statement of whether the observational analogue of ITT or per-protocol is being estimated.
- Competing events (e.g. death) not addressed, or handled without stating the estimand implied.
- Adjustment set given with no justification (no DAG, no subject-matter reasoning).
- Clone/person-trial counts reported as if they were unique patients.
- Only hazard ratios reported; no absolute risks or risk differences over time.
- Abstract or title implies an actual trial.
- Limitations do not discuss unmeasured confounding or the gap between target and emulated trial.
