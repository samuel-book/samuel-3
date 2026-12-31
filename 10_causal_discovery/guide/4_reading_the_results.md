# 4. Reading the results

Previous: [3. Guide to the notebooks](3_guide_to_the_notebooks.md) | [Guide home](README.md)

## How to read a diagram

Variables run from the earliest at the top to the latest at the bottom.

| What you see | What it means |
|---|---|
| Arrow from A to B | The methods suggest that A influences B **directly**, after allowing for the other variables |
| Bold, dark line | Found in most of the graphs |
| Thin, faint line | Found in few of the graphs |
| Line with no arrowhead | Linked, but fewer than half agreed on the direction |
| Orange dashed arrow | Points back in time, so it cannot be right |
| Box with a dashed edge | Its place in the order is a range, or is not known |
| No line | No direct link was found. **This does not prove that there is none** |

**Bold means consistent, not strong.** The thickness shows how often a link was found. It does not show how large the effect is, or whether it helps or harms.

## What was found

This simplified diagram shows links that were found in **all 20 graphs** of the 16-feature ensemble. To keep it readable, it includes only the stroke, treatment and outcome, with age and prior disability.

```mermaid
flowchart TD
    Age --> Prior[Prior disability]
    Age --> Amb[Ambulance]
    Age --> Dis[Discharge disability]
    Prior --> Sev[Stroke severity]
    Prior --> Amb
    Prior --> IVT[Thrombolysis]
    Prior --> MT[Thrombectomy]
    Prior --> Dis
    Isch[Ischaemic stroke] --> Sev
    Isch --> IVT
    Isch --> MT
    Isch --> Dis
    Sev --> Amb
    Sev --> IVT
    Sev --> MT
    Sev --> Dis
    Amb --> Dis
    IVT --> MT
```

**The main findings**

1. **Five features were linked to discharge disability in every ensemble graph, in both analyses:** age, prior disability, ischaemic stroke, stroke severity and ambulance arrival. In the all-variables analysis, severity at 24 hours was too.
2. **The time order matters.** Without it, between a quarter and just over a third of the links kept by voting pointed back in time, even when all five methods agreed.
3. **The choice of method matters.** With 40 variables, the average number of links ranged from 41 to 239.
4. **Fewer features gave a similar diagram.** With 16 features instead of 39 variables, 114 of 120 pairs gave the same answer.

## Why treatment has a faint arrow to disability

This is easy to misread. With 16 features, thrombolysis was linked directly to discharge disability in 55% of graphs. With 39 variables, this fell to 25%. The larger set includes severity at 24 hours, which lies between them:

```mermaid
flowchart LR
    subgraph F["16 features"]
        direction LR
        A1[Thrombolysis] -- "55%" --> D1[Discharge disability]
    end
    subgraph M["39 variables"]
        direction LR
        A2[Thrombolysis] --> S2[Severity at 24 hours] --> D2[Discharge disability]
        A2 -. "25%" .-> D2
    end
    F ~~~ M
```

An arrow means a *direct* link. If treatment works by reducing severity in the first day, the arrow goes through severity at 24 hours, and little is left to draw directly. **A faint direct arrow is not evidence that treatment does not work.** Severity at 24 hours is recorded only for treated patients, so even this explanation is tentative.

## Links to treat with care

| Link | Why |
|---|---|
| Ambulance to disability | Arriving by ambulance is unlikely to cause disability. It may stand in for frailty or severity that is not fully recorded |
| Male to age | They share a place in the order, so the direction has no meaning. Men and women in the audit differ in age |
| Year to winter | In the main population, 2024 covers only October to December, so this reflects the calendar |
| Severity to thrombectomy, without LVO | LVO affects both, so part of this link may be due to it |
| Time on scene to disability | Frailer patients may take longer to move, and also have worse outcomes |

A hidden cause can produce a convincing arrow:

```mermaid
flowchart TD
    H(["Frailty<br/>not fully recorded"]) -.-> A[Ambulance]
    H -.-> D[Discharge disability]
    A -- "arrow that the methods draw" --> D
```

## What these diagrams can and cannot do

```mermaid
flowchart LR
    subgraph Yes["Good uses"]
        direction TB
        Y1["Suggest questions to study"] ~~~ Y2["Check an expert's diagram<br/>for missing links"] ~~~ Y3["Show which links depend<br/>on the choice of method"]
    end
    subgraph No["Not suitable for"]
        direction TB
        N1["Proving a cause"] ~~~ N2["Measuring how well<br/>a treatment works"] ~~~ N3["Deciding a patient's care"]
    end
    Yes ~~~ No
```

To estimate the effect of treatment, see `4_target_trial_emulation` to `7_comparisons`.

**Limitations**

- **There is no answer to check against.** Agreement between methods is not proof. They can share the same mistake, because they use the same patients and make similar assumptions.
- **Important causes are missing,** frailty among them.
- **Large groups pick up weak associations.** The 16-feature analysis has about 87,600 patients in each group.
- **Rare events are hard to detect.** A missing link with an uncommon treatment may only mean that there were too few patients.
- **The time order was set by judgement.** An error in it affects every method that uses it.

[Guide home](README.md)
