# RECORD — REporting of studies Conducted using Observational Routinely-collected health Data

## When to use these guidelines

Use RECORD when writing, reviewing or auditing an **observational study that uses routinely collected health data** — data gathered for clinical, administrative or audit purposes rather than to answer a pre-specified research question. Examples:

- Electronic health records (e.g. CPRD, primary or secondary care EHR extracts)
- Administrative / hospital episode data (e.g. HES, claims data)
- Disease or clinical registries and national audits (e.g. SSNAP, cancer registries)
- Linked datasets combining any of the above

**RECORD is an extension of STROBE.** It adds 13 items to STROBE; it does not replace it. Always apply the full STROBE checklist (see `STROBE.md`) and then the RECORD items below.

**Related guidelines:**

| Situation | Also use |
|---|---|
| Pharmacoepidemiology study using routine data | **RECORD-PE** (Langan SM, et al. *BMJ* 2018;363:k3532) |
| Study explicitly emulates a target trial | **TARGET** — the primary guideline; RECORD can supplement for data-source detail |
| Prediction model developed/validated in routine data | **TRIPOD+AI** — primary; RECORD items on codes, linkage and cleaning remain useful |

RECORD is a **reporting** guideline, not a quality appraisal tool.

**Reference:** Benchimol EI, Smeeth L, Guttmann A, et al. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) Statement. *PLoS Med* 2015;12(10):e1001885. Website: https://www.record-statement.org

---

## Key concept: the three population levels

RECORD distinguishes:

1. **Source population** — everyone the database could in principle cover (e.g. all stroke admissions in England).
2. **Database population** — those actually captured in the data (e.g. patients recorded in SSNAP).
3. **Study population** — those selected for this analysis after applying codes, algorithms, data-quality filters and linkage.

Reports should make each step from 1 → 2 → 3 transparent.

---

## Key links

| Resource | Link |
|---|---|
| Official RECORD website (checklist and examples) | https://www.record-statement.org |
| EQUATOR Network — RECORD page (PDF/Word checklist) | https://www.equator-network.org/reporting-guidelines/record/ |
| RECORD statement (PLoS Med 2015, open access) | https://doi.org/10.1371/journal.pmed.1001885 |
| RECORD statement full text (PubMed Central) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4595218/ |
| RECORD consensus methods paper (PLoS One 2015) | https://pubmed.ncbi.nlm.nih.gov/25965407/ |
| RECORD-PE (pharmacoepidemiology extension, BMJ 2018) | https://doi.org/10.1136/bmj.k3532 |
| STROBE (parent guideline — apply alongside RECORD) | https://www.strobe-statement.org |
| EQUATOR STROBE checklist | https://resources.equator-network.org/reporting-guidelines/strobe/strobe-checklist.html |

---

## Instructions for the AI

1. First apply STROBE in full. Then add the RECORD items below, attached to the STROBE item they extend.
2. Expect code lists and algorithms to be long — it is acceptable for them to sit in supplementary material or a public repository, provided the main text says where.
3. Never fabricate code lists, validation statistics, linkage rates or data-access arrangements. Use `[TODO: ...]` placeholders.
4. When auditing, classify each item as **Reported / Partially reported / Not reported / Not applicable**, with location and action needed.
5. Pay particular attention to how data quality and missingness arise from the *data-generating process* (e.g. fields that are only recorded for some hospitals, mandatory vs optional fields, changes to the dataset over time).

---

## RECORD checklist (13 items, paraphrased)

### Title and abstract (extends STROBE 1)
- **1.1** — Name the type of routinely collected data used, and the specific databases where possible.
- **1.2** — If applicable, give the geographic region and time frame of the study.
- **1.3** — If databases were linked, say so.

### Methods — Participants (extends STROBE 6)
- **6.1** — Describe in detail how the study population was selected, including the codes and algorithms used to identify people. If this cannot be given, explain why.
- **6.2** — Cite any validation studies of those codes/algorithms. If validation was done for this study and is not published elsewhere, describe its methods and results.
- **6.3** — If linkage was used, consider a flow diagram or other graphic showing the linkage process and the number of individuals with linked data at each stage.

### Methods — Variables (extends STROBE 7)
- **7.1** — Give a complete list of codes and algorithms used to classify exposures, outcomes, confounders and effect modifiers. If this cannot be given, explain why.

### Methods — Statistical methods (new; no STROBE equivalent)
- **12.1** — Describe how much access the investigators had to the database population used to create the study population (e.g. full raw data vs a pre-filtered extract).
- **12.2** — Describe the data cleaning methods used.
- **12.3** — State whether linkage across two or more databases was done; if so, describe the linkage method and methods used to assess linkage quality.

### Results — Participants (extends STROBE 13)
- **13.1** — Describe in detail how people were selected into the study, including filtering based on data quality, data availability and linkage. This can be in text and/or a flow diagram.

### Discussion — Limitations (extends STROBE 19)
- **19.1** — Discuss the implications of using data not created or collected to answer this research question. Include potential misclassification, unmeasured confounding, missing data and changes in eligibility over time as they apply to the study.

### Other information (new; no STROBE equivalent)
- **22.1** — Explain how to access supplementary information such as the study protocol, raw data or programming code.

---

## Common gaps to look for

- "Patients with stroke" defined without the code list (ICD-10, SNOMED, Read) or the registry inclusion rule.
- No statement of whether code lists have been validated, or what their positive predictive value is.
- Data cleaning (outlier removal, implausible values, duplicate records) done but undocumented.
- Linkage described as "linked by NHS number" with no linkage rate or check for linkage bias.
- No explanation of who could access the raw data vs an extract, and what pre-filtering the data provider applied.
- Limitations miss data-generating issues: changes in coding practice, dataset version changes, hospital-level variation in completeness, mandatory-field defaults.
- Code not shared and no statement of where it can be found.

## Suggested audit output format

| Item | Requirement (short) | Status | Location | Action needed |
|---|---|---|---|---|
| 7.1 | Full code lists for all variables | Not reported | — | Add supplementary table of codes or repo link |
