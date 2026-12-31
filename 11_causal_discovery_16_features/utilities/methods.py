"""Causal discovery methods, with the same settings as in the simulation study (stroke_causal_exploratory, notebooks 03-15).

The changes made for 40 variables (another GES package, a cap in order MCMC) are not needed for 16 and are not used here.

Each method takes a table of values (patients in rows) and the variable names, and returns a square table in which
a 1 in row i, column j means 'i causes j'. A 1 in both [i, j] and [j, i] means 'linked, direction not determined'.
"""
import contextlib
import io
import logging
import random
import signal
import subprocess
import tempfile
import time
import warnings
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.stats import norm

from utilities.data import SEED, patient_groups, prepare, ruled_out, times

ALPHA = 0.01                    # PC, FCI and temporal PC
PENALTY, CUT_OFF = 0.02, 0.05   # NOTEARS and DAGMA (cut-off also used by DirectLiNGAM)
R_SCRIPT = Path(__file__).with_name('r_methods.R')


# ---------------------------------------------------------------- helpers
def links(graph):
    """True for every pair joined in either direction."""
    return (graph + graph.T) > 0


def standardise(x):
    return (x - x.mean(0)) / x.std(0)


def in_random_order(x, names, run):
    """Run a method with the columns shuffled, then restore the order, so that column position gives no hint."""
    k = len(names)
    order = np.random.default_rng([SEED, len(x), int(x.sum())]).permutation(k)
    found = np.zeros((k, k), int)
    found[np.ix_(order, order)] = run(x[:, order], [names[i] for i in order])
    return found


def meek_rules(graph):
    """Settle further directions in a partly directed graph, using Meek's rules 1 to 3."""
    result = np.array(graph, dtype=int)
    linked = links(result)
    one_way = lambda a, b: result[a, b] == 1 and result[b, a] == 0
    changed = True
    while changed:
        changed = False
        for i, j in zip(*np.where((result == 1) & (result.T == 1))):
            if not (result[i, j] and result[j, i]):
                continue
            others = [k for k in range(len(result)) if k not in (i, j)]
            rule1 = any(one_way(k, i) and not linked[k, j] for k in others)
            rule2 = any(one_way(i, k) and one_way(k, j) for k in others)
            middle = [k for k in others if result[i, k] and result[k, i] and one_way(k, j)]
            rule3 = any(not linked[a, b] for a in middle for b in middle if a < b)
            if rule1 or rule2 or rule3:
                result[j, i] = 0
                changed = True
    return result


# ---------------------------------------------------------------- causal-learn
def read_causal_learn(graph):
    """Convert end marks (-1 tail, 1 arrow, 2 unknown). Anything but a clear tail-to-arrow link is 'not determined'."""
    k = len(graph)
    found = np.zeros((k, k), int)
    for i, j in combinations(range(k), 2):
        end_i, end_j = graph[i, j], graph[j, i]
        if end_i == 0 and end_j == 0:
            continue
        found[i, j] = int(not (end_i == 1 and end_j == -1))
        found[j, i] = int(not (end_i == -1 and end_j == 1))
    return found


def bic_from_covariance(cov_and_n, i, parents, parameters=None):
    """BIC of a variable given its parents (higher is better). causal-learn's own version fails with numpy 2.4."""
    cov, n = cov_and_n
    weight = 0.5 if parameters is None else parameters.get('lambda_value', 0.5)
    parents = list(parents)
    variance = cov[i, i]
    if parents:
        link = cov[parents, i]
        variance = variance - link @ np.linalg.pinv(cov[np.ix_(parents, parents)]) @ link
    return -0.5 * n * (1 + np.log(max(float(variance), np.finfo(float).eps))) - weight * (len(parents) + 1) * np.log(n)


bic_from_covariance.__name__ = 'local_score_BIC_from_cov'      # causal-learn recognises the score by this name


def use_fixed_bic(module):
    assert hasattr(module, 'local_score_BIC_from_cov')
    module.local_score_BIC_from_cov = bic_from_covariance


def pc_method(x, names, test):
    from causallearn.search.ConstraintBased.PC import pc
    return in_random_order(x, names, lambda v, _: read_causal_learn(pc(v, ALPHA, test, show_progress=False).G.graph))


def fci_method(x, names, test):
    from causallearn.search.ConstraintBased.FCI import fci
    return in_random_order(x, names, lambda v, _: read_causal_learn(
        fci(v, test, ALPHA, show_progress=False, verbose=False)[0].graph))


def ges_method(x, names, weight):
    """GES with a BIC charge of weight x ln(patients) per link (0.5 is the standard BIC)."""
    import causallearn.search.ScoreBased.GES as ges_module
    use_fixed_bic(ges_module)
    return in_random_order(x, names, lambda v, _: read_causal_learn(
        ges_module.ges(v, 'local_score_BIC', parameters={'lambda_value': weight})['G'].graph))


def order_search(x, names, search):
    import causallearn.search.PermutationBased.BOSS as boss
    import causallearn.search.PermutationBased.GRaSP as grasp
    module = {'boss': boss, 'grasp': grasp}[search]
    use_fixed_bic(module)
    random.seed(SEED)
    np.random.seed(SEED)
    return in_random_order(x, names, lambda v, _: read_causal_learn(
        getattr(module, search)(v, parameters={'lambda_value': 0.5}, verbose=False).graph))


def lingam(x, names, use_time_order):
    """Prior knowledge [i, j] = 0 means 'j cannot affect i'. The result is [effect, cause], so it is turned round."""
    from causallearn.search.FCMBased.lingam import DirectLiNGAM

    def run(values, order):
        prior = np.where(ruled_out(order).T, 0, -1) if use_time_order else None
        model = DirectLiNGAM(random_state=SEED, prior_knowledge=prior)
        model.fit(standardise(values))
        return (np.abs(model.adjacency_matrix_.T) > CUT_OFF).astype(int)
    return in_random_order(x, names, run)


# ---------------------------------------------------------------- continuous optimisation
def notears(x, names, use_original_units):
    from castle.algorithms import Notears

    def run(values, _):
        model = Notears(lambda1=PENALTY, w_threshold=0.0)
        model.learn(values - values.mean(0) if use_original_units else standardise(values))
        effects = np.asarray(model.weight_causal_matrix, float)
        if use_original_units:
            effects = effects * values.std(0)[:, None] / values.std(0)[None, :]
        return (np.abs(effects) > CUT_OFF).astype(int)
    return in_random_order(x, names, run)


def dagma(x, names, use_time_order):
    from dagma.linear import DagmaLinear

    def run(values, order):
        excluded = tuple(zip(*np.where(ruled_out(order)))) if use_time_order else None
        effects = DagmaLinear(loss_type='l2').fit(standardise(values), lambda1=PENALTY, w_threshold=CUT_OFF,
                                                  exclude_edges=excluded)
        return (np.abs(effects) > 0).astype(int)
    return in_random_order(x, names, run)


# ---------------------------------------------------------------- R packages (bnlearn and BiDAG)
def run_r(x, names, method, categories):
    def run(values, order):
        with tempfile.TemporaryDirectory() as folder:       # patient values exist here only while R is running
            folder = Path(folder)
            pd.DataFrame(values, columns=order).to_csv(folder / 'data.csv', index=False)
            earliest, latest = times(order)
            pd.DataFrame({'name': order, 'earliest': earliest, 'latest': latest}).to_csv(folder / 'steps.csv', index=False)
            done = subprocess.run(['Rscript', str(R_SCRIPT), method, str(folder), str(SEED)], capture_output=True, text=True)
            if done.returncode:
                raise RuntimeError(done.stderr[-1500:])
            found = pd.read_csv(folder / 'graph.csv', index_col=0)
        assert list(found.columns) == order and list(found.index) == order
        return found.to_numpy().astype(int)
    return in_random_order(x, names, run)


# ---------------------------------------------------------------- written for the simulation study
def _independent(correlation, n, i, j, given):
    """Is the partial correlation of i and j, given other variables, compatible with zero?"""
    chosen = [i, j, *given]
    inverse = np.linalg.pinv(correlation[np.ix_(chosen, chosen)])
    r = np.clip(-inverse[0, 1] / np.sqrt(inverse[0, 0] * inverse[1, 1]), -0.999999, 0.999999)
    z = np.sqrt(n - len(given) - 3) * np.arctanh(r)
    return 2 * norm.sf(abs(z)) > ALPHA


def temporal_pc(x, names, never_adjust_for_future):
    """PC in its order-independent form. The time order directs links and, optionally, limits what is adjusted for."""
    def run(values, order):
        (earliest, latest), k = times(order), len(order)
        correlation, n = np.corrcoef(values.T), len(values)
        adjacent = ~np.eye(k, dtype=bool)
        separator, size = {}, 0
        while adjacent.sum(1).max() - 1 >= size:
            neighbours = [np.where(row)[0] for row in adjacent]          # fixed for this round
            for i, j in combinations(range(k), 2):
                if not adjacent[i, j]:
                    continue
                end = max(latest[i], latest[j])
                tried = set()
                for a, b in ((i, j), (j, i)):
                    allowed = [m for m in neighbours[a] if m != b and (not never_adjust_for_future or earliest[m] <= end)]
                    for given in combinations(allowed, size):
                        if given in tried:
                            continue
                        tried.add(given)
                        if _independent(correlation, n, i, j, given):
                            adjacent[i, j] = adjacent[j, i] = False
                            separator[i, j] = set(given)
                            break
                    if not adjacent[i, j]:
                        break
            size += 1
        found = adjacent.astype(int)
        found[ruled_out(order)] = 0                     # nothing causes an earlier variable
        for (i, j), given in separator.items():                      # i -> m <- j where m did not separate i and j
            for m in np.where(adjacent[i] & adjacent[j])[0]:
                if m not in given:
                    for cause in (i, j):
                        if found[cause, m] and found[m, cause]:
                            found[m, cause] = 0
        return meek_rules(found)
    return in_random_order(x, names, run)


def _linear_fit(design, y):
    residual = y - design @ np.linalg.lstsq(design, y, rcond=None)[0]
    return -0.5 * len(y) * (1 + np.log(residual.var()))


def _logistic_fit(design, y, ridge=1.0):
    """Log-likelihood of a logistic regression with a very small penalty, fitted by Newton's method."""
    beta = np.zeros(design.shape[1])
    for _ in range(50):
        chance = 1 / (1 + np.exp(-np.clip(design @ beta, -30, 30)))
        slope = design.T @ (y - chance) - ridge * beta
        curve = (design * (chance * (1 - chance))[:, None]).T @ design + ridge * np.eye(len(beta))
        step = np.linalg.solve(curve, slope)
        beta += step
        if np.abs(step).max() < 1e-6:
            break
    linear = np.clip(design @ beta, -30, 30)
    return float((y * linear - np.log1p(np.exp(linear))).sum())


def time_ordered_regression(x, names, flexible):
    """Link each variable to the earlier variables that improve its regression model (BIC).

    Variables whose order is not settled are also tried; links between them are left undirected."""
    n, k, z, barred = len(x), len(names), standardise(x), ruled_out(names)
    curved = [names.index(c) for c in ('age', 'prior_disability', 'stroke_severity') if c in names]
    columns = {i: [z[:, i], z[:, i] ** 2] if flexible and i in curved else [z[:, i]] for i in range(k)}
    found = np.zeros((k, k), int)
    for j in range(k):
        yes_no = flexible and len(np.unique(x[:, j])) == 2
        y = x[:, j] if yes_no else z[:, j]

        def bic(predictors):
            design = np.column_stack([np.ones(n)] + [c for i in predictors for c in columns[i]])
            return -2 * (_logistic_fit if yes_no else _linear_fit)(design, y) + design.shape[1] * np.log(n)

        kept = [i for i in range(k) if i != j and not barred[i, j]]
        best = bic(kept)
        while kept:
            trials = [bic([m for m in kept if m != dropped]) for dropped in kept]
            if min(trials) >= best:
                break
            best = min(trials)
            kept.pop(int(np.argmin(trials)))
        found[kept, j] = 1
    unsettled = ~barred & ~barred.T
    return np.where(unsettled, np.maximum(found, found.T), found)


# ---------------------------------------------------------------- the 26 versions compared in the simulation study
# label: (function, settings, told the time order?, notebook in the simulation study)
METHODS = {
    'PC, linear test': (pc_method, {'test': 'fisherz'}, False, '03'),
    'PC, categories test': (pc_method, {'test': 'gsq'}, False, '03'),
    'FCI, linear test': (fci_method, {'test': 'fisherz'}, False, '04'),
    'FCI, categories test': (fci_method, {'test': 'gsq'}, False, '04'),
    'GES, standard BIC': (ges_method, {'weight': 0.5}, False, '05'),
    'GES, stricter BIC': (ges_method, {'weight': 1.0}, False, '05'),
    'BOSS': (order_search, {'search': 'boss'}, False, '06'),
    'GRaSP': (order_search, {'search': 'grasp'}, False, '06'),
    'Tabu search, single': (run_r, {'method': 'tabu', 'categories': True}, False, '07'),
    'Tabu search, bootstrap': (run_r, {'method': 'tabu_bootstrap', 'categories': True}, False, '07'),
    'MMHC': (run_r, {'method': 'mmhc', 'categories': True}, False, '08'),
    'Order MCMC, linear': (run_r, {'method': 'order_mcmc_linear', 'categories': False}, False, '09'),
    'Order MCMC, categories': (run_r, {'method': 'order_mcmc_categories', 'categories': True}, False, '09'),
    'DirectLiNGAM, data only': (lingam, {'use_time_order': False}, False, '10'),
    'NOTEARS, standardised': (notears, {'use_original_units': False}, False, '11'),
    'NOTEARS, original units': (notears, {'use_original_units': True}, False, '11'),
    'DAGMA, data only': (dagma, {'use_time_order': False}, False, '12'),
    'DirectLiNGAM + time order': (lingam, {'use_time_order': True}, True, '10'),
    'DAGMA + time order': (dagma, {'use_time_order': True}, True, '12'),
    'PC, time order for direction only': (temporal_pc, {'never_adjust_for_future': False}, True, '13'),
    'PC, full use of time order': (temporal_pc, {'never_adjust_for_future': True}, True, '13'),
    'Search + time, linear': (run_r, {'method': 'tabu_time_linear', 'categories': False}, True, '14'),
    'Search + time, categories': (run_r, {'method': 'tabu_time', 'categories': True}, True, '14'),
    'Search + time, bootstrap': (run_r, {'method': 'tabu_time_bootstrap', 'categories': True}, True, '14'),
    'Regression, linear': (time_ordered_regression, {'flexible': False}, True, '15'),
    'Regression, flexible': (time_ordered_regression, {'flexible': True}, True, '15')}


TIME_LIMIT = 12 * 60 * 60       # seconds for one run


def uses_categories(label):
    settings = METHODS[label][1]
    return settings.get('test') == 'gsq' or settings.get('categories', False)


def _one_run(label, x, names, group, limit=TIME_LIMIT):
    """Run one method on one group. Returns None in place of the graph, with the reason, if it fails or runs out of time."""
    from threadpoolctl import threadpool_limits
    logging.disable(logging.INFO)

    def stop(*_):
        raise TimeoutError
    signal.signal(signal.SIGALRM, stop)
    signal.alarm(limit)
    x, start, found, problem = np.array(x), time.time(), None, ''
    function, settings, _, _ = METHODS[label]
    try:
        with warnings.catch_warnings(), contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()), threadpool_limits(2):
            warnings.simplefilter('ignore')
            found = np.asarray(function(x, names, **settings)).astype(int)
        assert found.shape == (len(names),) * 2 and set(np.unique(found)) <= {0, 1} and not np.diag(found).any()
    except TimeoutError:
        problem = 'out of time'
    except Exception as error:
        problem = f'{type(error).__name__}: {str(error).strip()[-200:]}'
    finally:
        signal.alarm(0)
    return label, group, time.time() - start, found, problem


def run_all(population, output_dir, labels=None, n_jobs=14, limit=TIME_LIMIT):
    """Run every method on each patient group; save and return the graphs {(method, group): graph} and a record of runs."""
    numbers, bands = prepare(population)
    names = list(numbers.columns)
    tables = {False: numbers.to_numpy(), True: bands.to_numpy()}
    jobs = [delayed(_one_run)(label, tables[uses_categories(label)][members], names, g, limit)
            for label in (labels or METHODS) for g, members in enumerate(patient_groups(len(numbers)), start=1)]
    done = Parallel(n_jobs=n_jobs)(jobs)
    graphs = {(label, g): found for label, g, _, found, _ in done if found is not None}
    record = pd.DataFrame([(m, g, s, p) for m, g, s, _, p in done], columns=['Method', 'Group', 'Seconds', 'Problem'])
    _save(population, output_dir, graphs, record)
    return graphs, record


def run_unfinished(population, output_dir, n_jobs=14, limit=TIME_LIMIT):
    """Run again only the runs with no graph, adding each to the saved results as it finishes."""
    numbers, bands = prepare(population)
    names = list(numbers.columns)
    tables = {False: numbers.to_numpy(), True: bands.to_numpy()}
    groups = dict(enumerate(patient_groups(len(numbers)), start=1))
    graphs = load_graphs(population, output_dir)
    record = pd.read_csv(output_dir / f'runs_{population}.csv', keep_default_na=False)
    todo = [(m, g) for m, g in zip(record['Method'], record['Group']) if (m, g) not in graphs]
    jobs = [delayed(_one_run)(m, tables[uses_categories(m)][groups[g]], names, g, limit) for m, g in todo]
    for m, g, seconds, found, problem in Parallel(n_jobs=n_jobs, return_as='generator_unordered')(jobs):
        if found is not None:
            graphs[m, g] = found
        record.loc[(record['Method'] == m) & (record['Group'] == g), ['Seconds', 'Problem']] = [seconds, problem]
        _save(population, output_dir, graphs, record)
        print(population, m, 'group', g, f'{seconds:.0f} s', problem or 'finished', flush=True)
    return graphs, record


def _save(population, output_dir, graphs, record):
    """Write to temporary files first, so that a notebook never reads a half-written one."""
    ordered = [(m, g) for m, g in zip(record['Method'], record['Group']) if (m, g) in graphs]
    part = output_dir / f'part_{population}.npz'
    np.savez_compressed(part, **{f'{m}|{g}': graphs[m, g] for m, g in ordered})
    part.replace(output_dir / f'graphs_{population}.npz')
    part = output_dir / f'part_{population}.csv'
    record.to_csv(part, index=False)
    part.replace(output_dir / f'runs_{population}.csv')


def load_graphs(population, output_dir):
    stored = np.load(output_dir / f'graphs_{population}.npz')
    return {(key.split('|')[0], int(key.split('|')[1])): stored[key] for key in stored.files}
