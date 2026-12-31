"""Combine graphs from several methods by voting, with the teams and rules used in the simulation study (notebook 17)."""
import networkx as nx
import numpy as np

from utilities.data import N_GROUPS
from utilities.methods import links

TEAMS = {
    'Data only': ['PC, linear test', 'GES, stricter BIC', 'GRaSP', 'Order MCMC, linear', 'DirectLiNGAM, data only'],
    'Time order': ['PC, full use of time order', 'Search + time, linear', 'Regression, linear',
                   'DirectLiNGAM + time order', 'DAGMA + time order']}
RULES = {'any (1 or more)': 1, 'most (3 or more)': 3, 'all 5': 5}
# One method of each type, chosen in the simulation study, where the truth was known. A link is kept if any member finds it.
PANEL = ['PC, full use of time order', 'Regression, linear', 'DirectLiNGAM + time order', 'DAGMA + time order']


def shares(graph_list):
    """Share of graphs that link each pair (either direction), and share that draw each arrow one way."""
    link = sum(links(g).astype(float) for g in graph_list) / len(graph_list)
    arrow = sum((g & (1 - g.T)).astype(float) for g in graph_list) / len(graph_list)
    return link, arrow


def combine(graphs, methods, group, votes_needed):
    """Keep links with enough votes, pointing the way that most methods chose (a tie leaves direction undecided)."""
    chosen = [graphs[m, group] for m in methods]
    link_votes = sum(links(g).astype(int) for g in chosen)
    arrow_votes = sum(g & (1 - g.T) for g in chosen)
    combined = ((link_votes >= votes_needed) & (arrow_votes >= arrow_votes.T)).astype(int)
    np.fill_diagonal(combined, 0)
    return combined


def combined_groups(graphs, methods, votes_needed):
    return [combine(graphs, methods, g, votes_needed) for g in range(1, N_GROUPS + 1)]


def has_loop(graph):
    """Do the one-way arrows contain a loop? If so, the graph is not a true DAG."""
    return not nx.is_directed_acyclic_graph(nx.from_numpy_array(graph & (1 - graph.T), create_using=nx.DiGraph))
