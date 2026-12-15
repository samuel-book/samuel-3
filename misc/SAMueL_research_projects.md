# SAMueL research projects

Novelty and importance are each scored out of 5; the overall rank weights importance slightly above novelty. Every project uses only fields in the SAMueL data dictionary.

| Rank | Project | Novelty | Importance |
|---|---|---|---|
| 1 | Pre-hospital segments and ambulance handover delay | 5 | 5 |
| 2 | Thrombolysis after pre-stroke DOAC exposure | 4 | 5 |
| 3 | Minor stroke (NIHSS 0–5): disabling-deficit phenotypes and thrombolysis | 4 | 5 |
| 4 | Calibrating pre-hospital LVO scales from item-level NIHSS | 5 | 4 |
| 5 | Where inequalities in reperfusion arise along the pathway | 4 | 5 |
| 6 | Thrombectomy (and bridging) in large core × pre-stroke disability/dementia | 4 | 4 |
| 7 | Door-in-door-out decomposition and thrombolysis before transfer | 3 | 4 |
| 8 | Door-to-imaging and early death in anticoagulant-associated ICH | 3 | 4 |
| 9 | Thrombectomy for mild stroke with LVO | 3 | 4 |
| 10 | Who gets ESD, CRT or combined community stroke teams | 3 | 3 |

## Projects 1–5

### 1. Pre-hospital segments and ambulance handover delay
**Uncertainty:** In England, handover delays are a recognised system problem, but door-to-needle and door-to-puncture audits start the clock at hospital arrival. Time spent queuing outside is therefore invisible in standard stroke metrics.

**Fields:** Split the pathway into four parts by subtracting the four ambulance intervals:
- Call to ambulance at patient
- On scene
- Travel to hospital
- Handover (`WheelsStoptoArrivalMinutes`)

Outcomes: `S02Thrombolysis`, `S02IAI`, door-to-treatment times, `S07RankinDischarge`, death. Use `SiteName` × year fixed effects; the 4-hour block and weekday can serve as pressure proxies.

**Limits:** The coverage of the ambulance linkage is unknown. Arrival time is only resolved to a 4-hour block, day of week and year. There are no direct measures of hospital crowding.

### 2. Thrombolysis after pre-stroke DOAC exposure
**Uncertainty:** In the largest cohort, sICH after thrombolysis was not higher in DOAC users, but only about 19% of eligible DOAC patients were treated ([Meinel 2023](https://doi.org/10.1001/jamaneurol.2022.4782)). The randomised DO-IT trial (NCT06571149) is recruiting, with primary completion expected in January 2029. A national registry answer would come years before that.

**Fields:** `S02CoMAFAnticoagulentDOACtVitK`, `S02CoMAFAnticoagulentVitK` + `S02INR`, `S02Thrombolysis`, `S02ThrombolysisCerebralHaemorrhage`, `S02Nihss24Hrs`, `S07RankinDischarge`, death.

**Limits:** Haemorrhage and 24-hour NIHSS exist only for treated patients. They can only compare DOAC users with patients on no anticoagulant among those thrombolysed. The thrombolysis vs no-thrombolysis comparison within DOAC users must rely on discharge mRS and death. There is no record of last-dose timing, drug levels or reversal.

### 3. Minor stroke: disabling-deficit phenotypes and thrombolysis
**Uncertainty:** PRISMS and ARAMIS found no benefit of thrombolysis for non-disabling deficits. TEMPO-2 found no benefit even with a proven occlusion: return to baseline was 72% with tenecteplase vs 75% with standard care ([Coutts 2024](https://doi.org/10.1016/S0140-6736(24)00921-8)). Benefit for minor *disabling* deficits rests on subgroup analyses.

**Fields:**
- All 15 NIHSS items, to define disabling phenotypes (aphasia, hemianopia, neglect, limb drift).
- `S02LVOInfarction` and age band as effect modifiers.
- Outcomes: `S07RankinDischarge` relative to `S02RankinBeforeStroke`, `S07AdlHelp`, care home, death.
- SAMueL's hospital thrombolysis-preference models as an instrument.

**Limits:** As in project 2, 24-hour NIHSS and haemorrhage cannot be compared with untreated patients. Blood pressure and glucose aren't in the extract, so some contraindications are unobserved.

### 4. Calibrating pre-hospital LVO scales from item-level NIHSS
**Uncertainty:** Field LVO scales are only moderately accurate. Wrongly bypassing the local hospital harms non-candidates, especially people with ICH, as a RACECAT secondary analysis suggested.

**Fields:** Approximate RACE, FAST-ED, G-FAST, LAMS and VAN from the arrival NIHSS items. Use `S02LVOInfarction` as the reference standard, and keep ICH patients (`S02StrokeType`) in the denominator. Use the observed travel interval plus postcode-district geography to model the trade-off from bypassing.

**Limits:**
- NIHSS scored by the stroke team overstates how well paramedic-scored scales discriminate in the field.
- LVO is recorded only for infarcts.
- Travel time to the *alternative* hospital needs outside routing data.

### 5. Where inequalities in reperfusion arise along the pathway
**Fields:** `S01Ethnicity`, deprivation from `S01PostcodeOut`, `S01Gender`, age band, `S01ArriveByAmbulance`, onset-to-arrival time, the ambulance intervals and treatment fields. Break disparities down into stages: pre-hospital, eligibility, and hospital decision. SAMueL's benchmark-hospital counterfactuals separate case mix from clinical decisions.

**Limits:** Deprivation needs an outside lookup, and an outward postcode only gives district-level deprivation. Ethnicity is coarsened.

## Projects 6–10

### 6. Thrombectomy and bridging in large core × pre-stroke disability/dementia
**Uncertainty:** Large-core trials included almost no ASPECTS 0–2 patients and no pre-stroke dependent patients. An SSNAP study of thrombectomy in pre-stroke mRS 3–5 had no untreated comparator ([Salam 2026](https://doi.org/10.1136/jnis-2026-025017)).

**Fields:**
- LVO infarcts with `S02AspectsScore` ≤5.
- Comparison (a): thrombectomy vs medical management, by `S02RankinBeforeStroke` and `S02CoMDementia`.
- Comparison (b): bridging vs direct thrombectomy.
- Outcomes: change in mRS from pre-stroke, new care-home placement, death.

**Limits:**
- `S02IAIAspects` (varchar) records whether ASPECTS was *measured*; it is not a score. Use `S02AspectsScore`, and check it is filled in for untreated patients.
- The subgroups will be small, so shrinkage methods will be needed.

### 7. Door-in-door-out decomposition and thrombolysis before transfer
**Fields:**
- Because times are minutes after first arrival, `S02IAIReferralAmbulanceDepartDateTime` *is* the door-in-door-out (DIDO) time.
- It splits into arrival→referral (`S02IAIReferralDateTime`) and referral→departure.
- Departure→puncture combines travel and door-to-puncture time.
- Effect modifiers: 4-hour block and weekday.
- Keep referred patients who never reached puncture in an intention-to-transfer cohort.

**Note:** Thrombolysis before transfer in the >4.5 h window will involve very few patients.

**Limits:** There is no arrival time at the receiving centre, no acceptance time and no record of which centre received the patient.

### 8. Door-to-imaging and early death in anticoagulant-associated ICH
**Fields:**
- Patients with ICH (`S02StrokeType`), grouped as on a vitamin K antagonist, on a DOAC, or on no anticoagulant.
- Door-to-imaging time (`S02BrainImagingDateTime`).
- INR checking (`S02INR`, `S02INRNK`, `S02INRHigh`).
- `S01OnsetInHospital`, early death, `S07StrokeUnitDeath`.

**Limits:** The extract has no haematoma volume, blood-pressure lowering, reversal agent or surgery. Early death also reflects decisions to limit treatment, which aren't recorded.

### 9. Thrombectomy for mild stroke with LVO
**Fields:** `S02NihssArrival` ≤5, `S02LVOInfarction`, `S02IAI`. Outcomes are discharge mRS and death.

**Limits:** 24-hour NIHSS exists only for treated patients, so deterioration can't be compared. Immediate thrombectomy can't be separated from rescue thrombectomy (MOSTE's comparison). If trial results appear first, this becomes an implementation study.

### 10. Who gets ESD, CRT or combined community stroke teams
**Fields:**
- Home discharges (`S07DischargeType`), grouped as combined ESD–CRT (`S07DischargedESD`), ESD alone (`S07DischargedEsdmt`), CRT alone (`S07DischargedMcrt`) or none.
- Access by ethnicity, sex, age, deprivation and site.
- Length of stay.

**Limits:** These services start *after* discharge, so discharge mRS and ADL help are case-mix variables, not outcomes of the service. The extract can only answer who gets which service and how long they stayed beforehand. It cannot show whether the services work.
