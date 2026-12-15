"""
Summaries of pathway simulation results and parameters.

Taken from the SAMueL-3 Streamlit app's results script
(https://github.com/MichaelAllen1966/claude_samuel_streamlit_test,
data_processing/make_pathway_results.py) so that the notebook and the app
report results in the same way.

group_summary          : results for groups of teams combined (for example
                         thrombectomy centres and IVT-only units).
thrombolysis_parameter_table, mt_parameter_table
                       : each team's parameters as simulated, in readable
                         units (percentages and median minutes).
readable_adjustments   : outlier report (see outliers.py) in readable units.
"""

import numpy as np
import pandas as pd

# Readable names and units for model parameters. "median" = exp(mean of log
# minutes), the median of the fitted log-normal distribution.
PARAMETER_LABELS = {
    # Thrombolysis model
    'onset_known': ('Onset time known', '%'),
    'known_arrival_within_4hrs': ('Arrival within 4 hours (of known onset)', '%'),
    'onset_arrival_mins_mu': ('Onset-to-arrival, median', 'median'),
    'onset_arrival_mins_sigma': ('Onset-to-arrival, spread (log SD)', 'log SD'),
    'scan_within_4_hrs': ('Scanned within 4 hours of arrival', '%'),
    'arrival_scan_arrival_mins_mu': ('Arrival-to-scan, median', 'median'),
    'arrival_scan_arrival_mins_sigma': ('Arrival-to-scan, spread (log SD)', 'log SD'),
    'eligible': ('Thrombolysis if scanned within 4 hours of onset', '%'),
    'scan_needle_mins_mu': ('Scan-to-thrombolysis, median', 'median'),
    'scan_needle_mins_sigma': ('Scan-to-thrombolysis, spread (log SD)', 'log SD'),
    'benchmark_ratio': ('Benchmark / observed thrombolysis ratio', 'ratio'),
    # Thrombectomy model
    'p_known': ('Onset time known', '%'),
    'p_within_window': ('Arrival within 6 hours (of known onset)', '%'),
    'p_mt': ('Thrombectomy (arrivals within 6 hours)', '%'),
    'p_ivt_given_no_mt': ('Thrombolysis without thrombectomy (arrivals within 6 hours)', '%'),
    'ota_mu': ('Onset-to-arrival (thrombectomy patients), median', 'median'),
    'ota_sigma': ('Onset-to-arrival (thrombectomy patients), spread (log SD)', 'log SD'),
    'otn_mu': ('Onset-to-thrombolysis, median', 'median'),
    'otn_sigma': ('Onset-to-thrombolysis, spread (log SD)', 'log SD'),
    'atp_mu': ('Arrival-to-puncture, median', 'median'),
    'atp_sigma': ('Arrival-to-puncture, spread (log SD)', 'log SD'),
    'net_delay': ('Net delay to thrombectomy at IVT-only unit', 'minutes'),
}


def readable(parameter, value):
    """Convert a model parameter to readable units: log-normal means become
    median minutes, proportions become percentages."""
    unit = PARAMETER_LABELS[parameter][1]
    if unit == 'median':
        return float(np.exp(value))
    if unit == '%':
        return float(value) * 100
    return float(value)


def group_summary(trial_results, team_group, size_col, metrics, time_metric,
                  rate_metric, scenarios):
    """Mean and 95% interval across trials for groups of teams combined.

    Uses the same weighting as the models' own all-teams summary, so a group
    of one type of team is comparable with all teams: rates and outcomes are
    weighted by team size, and the mean treatment time by the number treated.
    Teams are combined within each trial before the interval is taken, so the
    interval is a measure of simulation variation for the group as a whole.

    Parameters
    ----------
    trial_results : pd.DataFrame
        A model's trial_results (one row per team, scenario and trial).
    team_group : pd.Series
        Group label for each stroke team (indexed by stroke_team).
    size_col : str
        Column of team size used for weighting ('admissions' or 'group_n').
    metrics : list of str
        Result metrics to summarise.
    time_metric : str
        Mean treatment time, weighted by the number treated.
    rate_metric : str
        Treatment rate (%) used to count the number treated.
    scenarios : list of str
        Scenario order for the output.

    Returns
    -------
    pd.DataFrame indexed by (scenario, group), with <metric>_mean,
    <metric>_low_95 and <metric>_high_95 columns.
    """
    df = trial_results.copy()
    df['group'] = df['stroke_team'].map(team_group)
    assert df['group'].notna().all(), 'Every team needs a group'
    weighted = [m for m in metrics if m != time_metric]
    for m in weighted:
        df[m] = df[m] * df[size_col]
    df['n_treated'] = trial_results[rate_metric] / 100 * df[size_col]
    df['time_x_treated'] = (trial_results[time_metric].fillna(0) *
                            df['n_treated'])
    combined = df.groupby(['group', 'scenario', 'trial']).sum(numeric_only=True)
    for m in weighted:
        combined[m] = combined[m] / combined[size_col]
    combined[time_metric] = combined['time_x_treated'] / combined['n_treated']
    grouped = combined.groupby(['scenario', 'group'])
    out = pd.concat({
        'mean': grouped[metrics].mean(),
        'low_95': grouped[metrics].quantile(0.025),
        'high_95': grouped[metrics].quantile(0.975)}, axis=1)
    out.columns = [f'{m}_{stat}' for stat, m in out.columns]
    return out.reindex(pd.MultiIndex.from_product(
        [scenarios, sorted(team_group.unique())], names=['scenario', 'group']))


def thrombolysis_parameter_table(params, mt_centre):
    """Each team's thrombolysis model parameters, as simulated, in readable
    units (percentages and median minutes)."""
    p = params
    return pd.DataFrame({
        'mt_centre': mt_centre.reindex(p.index),
        'admissions': p['admissions'].astype(int),
        'onset_known_pct': p['onset_known'] * 100,
        'arrival_within_4hrs_pct': p['known_arrival_within_4hrs'] * 100,
        'onset_to_arrival_median': np.exp(p['onset_arrival_mins_mu']),
        'scan_within_4hrs_pct': p['scan_within_4_hrs'] * 100,
        'arrival_to_scan_median': np.exp(p['arrival_scan_arrival_mins_mu']),
        'thrombolysis_if_scanned_in_time_pct': p['eligible'] * 100,
        'scan_to_thrombolysis_median': np.exp(p['scan_needle_mins_mu']),
        'benchmark_ratio': p['benchmark_ratio'],
    }, index=p.index).round(3)


def mt_parameter_table(mt_params):
    """Each team's thrombectomy model parameters, as simulated (pass
    ThrombectomyModel.params, i.e. after the net delay cap), in readable
    units. Net delay applies to IVT-only units only, so it is blank for
    thrombectomy centres."""
    m = mt_params
    return pd.DataFrame({
        'mt_centre': m['mt_centre'],
        'patients': m['group_n'].astype(int),
        'onset_known_pct': m['p_known'] * 100,
        'arrival_within_6hrs_pct': m['p_within_window'] * 100,
        'thrombectomy_pct': m['p_mt'] * 100,
        'thrombolysis_before_thrombectomy_pct': m['p_ivt_given_mt'] * 100,
        'thrombolysis_without_thrombectomy_pct': m['p_ivt_given_no_mt'] * 100,
        'arrival_to_puncture_median': np.exp(m['atp_mu']),
        'arrival_to_puncture_from_team': m['atp_from_team'],
        'net_delay': m['net_delay'].where(~m['mt_centre']),
        'net_delay_from_team': m['net_delay_from_team'].where(~m['mt_centre']),
    }, index=m.index).round(3)


def readable_adjustments(report, model_name):
    """Outlier report from pull_in_outliers in readable units."""
    cols = ['model', 'stroke_team', 'parameter', 'label', 'unit', 'original',
            'adjusted', 'low_fence', 'high_fence']
    if report.empty:
        return pd.DataFrame(columns=cols)
    out = report.copy()
    out['model'] = model_name
    out['label'] = out['parameter'].map(lambda p: PARAMETER_LABELS[p][0])
    out['unit'] = out['parameter'].map(lambda p: PARAMETER_LABELS[p][1])
    # Fences are on the model's scale; exp() is monotonic, so a fence on log
    # minutes converts to a fence on minutes in the same way as the values
    for col in ['original', 'adjusted', 'low_fence', 'high_fence']:
        out[col] = [readable(p, v) for p, v in zip(out['parameter'], out[col])]
    out['unit'] = out['unit'].replace({'median': 'minutes'})
    return out[cols].round(3)
