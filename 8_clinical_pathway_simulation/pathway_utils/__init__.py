"""
Pathway simulation utilities for SAMueL-3 (thrombolysis and thrombectomy).

Adapted from the SAMueL-2 demo
(https://github.com/samuel-book/samuel_2_demo), with outcomes calculated
using the `stroke-outcome` package (continuous outcome model).

Modules
-------
data_selection : load SSNAP data and select the modelled population.
sim_parameters : summarise each stroke team's pathway for the simulation.
benchmark      : thrombolysis choice model and benchmark decisions.
pathway_model  : pathway simulation, scenarios and outcomes.
mt_model       : thrombectomy model for ischaemic stroke with NIHSS > 5.
geography      : expected transfer times from the geography tables.
plotting       : figures for scenario results.
outliers       : pull outlying team parameters in to the 1.5 x IQR fences.
summaries      : results for groups of teams, and team parameters in
                 readable units.
"""

from .data_selection import load_and_select
from .sim_parameters import calculate_sim_parameters
from .benchmark import ThrombolysisBenchmark
from .pathway_model import PathwayModel, SCENARIOS, METRICS
from .geography import load_expected_transfer_times
from .mt_model import (calculate_mt_parameters, ThrombectomyModel,
                       MT_SCENARIOS, MT_METRICS, select_target_group)
from .plotting import (plot_summary_results, plot_team_results,
                       plot_mt_summary_results, plot_mt_team_results)
from .outliers import pull_in_outliers
from .summaries import (group_summary, thrombolysis_parameter_table,
                        mt_parameter_table, readable_adjustments)
