# Causal discovery on the national stroke audit

Applies the causal discovery methods developed on simulated data (`stroke_causal_exploratory`) to `data/sam3/cleaned_data.csv`. There is no known truth here, so the graphs are drawn as found.

**New here?** Start with the [guide](guide/README.md). It explains causal discovery, the methods, the notebooks and how to read the diagrams.

| File | What it does |
|---|---|
| `01_prepare_data.ipynb` | Event order, variables, populations, missing values |
| `run_methods.py` | Runs the methods and saves the graphs in `output/`. Most runs take minutes, a few take hours. `--unfinished` runs only those with no graph yet |
| `02_single_methods.ipynb` | The graph from each of 26 method versions |
| `03_ensembles.ipynb` | Graphs from voting, and the ensemble chosen in the simulation study |
| `04_other_populations.ipynb` | The ensemble for all years, ambulance arrivals, and NIHSS items |
| `utilities/` | Shared code |

Run `run_methods.py` before notebooks 02 to 04. The order of events is set in `data/sam3/event_order.csv`: a number, a range such as `11 to 13`, or `order_not_known`.

Needs Python with causal-learn, gcastle and dagma; R with bnlearn, BiDAG and pcalg; and Graphviz.
