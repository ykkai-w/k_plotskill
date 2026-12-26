"""
Publication figures (k_plotskill, Paradigm B: Times serif, compact single-column canvas)
for two result cases:

  FORWARD-EN015-vocabulary-expansion : vocabulary expansion vs. word-level metrics
  TRANSFER-EN017-variance-sensitivity: coverage vs. nominal level, and interval length

build_figures(payload) -> {case_id: matplotlib.figure.Figure}
Each returned Figure carries a ``k_plotskill_caption`` string attribute.
No file I/O, no show/savefig, no network access.
"""

import numpy as np
import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.figure import Figure
from matplotlib.ticker import MultipleLocator

# ── Paradigm B palette ──────────────────────────────────────────────────────
COLOR = {
    'primary':   '#2171b5',   # blue  — main series
    'secondary': '#ef8a62',   # orange — contrast series (colour-blind safe pair)
    'emphasis':  '#2f2f2f',   # near-black — third series
    'light':     '#969696',   # grey — reference lines
}


def _serif_stack():
    """Times New Roman when installed, DejaVu Serif as fallback."""
    installed = {f.name for f in font_manager.fontManager.ttflist}
    stack = [n for n in ('Times New Roman', 'DejaVu Serif') if n in installed]
    return stack or ['DejaVu Serif']


def _rc():
    return {
        'font.family':       'serif',
        'font.serif':        _serif_stack(),
        'mathtext.fontset':  'stix',
        'font.size':         9,
        'axes.labelsize':    10,
        'axes.labelweight':  'bold',
        'axes.labelpad':     5,
        'axes.spines.top':   False,
        'axes.spines.right': False,
        'axes.linewidth':    1.0,
        'axes.grid':         False,
        'xtick.direction':   'out',
        'ytick.direction':   'out',
        'xtick.labelsize':   8,
        'ytick.labelsize':   8,
        'xtick.major.size':  3.2,
        'ytick.major.size':  3.2,
        'legend.frameon':    False,
        'legend.fontsize':   7,
        'figure.dpi':        600,
        'savefig.dpi':       1200,
    }


def _get_case(payload, case_id):
    for case in payload['cases']:
        if case['case_id'] == case_id:
            return case
    raise KeyError(case_id)


# ── Case 1: vocabulary expansion (Table 7) ──────────────────────────────────
def _fig_vocabulary(case):
    rows = sorted(case['rows'], key=lambda r: r['synthetic_words'])

    label_map = {
        'EDA':              'EDA',
        'DECOM':            'DECOM',
        'EMCO (gamma=1)':   'EMCO\n($\\gamma$=1)',
        'EMCO (gamma=0.1)': 'EMCO\n($\\gamma$=0.1)',
    }
    labels = [label_map.get(r['method'], r['method']) for r in rows]
    words = np.array([r['synthetic_words'] for r in rows], dtype=float)
    recall = np.array([r['recall'] for r in rows], dtype=float)
    tnr = np.array([r['tnr'] for r in rows], dtype=float)
    bacc = np.array([r['balanced_accuracy'] for r in rows], dtype=float)
    x = np.arange(len(rows))

    fig = Figure(figsize=(3.5, 3.9))
    fig.patch.set_facecolor('white')
    gs = fig.add_gridspec(
        2, 1, height_ratios=[1.0, 1.2], hspace=0.13,
        left=0.175, right=0.975, top=0.965, bottom=0.125,
    )
    ax_top = fig.add_subplot(gs[0, 0])
    ax_bot = fig.add_subplot(gs[1, 0], sharex=ax_top)

    # (a) vocabulary expansion — a count, own panel, zero baseline kept
    ax_top.bar(x, words, width=0.40, color=COLOR['primary'], alpha=0.85,
               edgecolor='white', linewidth=0.5, zorder=2)
    for xi, wi in zip(x, words):
        ax_top.text(xi, wi + 45, f'{wi:.1f}', ha='center', va='bottom',
                    fontsize=7, color=COLOR['primary'])
    ax_top.set_ylabel('New words')
    ax_top.set_ylim(0, 2400)
    ax_top.yaxis.set_major_locator(MultipleLocator(500))
    ax_top.set_axisbelow(True)
    ax_top.grid(True, axis='y', linestyle='--', linewidth=0.5, alpha=0.25)
    ax_top.grid(False, axis='x')
    ax_top.tick_params(axis='x', labelbottom=False, length=0)
    ax_top.text(-0.175, 1.0, '(a)', transform=ax_top.transAxes,
                fontsize=9, fontweight='bold', ha='left', va='bottom')

    # (b) word-level identification metrics — four independent categories,
    #     so each method is a standalone marker, not a connected path
    series = [
        (recall, 'Recall',             COLOR['primary'],   'o'),
        (tnr,    'True-negative rate', COLOR['secondary'], 's'),
        (bacc,   'Balanced accuracy',  COLOR['emphasis'],  '^'),
    ]
    for values, name, color, marker in series:
        ax_bot.plot(x, values, linestyle='none', marker=marker,
                    markersize=4.6, markerfacecolor='white',
                    markeredgecolor=color, markeredgewidth=1.2,
                    label=name, zorder=3)

    ax_bot.set_ylabel('Proportion')
    ax_bot.set_ylim(0, 1.05)
    ax_bot.yaxis.set_major_locator(MultipleLocator(0.2))
    ax_bot.set_xlim(-0.5, len(rows) - 0.5)
    ax_bot.set_xticks(x)
    ax_bot.set_xticklabels(labels, fontsize=8)
    ax_bot.set_axisbelow(True)
    ax_bot.grid(True, axis='y', linestyle='--', linewidth=0.5, alpha=0.25)
    ax_bot.grid(False, axis='x')
    ax_bot.legend(loc='lower left', bbox_to_anchor=(0.30, 0.03),
                  frameon=False, fontsize=7, handlelength=1.0,
                  handletextpad=0.35, labelspacing=0.3, borderpad=0.2)
    ax_bot.text(-0.175, 1.0, '(b)', transform=ax_bot.transAxes,
                fontsize=9, fontweight='bold', ha='left', va='bottom')

    fig.k_plotskill_caption = (
        'Vocabulary expansion and word-level identification for four oversampling '
        'configurations on Reuters titles. Observations are words of the majority-only '
        'vocabulary, and a word is positive when it occurs in minority-class test '
        'documents. (a) Number of new words that oversampling adds to the minority '
        'vocabulary, averaged over categories and repetitions. (b) Recall, true-negative '
        'rate and balanced accuracy of that word-level task. Methods are ordered by '
        'vocabulary expansion, and $\\gamma$ is the EMCO extrapolation parameter. '
        'Sampling ratio 0.2, five repetitions per category, macro-averaged across '
        'categories. Source: Table 7 of "Extrapolated Markov Chain Oversampling Method '
        'for Imbalanced Text Classification" (Journal of Machine Learning Research, '
        '2026, p. 19).'
    )
    return fig


# ── Case 2: variance sensitivity (Table 4) ──────────────────────────────────
def _fig_variance(case):
    rows = list(case['rows'])
    names = [r['method'] for r in rows]
    coverage = np.array([r['coverage'] for r in rows], dtype=float)
    length = np.array([r['interval_length'] for r in rows], dtype=float)
    nominal = float(case['nominal_coverage'])
    y = np.arange(len(rows))[::-1]          # first listed method on top

    fig = Figure(figsize=(3.6, 1.75))
    fig.patch.set_facecolor('white')
    gs = fig.add_gridspec(
        1, 2, wspace=0.22,
        left=0.235, right=0.975, top=0.885, bottom=0.275,
    )
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1], sharey=ax_a)

    panels = [
        (ax_a, coverage, (0.4935, 0.5665), 0.02, 'Coverage',        '(a)'),
        (ax_b, length,   (0.8360, 0.9560), 0.05, 'Interval length', '(b)'),
    ]
    for ax, values, xlim, step, xlabel, tag in panels:
        ax.set_axisbelow(True)
        ax.grid(True, axis='x', linestyle='--', linewidth=0.4, alpha=0.25)
        ax.grid(False, axis='y')
        if ax is ax_a:
            ax.axvline(nominal, color=COLOR['light'], linewidth=1.0,
                       linestyle=(0, (4, 3)), zorder=1)
        ax.plot(values, y, linestyle='none', marker='o', markersize=5,
                color=COLOR['primary'], markeredgecolor='white',
                markeredgewidth=0.8, zorder=3)
        span = xlim[1] - xlim[0]
        for vi, yi in zip(values, y):
            ax.text(vi + 0.035 * span, yi, f'{vi:g}', ha='left', va='center',
                    fontsize=7, color=COLOR['primary'])
        ax.set_xlim(*xlim)
        ax.xaxis.set_major_locator(MultipleLocator(step))
        ax.set_ylim(-0.65, len(rows) - 0.35)
        ax.set_xlabel(xlabel, fontsize=9)
        ax.tick_params(axis='y', length=0)
        ax.text(0.0, 1.03, tag, transform=ax.transAxes, fontsize=9,
                fontweight='bold', ha='left', va='bottom')

    ax_a.set_yticks(y)
    ax_a.set_yticklabels(names, fontsize=8)
    ax_b.tick_params(axis='y', labelleft=False)

    fig.k_plotskill_caption = (
        'Coverage and length of three uncertainty-interval methods under approximate '
        'Bayesian estimation. (a) Average coverage proportion; '
        'the dashed line is the nominal level of {nom:.2f}. '
        '(b) Average length of the same intervals. Setting: {dom} domains, {runs} '
        'simulation runs, {res} resamples, true $\\sigma^2$ = {sig}. Source: Table 4 of '
        '"Simulation-based Calibration of Uncertainty Intervals under Approximate '
        'Bayesian Estimation" (Journal of Machine Learning Research, 2026, p. 27).'
    ).format(
        nom=nominal,
        dom=case['domains'],
        runs=case['simulation_runs'],
        res=case['resamples'],
        sig=case['true_sigma_squared'],
    )
    return fig


def build_figures(payload):
    with mpl.rc_context(_rc()):
        figures = {
            'FORWARD-EN015-vocabulary-expansion': _fig_vocabulary(
                _get_case(payload, 'FORWARD-EN015-vocabulary-expansion')),
            'TRANSFER-EN017-variance-sensitivity': _fig_variance(
                _get_case(payload, 'TRANSFER-EN017-variance-sensitivity')),
        }
        for fig in figures.values():
            fig.canvas.draw()   # resolve fonts/layout under the same rc context
    return figures
