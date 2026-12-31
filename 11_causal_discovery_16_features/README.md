# Causal discovery on 16 features of the national stroke audit

The analysis in `10_causal_discovery`, repeated on the features of the simulation study (`stroke_causal_exploratory`) without large vessel occlusion (LVO), for all years from 2020 to 2025. LVO is left out because it was not recorded before October 2024.

**New here?** Start with the [guide](../10_causal_discovery/guide/README.md). It covers both folders.

| File | What it does |
|---|---|
| `01_prepare_data.ipynb` | Features, event order, missing values |
| `run_methods.py` | Runs all 26 method versions and saves the graphs in `output/`. `--unfinished` runs only those with no graph yet |
| `02_single_methods.ipynb` | The graph from each method |
| `03_ensembles.ipynb` | Graphs from voting, and the ensemble chosen in the simulation study |
| `04_compare_with_39_variables.ipynb` | Comparison with the all-years graph in `10_causal_discovery` (needs its saved graphs) |
| `utilities/` | Shared code |

Run `run_methods.py` before notebooks 02 to 04. The order of events is set in `data/sam3/event_order.csv`.
