# Consolidated review: "Thrombolysis and thrombectomy outcomes by stroke severity and timing: a series of emulated target trials using national stroke registry data"

*Manuscript (main paper, supplement and protocol) and analysis notebook \`03_target_trials_all_patients_treatments.ipynb\`. Data: Sentinel Stroke National Audit Programme (SSNAP), England and Wales, 2020–2025. Reviewed against the TARGET reporting guideline. 9 December 2026.*

---

## Summary and overall assessment

The study addresses an important clinical and service question: how intravenous thrombolysis (IVT) and mechanical thrombectomy (MT), given alone or together, early (within 4.5 hours of onset) or late/unknown, are associated with in-hospital outcomes across the range of stroke severity in routine care. Using near-complete national registry data (343,738 patients with ischaemic stroke and an arrival NIHSS of 1–25), the authors emulate 34 target trials defined by NIHSS band, treatment type, timing and, for late/unknown treatment, perfusion imaging. Each treated patient is matched 1:1 to an untreated patient in the same band on pre-stroke mRS, age band, atrial fibrillation (AF), anticoagulation and diabetes (54,565 matched pairs). Five discharge outcomes are compared within pairs:

- good functional outcome;
- in-hospital death;
- discharge mRS;
- length of stay;
- discharge destination.

Treatment is associated with more good outcomes in 26 of 34 groups, fewer in-hospital deaths in 15, shorter stays and more discharges home. The largest associations are for early IVT plus early MT.

The manuscript is well written, transparent and self-critical. Its strengths:

- a protocol table comparing the target trial with its emulation;
- a flow diagram;
- full results for every trial group;
- 14 sensitivity analyses, including E-values, sensemakr and random-seed stability testing;
- a TARGET checklist and archived code.

These set a high standard for observational stroke research. Randomised trials are rarely designed or powered to report these discharge outcomes by severity, treatment type and timing.

The main concerns are methodological tensions between the target trial framework and its execution:

- time zero, eligibility and assignment are misaligned, and treatment groups are defined by treatment trajectories completed after arrival;
- the control pool includes patients who could not have been treated early;
- within-band severity imbalance in mild stroke;
- confounding by indication, particularly for in-hospital death;
- no allowance in the inference for clustering.

Addressing these, mainly by reframing the causal claims, refining the primary matching and adding targeted sensitivity analyses, would substantially strengthen the paper.

**Recommendation: major revision.**

---

## 1. Major methodological issues

### 1.1 Time zero, eligibility and treatment assignment are misaligned, even in the target trial

In Table 1, stroke onset is time zero, eligibility is assessed at hospital arrival, and assignment is defined by treatment received at any point during the admission. This is effectively an unlimited grace period, and the strategies ("early", "late/unknown", combined treatments) cannot be distinguished at time zero. Consequences:

1. **Survival to arrival and to treatment.** Patients must survive from onset to arrival, and treated patients must survive long enough to receive IVT (median onset-to-needle roughly 2–3 hours) or MT (median onset-to-puncture roughly 3.5 hours for early MT and up to about 11 hours for late/unknown MT). Untreated controls need not survive to any treatment time. Patients who deteriorate catastrophically soon after arrival, have haemorrhagic transformation, or have care withdrawn fall into the untreated pool. This immortal time bias favours treatment.
2. **Conditioning on events after arrival.** Defining exposure by completed treatment pathways (for example "IVT early + MT late/unknown") conditions on events hours after arrival. A patient given IVT who deteriorates, or recanalises, before MT cannot enter the combined group, whereas one who survives and stays eligible for MT can.
3. **The landmark analysis is too coarse.** Sensitivity analysis 5 (landmark at 1 day) is helpful, but deterioration and decisions to withhold treatment in hyperacute stroke mostly happen within the first 1–6 hours. Early IVT and MT also happen before the 24-hour landmark, so conditioning on 24-hour survival conditions on a variable after treatment, which may itself introduce selection bias if treatment affects early survival.

**Requests:**
- Specify the target trial with time zero at hospital arrival (when randomisation would happen), with strategies defined by when treatment starts, measured from onset. State the grace period explicitly.
- State plainly in the Methods and Discussion that grouping by treatment received, without cloning, censoring and weighting or sequential trials, estimates a contrast of realised treatment pathways among patients who survived to treatment, not an intention-to-treat or per-protocol strategy assigned at arrival.
- If SSNAP arrival and treatment timestamps allow, add a cloning, censoring and inverse-probability-weighting analysis, or landmarks at 4.5 or 6 hours after arrival for early strategies. Otherwise, explain why the SSNAP data structure prevents a time-varying emulation.

### 1.2 Untreated controls for early groups include patients who could not have been treated early

The control pool for every group is all untreated patients in the NIHSS band. For early-treatment groups, it includes patients who arrived more than 4.5 hours after onset or with an unknown onset time, who could never have received early treatment and would not be eligible for a trial of "IVT within 4.5 hours versus no IVT". This breaks the positivity assumption. Onset-to-arrival time (including wake-up stroke and delayed presentation) is also likely to be associated with outcome, so the bias could go either way.

**Request:** restrict the control pool for early-treatment groups to patients who arrived early enough to be treated early (for example, onset-to-arrival within 4 hours), at least as a sensitivity analysis, or match on onset-to-arrival band.

### 1.3 Residual confounding in mild stroke from matching on 5-point NIHSS bands

Matching on NIHSS band rather than exact score leaves a large imbalance in NIHSS 1–5: treated patients have mean NIHSS 3.7 versus 2.6 in controls (standardised mean difference 0.83). Prognosis changes steeply across each point from 1 to 5, so this biases the main analysis against treatment. Matching on exact NIHSS (sensitivity analysis 1):

- triples the association of early IVT with good outcome (from 2.9 to 9.2 percentage points);
- more than halves the excess in-hospital deaths (from 0.80 to 0.36 percentage points);
- still matches at least 90.9% of treated patients in every group.

**Requests:**
- Make exact-NIHSS matching the primary analysis, or at least report it as co-primary in the Abstract and main Results. Keeping a known imbalance (SMD 0.83) on the strongest prognostic factor, when exact matching achieves more than 90% matching, is hard to justify.
- Discuss disabling versus non-disabling deficits in minor stroke (as in PRISMS and TEMPO-2). SSNAP records total NIHSS, not whether deficits were judged disabling, which is the main clinical driver of IVT in minor stroke.

### 1.4 Confounding by indication and the mortality associations

The main analysis reports in-hospital death up to 9.6 percentage points lower with early IVT alone and 17.2 points lower with early IVT plus early MT. Pooled alteplase trials found no significant reduction in 90-day mortality, and HERMES found no clear mortality benefit for thrombectomy. The authors acknowledge this, and the E-values (about 1.6–2.2 for death with early IVT) and sensemakr robustness values (RV_q,α 1.1%–7.5%) show that modest unmeasured confounding could explain the mortality differences. Candidate confounders include:

- end-of-life or "not for active treatment" decisions;
- frailty;
- malignancy;
- a large established infarct on plain CT.

**Requests:**
- Check whether the HQIP515 SSNAP extract includes palliative care or end-of-life pathway decisions (within 72 hours of admission is a standard SSNAP item), out-of-hours arrival, level of consciousness (NIHSS item 1a) and stroke team. If palliative care status is available, exclude patients placed on a palliative pathway at arrival, or match on it, as a sensitivity analysis.
- Consider a negative control outcome or negative control comparison to calibrate residual confounding.
- Temper the abstract. It currently headlines "up to 17.2 (12.6 to 21.7) fewer deaths", with the confounding caveat in a brief clause. State plainly in the abstract results and conclusions that the mortality differences are unlikely to be fully causal.

### 1.5 Selection bias from requiring a discharge mRS, and the composite good-outcome definition

1. **Missing discharge mRS (14,274 excluded).** Missingness may relate to transfers, rapid discharge or record completion, and may differ between treated and untreated patients. No comparison of excluded and included patients is given.
2. **Composite good outcome.** Good outcome is "discharge mRS 0–2, or no worse than pre-stroke mRS". A patient with pre-stroke mRS 4 or 5 who survives at that level therefore has a good outcome simply by not dying. In severe strokes, where untreated in-hospital mortality is about 29%–42%, any selection favouring survival in the treated arm inflates good outcome among patients with pre-stroke mRS 3–5. Sensitivity analysis 10 (mRS 0–2 only) is reassuring overall, but stratification would clarify this.

**Requests:**
- In the Supplement's patient flow section, compare the patients excluded for missing discharge mRS with those included, by whether they received IVT or MT.
- Report the proportion with pre-stroke mRS 3–5, and show results stratified by pre-stroke mRS (0–2 versus 3–5), at least for the severe bands.

### 1.6 LVO and the comparator for thrombectomy groups

In MT groups, treated patients by definition had a large-vessel occlusion (LVO), but controls are not required to have one. Non-LVO strokes (lacunar, distal branch or cortical without proximal occlusion) have a different natural history from proximal LVO strokes, even at the same NIHSS. Restricting both arms to LVO recorded as present (sensitivity analysis 4) gives larger associations (median +4.7 percentage points good outcome, −8.4 points death). However, LVO is recorded as present in only about 26% of MT-treated patients, and LVO is recorded at all for only about 21% of the study population.

**Request:** explain why LVO capture is so low, for example a change in the SSNAP dataset during 2020–2025 or incomplete reporting. If LVO recording became complete from a particular year, repeat the LVO-restricted analysis within those years to reduce ascertainment bias.

### 1.7 Clustering, shared controls and calendar time are not accounted for

- **Clustering by stroke team.** Patients are clustered within stroke teams, and treated patients may be concentrated in particular teams, including thrombectomy centres, with different care and discharge practices. Controls are drawn from all teams. The paired confidence intervals assume independent pairs.
- **Shared controls.** Controls are matched without replacement within each trial group, but the same untreated patient can be a control in several groups: 47,305 distinct controls serve 54,565 pairs. Within each group the pairs are independent, but control pools overlap across groups in the same NIHSS band. This affects comparisons between groups and the Holm adjustment.
- **Calendar time.** 2020–2025 spans COVID-19 disruption and the transition from alteplase to tenecteplase, which affected care pathways, length of stay and discharge.

**Requests:**
- Match within stroke team (or within thrombectomy-capable versus other teams), or use cluster-robust standard errors by team. Add this to the Limitations.
- When describing patterns across groups (Results, "Patterns" section), note that control pools overlap across groups in the same band.
- Add admission year to the matching variables as a sensitivity analysis, or stratify by period.

### 1.8 Discharge outcomes may differ by care pathway

MT patients are often treated at a thrombectomy centre and repatriated. Discharge mRS, length of stay and discharge destination depend on which team discharges the patient and on local rehabilitation and early supported discharge services.

**Request:** state whether outcomes are taken at final discharge from the SSNAP-recorded pathway or at discharge from the first team. Explain how transfers to teams outside SSNAP (one of the destination categories) are handled for mRS and length of stay.

### 1.9 Conclusions about heterogeneity rest on informal comparisons between groups

The paper states that comparisons between trial groups are descriptive, but the Abstract, Discussion and Conclusion emphasise patterns: early versus late, combined versus single treatment, and the peak in NIHSS 11–15. Each group has its own matched population, so these differences mix treatment effects with differences in case mix.

**Request:** either give the differences between groups with confidence intervals (for example, early versus late MT within a band), or soften these statements.

### 1.10 Causal versus associational framing

The long abstract says "We estimated these effects", while the Introduction ends "we describe the results as associations". The Abstract and Implications recommend that services "provide early IVT, and early MT where indicated, to as many suitable patients as possible".

**Request:** choose one framing throughout: either causal language with the identifying assumptions named (consistent with a target trial emulation), or associational language. Make sure service recommendations rest on the randomised evidence cited, not on these estimates. The same applies to the analysis notebook, whose markdown uses "benefit", "effect of" and "earlier is better" while its final cell calls the results associations.

---

## 2. Statistical issues

### 2.1 Instability in small groups from the random choice of control

Repeating the matching with 20 random seeds (sensitivity analysis 11) shows marked instability in small groups:

- **Size of the variation:** estimates vary by up to about 18 percentage points between seeds.
- **Significant only with the main seed:** NIHSS 16–20 IVT late/unknown + MT late/unknown (perfusion), 58 pairs, is significant in the main analysis (+22.4 percentage points, Holm p = 0.023) but with none of the 20 other seeds (median +12.1). Three small groups that are significant in the main analysis are significant with only 0, 3 and 8 of the 20 seeds.
- **Significant only with other seeds:** NIHSS 16–20 IVT late/unknown, 396 pairs, is not significant in the main analysis (+7.6 percentage points) but is significant with 18 of 20 seeds (median +10.1).
- **Main seed outside the range:** for NIHSS 1–5 IVT late/unknown and NIHSS 11–15 MT early, the main-analysis estimate lies outside the range across the 20 seeds.

Relying on a single random draw (seed 42) when a whole stratum of eligible controls exists adds avoidable variance and makes p-values for small groups depend on chance. Allowing controls to be reused (sensitivity analysis 7) gives virtually identical estimates.

**Requests (one of):**
1. Use full matching or exact-stratum weighting: weight all available controls in each exact covariate cell, or average over repeated matchings with appropriate variance pooling.
2. Report the median over several matchings as the main estimate for groups with fewer than about 150 pairs.
3. At minimum, flag in Figures 1–5 and the supplementary outcome tables which small groups have unstable significance across seeds, and avoid highlighting single-seed findings in groups with fewer than 150 pairs.

### 2.2 Mean differences with parametric CIs alongside Wilcoxon tests; ordinal mRS

For discharge mRS (ordinal, with death as 6) and length of stay (heavily right-skewed), the paper reports the mean within-pair difference with a t-distribution 95% CI, but the Wilcoxon signed-rank test p-value. The Wilcoxon test concerns the pseudo-median (Hodges–Lehmann) rather than the mean, so the CI and p-value can disagree. For example, NIHSS 16–20 IVT late/unknown + MT late/unknown (perfusion) has a mean length-of-stay difference of −22.5 days (95% CI −39.2 to −5.7) with Holm-adjusted p = 0.177.

**Requests:**
- State in the Methods that the CIs refer to the mean difference, while the p-values test a shift in distribution. Consider also reporting Hodges–Lehmann median differences or bootstrap CIs, particularly for length of stay.
- Treating mRS as an interval scale with an absorbing death state is a limitation. Ordinal shift analysis (common odds ratio, or generalised odds ratio) is standard in stroke trials such as HERMES. Consider adding it, or stacked mRS distribution charts in the Supplement, and note the limitation.

### 2.3 Length of stay: report medians as well as means

Length of stay combines recovery speed, early death (which shortens stay) and the availability of rehabilitation and social care beds. Delayed transfers of care skew the distribution (SDs of 30–50 days against medians of a few weeks or less). The survivors-only analysis (sensitivity analysis 6) helpfully separates the effect of death.

**Request:** report median and IQR differences alongside the mean differences in the main text, which currently quotes only means (for example "18.2 and 18.7 days shorter"). Means are strongly influenced by the long right tail.

### 2.4 Sensemakr specification on matched pairs

Sensitivity analysis 14 fits a linear probability model to the matched pairs without pair fixed effects or pair-clustered standard errors, and includes the exactly matched covariates. These covariates are orthogonal to treatment by design, so their partial R² with treatment is zero. Ignoring within-pair correlation may make the standard errors conservative.

**Request:** state whether pair-clustered standard errors were used. Explain that, because matched covariates are orthogonal to treatment, only within-band NIHSS gives a meaningful benchmark in the sensemakr figures.

---

## 3. Clinical and epidemiological interpretation

### 3.1 The "late/unknown" category and perfusion imaging

1. **Late versus unknown onset.** Known late presentation (more than 4.5 hours) is combined with unknown onset (wake-up or unwitnessed stroke). These are clinically different populations, and many wake-up strokes occur shortly before waking (as in WAKE-UP and EXTEND). Sensitivity analysis 3 (known onset only) helps; discuss the distinction explicitly.
2. **Confounding by imaging indication.** Perfusion imaging is recorded only in the thrombectomy section of SSNAP, and in 2020–2025 it was concentrated in comprehensive stroke centres or used when tissue viability was uncertain in borderline or late cases. For late/unknown MT in NIHSS 11–15, the association with good outcome is smaller with perfusion imaging (+3.5 percentage points, not significant) than without (+10.7, significant). Patients with perfusion imaging were treated later and more often had an unknown onset time:
   - median onset-to-MT 616 vs 509 minutes in NIHSS 11–15;
   - 642 vs 489 minutes in NIHSS 16–20;
   - 620 vs 487 minutes in NIHSS 21–25;
   - onset unknown in 23%–29% vs 14%–16%.

**Request:** expand the Discussion paragraph on stroke severity and the type and timing of treatment to explain this confounding by imaging indication and the difference of more than 100 minutes in onset-to-MT time. Otherwise readers may take the figures to suggest that perfusion imaging worsens outcomes.

### 3.2 Tenecteplase and temporal trends

The study period includes the transition from alteplase to tenecteplase, and SSNAP does not record which agent was used.

**Request:** note that tenecteplase was adopted mainly towards the end of the period, so the IVT results mostly reflect alteplase. Note also that trends over 2020–2025, including COVID-19 disruption in 2020–2021, could affect length of stay and discharge pathways (see also 1.7). Mention the switch in the Introduction.

---

## 4. Reporting

### 4.1 Abstract
- Neither version states that patients were not randomly assigned (TARGET item 1b). The supplement's TARGET checklist paraphrases item 1b without this requirement.
- The causal contrast (the observational analogue of the per-protocol effect in the treated) and the end of follow-up are not named (TARGET item 1a).
- "Stays were up to 18.7 days shorter" holds for statistically significant groups only. NIHSS 16–20 IVT late/unknown + MT late/unknown (perfusion), 58 pairs, has a non-significant −22.5 days.
- "Findings were robust in sensitivity analyses" is too general. Name the analyses, and note that leaving out pre-stroke mRS lowers the good-outcome estimates by a median of 4.1 percentage points.
- See 1.3 (report exact-NIHSS results) and 1.4 (temper the mortality findings).

### 4.2 Introduction
- Give the burden of ischaemic stroke and current treatment rates in England and Wales, to frame the gap.
- Mention the switch to tenecteplase during the study period.

### 4.3 Methods
- Add a patient and public involvement statement; the acknowledgements name a PPI team, but the Methods have no PPI section.
- Justify the choice of matching variables, for example with a directed acyclic graph (the repository has a \`9_DAGs\` folder).
- State how death, as a competing event, is handled for each outcome: mRS 6, the "died" discharge destination, and length of stay counted to death (TARGET item 6f).
- State whether the unit of analysis is the admission or the patient, and whether repeat admissions of the same person are possible (TARGET item 8).
- In the Supplement's study population section and the protocol, describe:
  - the exclusion of IVT given after MT, which compares onset-to-treatment times or, when onset is unknown, arrival-to-treatment times;
  - the assumption that a missing perfusion imaging flag means no perfusion imaging.
- SAGER: report results by sex, at least for the main groups, or explain why not.

### 4.4 Results
- **Error:** "The groups without a significant difference in good outcome ... all with fewer than 450 pairs" is incorrect. NIHSS 1–5 IVT late/unknown has 1,440 pairs.
- Report baseline characteristics before matching as well as after (TARGET item 9), for example treated patients against the whole untreated pool in each band.
- Missing data are reported for outcomes and matching variables only. Add the completeness of LVO, onset time and the characteristics not used in matching (TARGET item 11).
- The Results contain some interpretation ("The main findings were robust"); move it to the Discussion.

### 4.5 Discussion
- Compare with observational and registry studies of IVT and MT in routine care, for example registry studies of IVT in minor stroke and of MT outcomes in national registries, not only randomised trials.
- In comparing with the pooled alteplase trials, note that their outcome (mRS 0–1 at 3–6 months) differs from this study's (mRS 0–2 or no worse than before the stroke, at discharge) before comparing effect sizes.
- Add the limitations in 1.2, 1.7 and 1.8, with the likely direction of each bias.

### 4.6 Protocol (Supplementary Section S7)
- The sensitivity analysis list includes only analyses 1–6 and 13, although the Methods describe 14 and the protocol says it describes the analysis as carried out.
- Confirm the protocol version date and that the protocol is clearly labelled as written after the analysis.

### 4.7 Front and back matter
- Author contributions list "YW" (Formal analysis), who is not on the title page. Check authorship and initials.
- Remove the title-page comments "% Order to be decided" and "% Check affiliations – update RDE Name".
- The Use of AI statement is clear and consistent with ICMJE and COPE guidance. State the specific model version if the journal requires it.
- Confirm access dates and version metadata for the SSNAP website and the Zenodo code archive before submission.
- Bibliography:
  - \`saver_time_2016\` uses "and others" instead of the full author list;
  - \`holm_simple_1979\` has no DOI;
  - one \`.bib\` file serves both the main paper and the supplement, so check the journal's requirements for separately numbered supplementary references.

---

## 5. Tables and figures

- **Main figure captions** should define IVT, MT, mRS and NIHSS so they can be read on their own.
- **Figures 1–4:**
  - With 34 rows, subtle shading or dividing lines between the five NIHSS bands would make the charts easier to scan.
  - The legend label "Not significant" appears clipped in some figures.
- **Supplementary sensitivity figures:** check for clipped or overlapping y-axis labels and legend items in the compiled PDF; regenerate with wider margins if needed.
- **Table 2:**
  - Percentages are given as whole numbers; consider one decimal place for consistency with the supplementary tables.
  - Check spacing in "164 [128–205]".
- **Small counts (governance):** several supplementary cells and the missing-data counts in the text (1, 2, 4 and 6 patients) are below 10. Check them against HQIP's SSNAP small-number suppression rules and suppress or band them where required. The same applies to notebook outputs for small groups and the LVO analysis (groups of 11–241 pairs).
- **Rendering in the compiled PDF:** text extracted from the PDF showed possible problems that are not present in the LaTeX source. Confirm they render correctly:
  - minus signs on upper CI bounds in several supplementary tables (the source has them);
  - the order of the T and U columns in Table 2 (the source orders every pair T, U);
  - "p" and "p (Holm)" column headers;
  - "≤" in "discharge mRS ≤ 2";
  - a stray "20" and a misplaced parenthesis near the end of Supplementary Table S2.

---

## 6. Analysis notebook and code

- **Reproducibility:**
  - Record package versions in the notebook (\`sam_3_environment.yml\` exists, but the notebook neither prints nor cites versions, and analysis 14 depends on pandas 3).
  - Name the required \`sam3\` environment in the header; the notebook does not run under the base environment's kernel.
  - Replace the deprecated \`lsuffix\`/\`rsuffix\` arguments of \`DataFrame.join\` in Section 8.6 with \`suffixes\`.
- **Colours:** the discharge destination palette places red and green next to each other, and the sensemakr contour plots use red against grey. Check them with a colour-blindness simulator.
- **Section 8.4 wording:** "patients with a recorded large-vessel occlusion" should read "LVO recorded as present". The code keeps \`lvo == 1\`, which differs from LVO recorded at all.
- **Section 8.14 results:** "in line with matching on exact NIHSS (8.1: 9.2)" is hard to read. Suggested wording: "(9.2 with exact-NIHSS matching, analysis 8.1)".
- **Header counts** are typed by hand; generate them from the flow-counts CSV, or note that they come from Section 7.
- **Already addressed in the notebook:**
  - the IVT-after-MT exclusion now uses arrival times when onset is unknown;
  - a missing perfusion flag is treated as "not used" and stated as an assumption;
  - diabetes has been added to the summary's matching variables;
  - the Section 5 arrival NIHSS is corrected to 3.7 vs 2.6;
  - the header now has aims, study type, population, inputs and outputs;
  - short and long captions sit under every figure;
  - Section 6 explains the mean difference versus the Wilcoxon test;
  - the Section 8.14 comment is corrected;
  - the landscape charts are restored.

---

## 7. TARGET checklist audit

| Item | Status | Comment |
|---|---|---|
| 1a Identify as an emulation; summarise the target trial | Partly reported | Causal contrast and end of follow-up not in the abstract |
| 1b Data source; not randomised | Partly reported | "Not randomised" missing |
| 1c Assumptions, methods, results, conclusions | Reported | |
| 2 Background | Reported | |
| 3 Causal question | Reported | |
| 4 Rationale | Reported | |
| 5 Data sources | Reported | |
| 6a/7a Eligibility | Partly reported | No requirement to arrive in time for early treatment (1.2) |
| 6b/7b Treatment strategies | Partly reported | Grace period not stated (1.1) |
| 6c/7c Assignment | Partly reported | Strategies can't be distinguished at time zero (1.1) |
| 6d/7d Follow-up | Partly reported | Target trial follow-up starts at onset, not assignment |
| 6e/7e Outcomes | Reported | Clarify discharge after transfers (1.8) |
| 6f/7f Causal contrasts | Partly reported | Competing events not stated |
| 6g/7g Identifying assumptions | Partly reported | Little justification for the matching variables |
| 6h/7h Analysis | Reported | No allowance for clustering (1.7) |
| 8 Participant flow | Reported | Admissions versus individuals unclear |
| 9 Baseline data | Partly reported | After matching only |
| 10 Follow-up | Reported | |
| 11 Missing data | Partly reported | Outcomes and matching variables only; no comparison of patients excluded for missing discharge mRS (1.5) |
| 12 Outcomes by strategy | Reported | |
| 13 Effect estimates | Reported | |
| 14 Additional analyses | Reported | |
| 15 Interpretation | Reported | |
| 16 Limitations | Partly reported | Missing 1.2, 1.7 and 1.8 |
| 17 Ethics | Reported | |
| 18 Registration | Reported | Not registered; protocol written after the analysis |
| 19 Data and code | Reported | |
| 20 Funding | Reported | |
| 21 Conflicts of interest | Reported | |

---

## 8. Numerical and figure consistency

Checked against the notebook outputs after its final run on 9 December 2026:

- **Figures:** all 14 images in the manuscript are byte-for-byte identical to the notebook's current output files.
- **Supplementary tables:** every number in every data row was checked against the output CSVs for the same trial group, at the printed precision, with no mismatches. This covered:
  - matching;
  - baseline (matched and unmatched);
  - the five outcome tables;
  - the sensitivity summary;
  - random seeds;
  - per-group sensitivity results for good outcome and death;
  - E-values;
  - sensemakr, including the 3× NIHSS bounds.
- **Main text:** the abstract estimates and CIs, flow counts, Table 2 and the figures quoted in the Results and Discussion agree with the outputs, apart from the "fewer than 450 pairs" error (4.4).

---

## 9. Summary of actions for revision

1. **Time zero and assignment:** respecify the target trial with time zero at arrival, state the grace period, and describe the estimand as a contrast of realised treatment pathways. Add finer landmarks or a cloning, censoring and weighting analysis if the data allow (1.1).
2. **Early-group controls:** restrict controls to patients who arrived in time to be treated early, or match on onset-to-arrival time (1.2).
3. **Mild stroke:** make exact-NIHSS matching primary or co-primary, and discuss disabling deficits (1.3).
4. **Mortality:** test palliative-pathway exclusion and negative controls if available, and temper the abstract (1.4).
5. **Selection and outcome definition:** compare patients excluded for missing discharge mRS, and stratify by pre-stroke mRS (1.5).
6. **LVO:** explain the low LVO capture, and repeat the LVO analysis in years with complete recording if possible (1.6).
7. **Clustering and time:** allow for clustering by stroke team and for shared controls, and add calendar time (1.7).
8. **Discharge definition:** clarify how outcomes are taken after transfers (1.8).
9. **Framing:** soften or formally test comparisons between groups, and use one causal or associational framing throughout (1.9, 1.10).
10. **Small groups:** reduce dependence on the random choice of control (full matching, weighting or median over seeds), or flag unstable groups (2.1).
11. **Statistical reporting:** clarify CIs versus Wilcoxon tests, consider ordinal mRS analysis, report median length-of-stay differences, and clarify the sensemakr standard errors (2.2–2.4).
12. **Interpretation:** explain confounding by imaging indication in the perfusion groups, and the tenecteplase and COVID-19 context (3.1, 3.2).
13. **Reporting and presentation:** fix the reporting, presentation and governance items in sections 4–6, including the "fewer than 450 pairs" error, YW in the author contributions, small-count suppression, protocol completeness and the bibliography.
