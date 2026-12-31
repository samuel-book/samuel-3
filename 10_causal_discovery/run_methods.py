"""Run the causal discovery methods and save their graphs in output/, for the notebooks to use. Most runs take minutes; a few take hours.

The main population is given all 26 versions of the methods. The others are given the versions used in the ensembles.
Usage: python run_methods.py [--unfinished] [population ...]
With --unfinished, only the runs that have no graph yet are run, and the saved graphs are kept."""
import sys

from utilities.data import OUTPUT_DIR, POPULATIONS
from utilities.ensemble import PANEL, TEAMS
from utilities.methods import run_all, run_unfinished

if __name__ == '__main__':
    OUTPUT_DIR.mkdir(exist_ok=True)
    in_ensembles = list(dict.fromkeys([m for team in TEAMS.values() for m in team] + PANEL))
    chosen = [a for a in sys.argv[1:] if a != '--unfinished']
    for population in chosen or POPULATIONS:
        if '--unfinished' in sys.argv:
            run_unfinished(population, OUTPUT_DIR)
            continue
        graphs, record = run_all(population, OUTPUT_DIR, None if population == 'main' else in_ensembles)
        print(population, len(graphs), 'graphs from', len(record), 'runs', flush=True)
