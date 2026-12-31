"""Draw a causal graph in which bolder arrows mean stronger agreement. Uses the Graphviz program 'dot' for the layout."""
import io
import subprocess

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

FORWARD, BACKWARD = (0, 64, 112), (200, 110, 0)


def _shade(colour, agreement):
    strength = 0.3 + 0.7 * agreement
    return '#%02x%02x%02x' % tuple(round(255 + (c - 255) * strength) for c in colour)


def _width(agreement):
    return 0.7 + 5.3 * agreement ** 1.5


def draw_dag(link_share, arrow_share, names, earliest, latest, only_effect=None, smallest=0.0):
    """Draw every link found in more than 'smallest' of the graphs, with variables in time order from top to bottom.

    An arrowhead is drawn only if at least half of the graphs containing the link agree on that direction.
    Orange dashed arrows point back in time, which cannot be right.
    Boxes with a dashed outline have an order given as a range or not known; ranges are placed at their earliest point."""
    step = [e if e > -float("inf") else None for e in earliest]
    known = lambda i, j: step[i] is not None and step[j] is not None
    lines, used, backward = [], set(), False
    for i in range(len(names)):
        for j in range(i + 1, len(names)):                 # variables are sorted by earliest time
            share = link_share[i, j]
            if share <= smallest or (only_effect and names[j] != only_effect):
                continue
            ahead, back = arrow_share[i, j], arrow_share[j, i]
            direction = 'none' if ahead == back or max(ahead, back) < share / 2 - 1e-9 else 'forward' if ahead > back else 'back'
            wrong = (direction == 'back' and earliest[j] > latest[i]) or (direction == 'forward' and earliest[i] > latest[j])
            backward |= wrong
            used |= {i, j}
            lines.append(f'n{i}->n{j} [penwidth={_width(share):.2f}, color="{_shade(BACKWARD if wrong else FORWARD, share)}", '
                         f'style={"dashed" if wrong else "solid"}, dir={direction}'
                         f'{", constraint=false" if not known(i, j) or step[i] == step[j] else ""}];')
    shown = used if only_effect else set(range(len(names)))
    levels = [[i for i in sorted(shown) if step[i] == s] for s in sorted({step[i] for i in shown if step[i] is not None})]
    box = lambda i: '' if earliest[i] == latest[i] else ', style="rounded,filled,dashed"'
    ranks = [f'n{i} [label="{names[i]}"{box(i)}];' for i in shown if step[i] is None]
    ranks += ['{rank=same; ' + ' '.join(f'n{i} [label="{names[i]}"{box(i)}];' for i in level) + '}' for level in levels]
    if not only_effect:                                     # hold the rows in time order
        ranks += [f'n{a[0]}->n{b[0]} [style=invis];' for a, b in zip(levels, levels[1:])]
    source = ('digraph { rankdir=' + ('LR' if only_effect else 'TB') + '; newrank=true; nodesep=0.45; ranksep=0.75; '
              'node [shape=box, style="rounded,filled", fillcolor="#F2F2F2", color="#666666", fontname="Helvetica", '
              'fontsize=17, margin="0.16,0.08"]; edge [arrowsize=0.9];' + '\n'.join(ranks + lines) + '}')
    png = subprocess.run(['dot', '-Tpng', '-Gdpi=200'], input=source.encode(), capture_output=True, check=True).stdout
    picture = plt.imread(io.BytesIO(png))
    width = 6 if only_effect else 13
    height = width * picture.shape[0] / picture.shape[1]
    fig, (ax, key) = plt.subplots(2, 1, figsize=(width, height + 0.9), height_ratios=[height, 0.9], layout='constrained')
    ax.imshow(picture)
    ax.axis('off')
    key.axis('off')
    handles = [Line2D([], [], color=_shade(FORWARD, s), linewidth=_width(s), label=f'{100 * s:.0f}% agree')
               for s in (0.25, 0.5, 0.75, 1)]
    if backward:
        handles.append(Line2D([], [], color=_shade(BACKWARD, 1), linewidth=2.5, linestyle='dashed', label='Points back in time'))
    key.legend(handles=handles, loc='center', ncol=3 if only_effect else 5, frameon=False, fontsize=10 if only_effect else 12)
    return fig
