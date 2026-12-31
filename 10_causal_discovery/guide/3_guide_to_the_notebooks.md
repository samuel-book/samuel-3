# 3. Guide to the notebooks

Previous: [2. How the methods work](2_how_the_methods_work.md) | [Guide home](README.md) | Next: [4. Reading the results](4_reading_the_results.md)

## Two analyses

| | All variables | 16 features |
|---|---|---|
| Folder | [10_causal_discovery](../) | [11_causal_discovery_16_features](../../11_causal_discovery_16_features/) |
| Purpose | Use everything the audit records | A simpler diagram, on the features of the simulation study |
| Main population | October 2024 to December 2025 | All years, 2020 to 2025 |
| Admissions analysed | 93,299 | 438,207 |
| Variables | 40 | 16 |
| Large vessel occlusion (LVO) | Included | Left out |

**Why the dates differ:** LVO was not recorded before October 2024. The main analysis needs LVO, so it starts then. The 16-feature analysis leaves LVO out so that it can use every year.

**New to this? Start with the 16-feature folder.** Its diagrams are much easier to follow.

## How the pieces fit together

```mermaid
flowchart TD
    D[("cleaned_data.csv")] --> U["utilities/data.py<br/>prepares the patients"]
    E[("event_order.csv<br/>what happens when")] --> U
    U --> N1["<b>01</b> Prepare data<br/>describes the patients"]
    U --> R["<b>run_methods.py</b><br/>26 versions x 5 patient groups"]
    R --> G[("output/<br/>saved graphs")]
    G --> N2["<b>02</b> Single methods"]
    G --> N3["<b>03</b> Ensembles"]
    G --> N4["<b>04</b> Comparisons"]
```

The slow work is done once by `run_methods.py`. The notebooks then load the saved graphs, so they run quickly.

## What each notebook answers

| Notebook | Question | Look for |
|---|---|---|
| **01** Prepare data ([all](../01_prepare_data.ipynb), [16](../../11_causal_discovery_16_features/01_prepare_data.ipynb)) | Which patients and variables are used? | How patients who were removed differ from those kept |
| **02** Single methods ([all](../02_single_methods.ipynb), [16](../../11_causal_discovery_16_features/02_single_methods.ipynb)) | What does each method find by itself? | The summary table, and the chart of links to disability |
| **03** Ensembles ([all](../03_ensembles.ipynb), [16](../../11_causal_discovery_16_features/03_ensembles.ipynb)) | What do the methods agree on? | **The main diagrams**, in section 4 |
| **04** Other populations ([all](../04_other_populations.ipynb)) | Do the links hold in other settings? | The final table |
| **04** Comparison ([16](../../11_causal_discovery_16_features/04_compare_with_39_variables.ipynb)) | Does using fewer features change the diagram? | The table of links that differ |

## The four populations

Notebook 04 in the all-variables folder repeats the ensemble in three other settings. These used only the 10 method versions that the ensembles need, not all 26.

```mermaid
flowchart TD
    A["National audit<br/>2020 to 2025"] ---> Y["<b>All years</b>, without LVO<br/>437,807 admissions, 39 variables"]
    A --> L["From October 2024,<br/>when LVO is recorded"]
    L --> M["<b>Main</b><br/>93,299 admissions, 40 variables"]
    L --> I["<b>NIHSS items</b><br/>the same admissions, with 15 parts<br/>in place of the total score, 54 variables"]
    L --> B["<b>Ambulance</b> arrivals with<br/>recorded ambulance times<br/>38,108 admissions, 43 variables"]
```

## Changing the order of events

The order is set in `data/sam3/event_order.csv`. Each field's `order` can be:

| Entry | Meaning |
|---|---|
| `5` | A single place. Fields with the same number have no known order between them |
| `11 to 13` | Somewhere in this range |
| `order_not_known` | No known place, so it could be a cause or an effect of anything |

```mermaid
flowchart TD
    Q{"Does field A always<br/>come after field B?"}
    Q -- "Yes" --> N["A cannot cause B:<br/>the arrow is ruled out"]
    Q -- "No, or not known" --> Y["The arrow is allowed,<br/>and the data decide"]
```

After a change, run the methods again and then the notebooks.

## Running it

From inside either folder:

```bash
python run_methods.py
```

If some runs did not finish, this runs only the missing ones:

```bash
python run_methods.py --unfinished
```

- **Time:** most runs take minutes, but in the all-variables analysis a few took over an hour, and one over two hours. A run is stopped after 12 hours.
- **Then** run the notebooks in order. Notebook 04 in the 16-feature folder also needs the saved graphs from the all-variables folder.
- **Software:** Python with causal-learn, gcastle and dagma; R with bnlearn, BiDAG and pcalg; and Graphviz.
- **Saved files:** `output/` is not kept in git, so a fresh copy of the project needs the methods to be run first. The diagrams can still be seen in the notebooks.

Next: [4. Reading the results](4_reading_the_results.md)
