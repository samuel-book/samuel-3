# 1. What is causal discovery?

[Guide home](README.md) | Next: [2. How the methods work](2_how_the_methods_work.md)

## The problem

In the audit, patients taking an anticoagulant tend to be older. Does age lead to the prescription, or does something else explain it? A table of data shows that two things go together. It does not show why.

**Causal discovery** uses the pattern of relationships in the data to suggest the "why". Its answer is a diagram with arrows from causes to effects:

```mermaid
flowchart LR
    Age --> AF[Atrial fibrillation]
    AF --> AC[Anticoagulant]
    AF --> Sev[Stroke severity]
    Age --> Dis[Discharge disability]
    Sev --> Dis
```

This is a **DAG**, a directed acyclic graph. "Directed" means that the links are arrows. "Acyclic" means that following the arrows never leads back to where you started, because nothing can cause itself.

It is a different task from two others in this project:

| Task | Question | Where |
|---|---|---|
| Prediction | Who is likely to have a poor outcome? | `2_feature_selection`, `3_SHAP` |
| Estimating an effect | *Given* a causal diagram, how much does thrombolysis help? | `4_target_trial_emulation` to `7_comparisons` |
| **Causal discovery** | What might the diagram look like? | `10_causal_discovery`, `11_causal_discovery_16_features` |

## Four ideas behind every method

The figures below are correlations in the audit, for the 438,207 admissions used in the 16-feature analysis. A correlation of 0 means no straight-line relationship, and 1 or -1 means a perfect one.

### Idea 1: Adjusting can make a link disappear

Age and anticoagulant use are correlated (0.18). Older patients are more likely to have atrial fibrillation, and atrial fibrillation is treated with anticoagulants:

```mermaid
flowchart LR
    Age --> AF[Atrial fibrillation] --> AC[Anticoagulant]
    Age -. "0.18, falling to 0.02 after adjusting for atrial fibrillation" .- AC
```

Compare patients who are alike for atrial fibrillation, and the relationship almost vanishes (0.02). Age and anticoagulant use are *associated*, but there is little sign of a *direct* link.

Comparing like with like in this way is called **adjusting**. If two variables are unrelated after adjusting for others, a method leaves out the arrow between them. This is the main clue that causal discovery uses.

> With very large groups of patients, even 0.02 can count as a link. That is one reason why some of the diagrams have so many arrows.

### Idea 2: Adjusting can also create a link

Prior disability and having an ischaemic stroke are almost unrelated (-0.02). Both are linked to disability at discharge:

```mermaid
flowchart LR
    Prior[Prior disability] --> Dis[Discharge disability]
    Isch[Ischaemic stroke] --> Dis
    Prior -. "-0.02, changing to 0.08 after adjusting for discharge disability" .- Isch
```

Now compare only patients with the *same* disability at discharge. A relationship appears (0.08). Take two patients who both leave with severe disability. If one had no disability beforehand, something else must explain the poor outcome, and a haemorrhage is one candidate. Knowing one cause tells you something about the other.

A variable with two arrows pointing into it is called a **collider**. Two lessons follow:

1. **Do not adjust for things that happen afterwards.** It can create relationships that are not real.
2. **Colliders reveal direction.** This pattern appears only when both arrows point *in*, so it tells a method which way they go.

### Idea 3: Different diagrams can fit the data equally well

These three diagrams make the same prediction: age and severity are related, but not after adjusting for prior disability.

```mermaid
flowchart TB
    subgraph G1["Story 1"]
        direction LR
        A1[Age] --> P1[Prior disability] --> S1[Severity]
    end
    subgraph G2["Story 2"]
        direction LR
        S2[Severity] --> P2[Prior disability] --> A2[Age]
    end
    subgraph G3["Story 3"]
        direction LR
        P3[Prior disability] --> A3[Age]
        P3 --> S3[Severity]
    end
    G1 ~~~ G2
    G2 ~~~ G3
```

Story 2 says that disability causes age, which is absurd. The pattern of correlations cannot tell you so, however many patients there are. This is why an honest method sometimes reports a link *without* a direction.

### Idea 4: Knowing what came first can settle the direction

You ruled out Story 2 at once, because you know that age comes first. A method can be given the same knowledge:

```mermaid
flowchart LR
    B["Background<br/>age, sex"] --> C["Long-term<br/>conditions"] --> P["State before<br/>the stroke"] --> S["The stroke<br/>and severity"] --> A["Travel and<br/>arrival"] --> T["Scan and<br/>treatment"] --> O["Outcome"]
```

An arrow may go forwards, or between events at the same stage, but never backwards. The order is kept in `data/sam3/event_order.csv`. In the audit, every method that was *not* given it drew some arrows back in time.

## What the methods assume

| Assumption | In plain words | In the audit |
|---|---|---|
| No hidden common causes | Everything that affects two or more variables is included | **Broken.** Frailty, for example, is not fully recorded |
| Every real cause leaves a trace | No effects are hidden or cancel out | **Strained.** Some treatments are given to few patients |
| No loops | Nothing causes itself | Reasonable within one admission |
| The right kind of model | For example, straight-line effects | **Approximate.** Many variables are yes/no |

FCI is the only method here that allows for hidden common causes. Because the first assumption is broken, any arrow could be due to something that was not measured.

Next: [2. How the methods work](2_how_the_methods_work.md)
