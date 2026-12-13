"""
Figures for pathway scenario results.

No figure titles (captions are written in the notebook). Bars show means
across trials; error bars show the 95% interval across trials.
"""

import matplotlib.pyplot as plt
import numpy as np

# Okabe-Ito colour-blind-safe palette
COLOURS = {'thrombolysis': '#0072B2', 'outcome': '#D55E00'}

PANELS = [
    ('thrombolysis_pct', 'Thrombolysis use\n(% of admissions)',
     COLOURS['thrombolysis']),
    ('additional_mrs_0_1_per_1000',
     'Additional patients with mRS 0-1\n(per 1,000 admissions)',
     COLOURS['outcome']),
]

MT_PANELS = [
    ('thrombectomy_pct',
     'Thrombectomy use\n(% of ischaemic stroke, NIHSS > 5)',
     COLOURS['thrombolysis']),
    ('additional_mrs_0_2_per_1000',
     'Additional patients with mRS 0-2\n(per 1,000 ischaemic stroke, NIHSS > 5)',
     COLOURS['outcome']),
]


def _plot_bars(results, scenarios, save_path=None, show=True,
               panels=PANELS):
    """Two-panel bar chart: treatment use and additional mRS 0-1."""
    results = results.reindex(scenarios)
    x = np.arange(len(scenarios))
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    for ax, (metric, label, colour) in zip(axes, panels):
        mean = results[f'{metric}_mean']
        err = np.vstack([mean - results[f'{metric}_low_95'],
                         results[f'{metric}_high_95'] - mean])
        ax.bar(x, mean, color=colour, yerr=err, capsize=3,
               error_kw={'elinewidth': 1})
        ax.set_xticks(x)
        ax.set_xticklabels(scenarios, rotation=90)
        ax.set_xlabel('Scenario')
        ax.set_ylabel(label)
        ax.set_ylim(bottom=0)
        ax.grid(axis='y', alpha=0.4)
        ax.set_axisbelow(True)
    fig.tight_layout()
    if save_path is not None:
        fig.savefig(save_path, dpi=300, bbox_inches='tight')
    if show:
        # Shown here; return nothing so Jupyter does not display it twice
        plt.show()
        return None
    plt.close(fig)
    return fig


def plot_summary_results(model, save_path=None, show=True):
    """Plot results for all stroke teams combined."""
    return _plot_bars(model.summary, model.scenarios, save_path, show)


def plot_team_results(model, team, save_path=None, show=True):
    """Plot results for a single stroke team."""
    results = model.team_results.xs(team, level='stroke_team')
    return _plot_bars(results, model.scenarios, save_path, show)


def plot_mt_summary_results(model, save_path=None, show=True):
    """Plot thrombectomy model results for all stroke teams combined."""
    return _plot_bars(model.summary, model.scenarios, save_path, show,
                      panels=MT_PANELS)


def plot_mt_team_results(model, team, save_path=None, show=True):
    """Plot thrombectomy model results for a single stroke team."""
    results = model.team_results.xs(team, level='stroke_team')
    return _plot_bars(results, model.scenarios, save_path, show,
                      panels=MT_PANELS)
