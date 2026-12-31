# 2. How the methods work

Previous: [1. What is causal discovery?](1_what_is_causal_discovery.md) | [Guide home](README.md) | Next: [3. Guide to the notebooks](3_guide_to_the_notebooks.md)

There are 26 versions of the methods. They fall into five families, and each looks for the diagram in a different way.

```mermaid
flowchart TD
    CD["Causal discovery"] --> T["<b>1. Tests</b><br/>Which links can be removed?"]
    CD --> S["<b>2. Scores</b><br/>Which graph fits best?"]
    CD --> N["<b>3. Shape of the noise</b><br/>Which direction looks natural?"]
    CD --> O["<b>4. Optimisation</b><br/>Solve for all links at once"]
    CD --> K["<b>5. Time order</b><br/>What do we already know?"]
    T --> T1["PC<br/>FCI"]
    S --> S1["GES<br/>BOSS, GRaSP<br/>Tabu search<br/>Order MCMC"]
    T --> H["MMHC<br/>uses both"]
    S --> H
    N --> N1["DirectLiNGAM"]
    O --> O1["NOTEARS<br/>DAGMA"]
    K --> K1["Temporal PC<br/>Search + time<br/>Time-ordered regression<br/>DirectLiNGAM + time<br/>DAGMA + time"]
```

## Family 1: Tests

**The thinking:** suspect every link, then rule links out. This is Idea 1 turned into a procedure.

```mermaid
flowchart TD
    A["Link every variable to every other"] --> B{"For each pair: unrelated after<br/>adjusting for some of the others?"}
    B -- "Yes" --> C["Remove the link"]
    B -- "No" --> D["Keep the link"]
    C --> E["Find colliders and<br/>draw the arrows they imply"]
    D --> E
    E --> F["Add any arrows that<br/>are then forced"]
```

- **PC** follows these steps.
- **FCI** does the same but allows for causes that were not measured. It is more cautious, so it leaves many links without a direction.

## Family 2: Scores

**The thinking:** give every possible diagram a score, then look for the best. The score rewards a good fit and charges for each link, so a link must earn its place. There are far too many diagrams to try them all, so the methods differ in how they search.

```mermaid
flowchart LR
    A["Start with<br/>a graph"] --> B["Try small changes:<br/>add, remove or<br/>turn a link"]
    B --> C{"Does the<br/>score improve?"}
    C -- "Yes" --> D["Keep the change"]
    D --> B
    C -- "No change helps" --> E["Stop"]
```

- **GES** adds links while they help, then removes any that no longer do.
- **Tabu search** avoids undoing recent changes, so that it does not get stuck. The bootstrap version repeats the search on 100 resamples of the patients and keeps links found in at least 85%.
- **BOSS** and **GRaSP** search for the best *order* of the variables, then build the graph from it.
- **Order MCMC** samples many plausible orders, and keeps links with a probability above 50%.
- **MMHC** uses tests to make a shortlist of links, then scores to choose among them.

## Family 3: Shape of the noise

**The thinking:** if A causes B, the part of B that A does not explain should be unrelated to A. In the reverse direction this often fails, provided that the variation is not bell-shaped. **DirectLiNGAM** uses this to find a direction for every link, even where the evidence is weak.

## Family 4: Optimisation

**The thinking:** treat the strength of every link as a number, and solve for all of them at once. A penalty shrinks small effects to nothing, and a rule prevents loops. **NOTEARS** and **DAGMA** both work this way. They usually give simpler diagrams.

## Family 5: Time order

**The thinking:** give the method the order of events, so that it cannot draw an arrow back in time (Idea 4).

- **Temporal PC** uses the order to set directions. The fuller version also never adjusts for later events, which avoids the problem in Idea 2.
- **Search + time** is tabu search with backward arrows forbidden.
- **Time-ordered regression** predicts each variable from those that do not come after it. The predictors that remain are drawn as its causes.
- **DirectLiNGAM** and **DAGMA** are also run with the order.

## Combining methods by voting

Different methods make different mistakes. An **ensemble** counts how many find each link.

```mermaid
flowchart TD
    D["The same patients and<br/>the same time order"] --> M1["Tests<br/>Temporal PC"]
    D --> M2["Scores<br/>Time-ordered regression"]
    D --> M3["Shape of the noise<br/>DirectLiNGAM"]
    D --> M4["Optimisation<br/>DAGMA"]
    M1 --> V["Count how many graphs<br/>found each link"]
    M2 --> V
    M3 --> V
    M4 --> V
    V --> B["Many: bold arrow"]
    V --> P["Few: faint arrow"]
```

This is the main ensemble in the notebooks. It uses one method of each type, because two versions of the same idea tend to be wrong together. Each method is run on five separate groups of patients, giving **20 graphs**, so "75% agree" means that 15 of the 20 found the link.

The notebooks also show two teams of five methods, one given the time order and one not, with three voting rules: any one method, at least three, or all five.

**Why this ensemble?** It was chosen in an earlier study on *simulated* patients, where the true diagram was known and the methods could be marked. That cannot be done with real patients, so the choice was carried over unchanged.

## Reading more

- **An overview:** Glymour C, Zhang K, Spirtes P. Review of causal discovery methods based on graphical models. *Front Genet* 2019;10:524. [Link](https://doi.org/10.3389/fgene.2019.00524)
- **PC:** Spirtes P, Glymour C, Scheines R. *Causation, Prediction, and Search*. MIT Press; 2001. [Link](https://doi.org/10.7551/mitpress/1754.001.0001)
- **GES:** Chickering DM. Optimal structure identification with greedy search. *J Mach Learn Res* 2002;3:507-554. [Link](https://www.jmlr.org/papers/v3/chickering02b.html)
- **DirectLiNGAM:** Shimizu S and others. *J Mach Learn Res* 2011;12:1225-1248. [Link](https://jmlr.org/papers/v12/shimizu11a.html)
- **NOTEARS:** Zheng X and others. DAGs with NO TEARS. *NeurIPS* 2018. [Link](https://arxiv.org/abs/1803.01422)
- **DAGMA:** Bello K, Aragam B, Ravikumar P. *NeurIPS* 2022. [Link](https://arxiv.org/abs/2209.08037)
- **Using time order:** Petersen AH, Osler M, Ekstrøm CT. Data-driven model building for life-course epidemiology. *Am J Epidemiol* 2021;190:1898-1907. [Link](https://doi.org/10.1093/aje/kwab087)

The project's [glossary](../../methods/causal_methods_glossary.md) covers wider causal terms.

Next: [3. Guide to the notebooks](3_guide_to_the_notebooks.md)
