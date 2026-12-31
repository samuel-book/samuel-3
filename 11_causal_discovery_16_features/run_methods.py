"""Run all 26 versions of the causal discovery methods and save their graphs in output/, for the notebooks to use.

Usage: python run_methods.py [--unfinished]
With --unfinished, only the runs that have no graph yet are run, and the saved graphs are kept."""
import sys

from utilities.data import OUTPUT_DIR
from utilities.methods import run_all, run_unfinished

if __name__ == '__main__':
    OUTPUT_DIR.mkdir(exist_ok=True)
    run = run_unfinished if '--unfinished' in sys.argv else run_all
    graphs, record = run('all_years', OUTPUT_DIR)
    print(len(graphs), 'graphs from', len(record), 'runs', flush=True)
