# A guide to causal discovery on the stroke audit

This guide explains what causal discovery is, how the methods work, and how to read the notebooks and their diagrams. It assumes no knowledge of the methods.

```mermaid
flowchart TD
    G1["<b>1. What is causal discovery?</b><br/>The ideas everything else depends on"] --> G2["<b>2. How the methods work</b><br/>Five families, and voting"]
    G2 --> G3["<b>3. Guide to the notebooks</b><br/>What each one does, and in what order"]
    G3 --> G4["<b>4. Reading the results</b><br/>What was found, and what it does not show"]
```

| Part | Read it if you want to |
|---|---|
| [1. What is causal discovery?](1_what_is_causal_discovery.md) | Understand the main ideas, with examples from the audit |
| [2. How the methods work](2_how_the_methods_work.md) | Know what each method name means |
| [3. Guide to the notebooks](3_guide_to_the_notebooks.md) | Find your way round, or run the analysis |
| [4. Reading the results](4_reading_the_results.md) | Interpret a diagram, or see the main findings |

**Short of time?** Read part 1, then the section "How to read a diagram" in part 4, then open [03_ensembles.ipynb](../../11_causal_discovery_16_features/03_ensembles.ipynb) in the 16-feature folder. It has the simplest diagrams.

**The one thing to remember:** these diagrams show what the methods *suggest*. They are not proof of cause and effect, and they do not measure how well a treatment works.
