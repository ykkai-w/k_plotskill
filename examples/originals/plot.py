"""Publication figures for three digitized cases (k_plotskill, paradigm B: Times + compact canvas).

build_figures(payload) -> {case_id: matplotlib.figure.Figure}
No file I/O, no network, no savefig, no show.

payload v2 fields used: case/panel x_scale, y_scale; panel.source_tick_values,
panel.source_axis_limits; case.source_range. All axes here are drawn on the
scale supplied by the payload (linear for all three published figures).
"""

import os
import re

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.text import Text
from matplotlib.ticker import FixedLocator, NullLocator, FuncFormatter

# ── 范式 B 基础 rcParams(按最终版面宽度设计,刻度文字不小于 7pt)──────────────
_RC = {
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif'],
    'mathtext.fontset': 'stix',
    'font.size': 8,
    'axes.labelsize': 8.5,
    'axes.labelweight': 'bold',
    'axes.labelpad': 2.5,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.linewidth': 0.8,
    'axes.grid': False,
    'xtick.direction': 'out',
    'ytick.direction': 'out',
    'xtick.labelsize': 7.3,
    'ytick.labelsize': 7.3,
    'xtick.major.size': 2.5,
    'ytick.major.size': 2.5,
    'xtick.major.width': 0.7,
    'ytick.major.width': 0.7,
    'legend.frameon': False,
    'legend.fontsize': 7.3,
    'figure.dpi': 300,
    'savefig.dpi': 1200,
    'savefig.bbox': 'tight',
}

COLOR = {
    'primary': '#2171b5', 'secondary': '#ef8a62', 'deep': '#08519c',
    'teal': '#42949E', 'muted': '#767676', 'light': '#969696', 'dark': '#4D4D4D',
}

_CJK_RE = re.compile(r'[\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uff00-\uffef]')
_CJK_CANDIDATES = ['STHeiti', 'Heiti SC', 'PingFang SC', 'Songti SC',
                   'Arial Unicode MS', 'Noto Sans CJK SC', 'Source Han Sans SC',
                   'Hiragino Sans GB', 'SimHei', 'Microsoft YaHei', 'WenQuanYi Zen Hei']


# ── 字体:先定字体,再算布局;缺字明确报错,不静默改英文 ───────────────────────
def _require_cjk_font():
    """返回本机可用中文字体路径;没有则报错,不退回英文标签。"""
    for name in _CJK_CANDIDATES:
        try:
            path = font_manager.findfont(name, fallback_to_default=False)
        except Exception:
            continue
        if path and os.path.exists(path):
            return path
    raise RuntimeError(
        '未找到可覆盖中文字形的字体(尝试过:%s)。请安装其中之一后重试;'
        '本图的中文标签不会自动替换为英文。' % ', '.join(_CJK_CANDIDATES))


def _bind_cjk(fig, cjk_path):
    """在 tight_layout / 首次 draw 之前,为含中日韩字符的 Text 绑定真实字体文件。"""
    for t in fig.findobj(match=Text):
        if _CJK_RE.search(t.get_text() or ''):
            prop = t.get_fontproperties().copy()
            prop.set_file(cjk_path)
            t.set_fontproperties(prop)


# ── payload v2 的尺度 / 刻度 / 轴限读取 ─────────────────────────────────────
def _scale(panel, case, axis):
    key = '%s_scale' % axis
    val = (panel or {}).get(key) or (case or {}).get(key) or 'linear'
    return str(val)


def _source_ticks(panel, axis):
    tv = (panel or {}).get('source_tick_values') or {}
    vals = tv.get(axis)
    return [float(v) for v in vals] if vals else None


def _source_limits(panel, axis):
    lim = (panel or {}).get('source_axis_limits') or {}
    v = lim.get(axis)
    return (float(v[0]), float(v[1])) if v and len(v) >= 2 else None


def _thin(ticks, lo, hi, maxn):
    """保留落在轴限内的源刻度,过密时等间隔抽取可读子集(含两端)。"""
    if not ticks:
        return None
    eps = 1e-9 * max(1.0, abs(hi - lo))
    keep = [t for t in sorted(ticks) if lo - eps <= t <= hi + eps]
    if not keep:
        return None
    while len(keep) > maxn:
        keep = keep[::2] if keep[-1] in keep[::2] else keep[::2] + [keep[-1]]
        keep = sorted(set(keep))
        if len(keep) <= 2:
            break
    return keep


def _fmt_num(v):
    s = ('%g' % v)
    return s


def _apply_axis(ax, panel, case, axis, lim, maxn):
    setter = ax.set_xscale if axis == 'x' else ax.set_yscale
    setter(_scale(panel, case, axis))          # 严格用给定尺度,不自动 log
    a = ax.xaxis if axis == 'x' else ax.yaxis
    if lim is not None:
        (ax.set_xlim if axis == 'x' else ax.set_ylim)(lim[0], lim[1])
        ticks = _thin(_source_ticks(panel, axis), lim[0], lim[1], maxn)
        if ticks:
            a.set_major_locator(FixedLocator(ticks))
    a.set_minor_locator(NullLocator())         # Locator 只给 locator
    a.set_major_formatter(FuncFormatter(lambda v, p: _fmt_num(v)))


def _panels_sorted(case):
    return sorted(case.get('panels', []), key=lambda p: str(p.get('panel_id')))


def _method_order(case):
    order = []
    for p in case.get('panels', []):
        for s in p.get('series', []):
            if s['method'] not in order:
                order.append(s['method'])
    return order


# ── Case 1: 事件级累计 SHAP(中文,3.29335 in)──────────────────────────────
def _event_curve(case):
    cjk = _require_cjk_font()                  # 布局之前先确定字体
    w = float(case.get('target_width_inches', 3.29335))
    panels = _panels_sorted(case)
    panel0 = panels[0] if panels else {}

    with plt.rc_context(_RC):
        fig, ax = plt.subplots(figsize=(w, w * 0.72))
        fig.patch.set_facecolor('white')
        fig.subplots_adjust(left=0.185, right=0.975, top=0.955, bottom=0.175)

        ymin, ymax = np.inf, -np.inf
        for panel in panels:
            for s in panel['series']:
                x = np.asarray(s['x'], dtype=float)      # 41 点,保持原顺序
                y = np.asarray(s['y'], dtype=float)
                ymin, ymax = min(ymin, y.min()), max(ymax, y.max())
                ax.plot(x, y, color=COLOR['primary'], linewidth=1.4,
                        marker='o', markersize=2.2, markerfacecolor='white',
                        markeredgewidth=0.6, markeredgecolor=COLOR['primary'],
                        zorder=3)

        xlim = _source_limits(panel0, 'x')
        if xlim is None:
            rng = (case.get('source_range') or {}).get('x')   # 刻度范围,非轴限
            if rng:
                pad = 0.03 * (float(rng[1]) - float(rng[0]))
                xlim = (float(rng[0]) - pad, float(rng[1]) + pad)
            else:
                xs = np.concatenate([np.asarray(s['x'], float)
                                     for p in panels for s in p['series']])
                pad = 0.03 * (xs.max() - xs.min())
                xlim = (xs.min() - pad, xs.max() + pad)

        ylim = _source_limits(panel0, 'y')
        if ylim is None:
            lo = min(0.0, ymin)
            ylim = (lo - 0.03 * (ymax - lo), ymax + 0.12 * (ymax - lo))

        _apply_axis(ax, panel0, case, 'x', xlim, 6)
        _apply_axis(ax, panel0, case, 'y', ylim, 5)
        # Keep a regular vertical reading grid; the data remain untouched.
        source_y_ticks = _source_ticks(panel0, 'y')
        if source_y_ticks:
            ax.yaxis.set_major_locator(FixedLocator(source_y_ticks))

        prune = None
        for ref in case.get('references', []):
            if ref.get('axis') != 'x':
                continue
            xv = float(ref['value'])
            prune = xv
            ax.axvline(xv, color=COLOR['dark'], linewidth=1.0,
                       linestyle=(0, (4, 2.5)), alpha=0.9, zorder=2)
            # One reference line: its meaning is carried by the caption.

        if prune is not None:
            ax.xaxis.set_major_locator(FixedLocator(sorted(set(ax.get_xticks()) | {prune})))

        ax.set_xlabel('事件索引 t')
        ax.set_ylabel('累计 SHAP 值')
        ax.set_axisbelow(True)
        ax.grid(True, axis='y', linestyle='--', linewidth=0.45, alpha=0.20)
        ax.grid(False, axis='x')

        _bind_cjk(fig, cjk)                    # 绑定后再交由调用方布局/导出

    prune_txt = ('，虚线为剪枝位置 t = %s' % _fmt_num(prune)) if prune is not None else ''
    fig.k_plotskill_caption = (
        '累计值为索引不大于 t 的事件 SHAP 贡献之和%s。数据由原刊图近似取数。' % prune_txt
    )
    return fig


# ── Case 2: 两实例的 anytime 误差曲线(6.20833 in,面板各用源轴限)────────────
def _budget_curves(case):
    style = {
        'APGAI':    dict(color=COLOR['deep'],      ls='-'),
        'DSR-G':    dict(color=COLOR['secondary'], ls=(0, (1.6, 1.4))),
        'DSH-G-WR': dict(color=COLOR['teal'],      ls=(0, (5, 2))),
        'Unif':     dict(color=COLOR['muted'],     ls=(0, (6, 1.6, 1, 1.6))),
    }
    spare = [dict(color=COLOR['primary'], ls='-'), dict(color=COLOR['dark'], ls=(0, (3, 1.5))),
             dict(color=COLOR['light'], ls=(0, (1, 1.2)))]

    def st(method, i):
        return style.get(method, spare[i % len(spare)])

    panels = _panels_sorted(case)
    w = float(case.get('target_width_inches', 6.20833))

    with plt.rc_context(_RC):
        # 两实例源轴限不同,不 sharey;方法样式跨面板一致
        fig, axes = plt.subplots(1, max(len(panels), 1), figsize=(w, w * 0.40))
        axes = np.atleast_1d(axes)
        fig.patch.set_facecolor('white')
        fig.subplots_adjust(left=0.075, right=0.985, top=0.845, bottom=0.185, wspace=0.235)

        for k, (ax, panel) in enumerate(zip(axes, panels)):
            xs, ys = [], []
            for i, s in enumerate(panel['series']):
                x = np.asarray(s['x'], float)          # 全部顶点,原顺序,不平滑
                y = np.asarray(s['y'], float)
                xs.append(x)
                ys.append(y)
                sp = st(s['method'], i)
                ax.plot(x, y, color=sp['color'], linestyle=sp['ls'], linewidth=1.3,
                        label=s['method'], solid_capstyle='butt', zorder=3 + i)

            xlim = _source_limits(panel, 'x')
            if xlim is None:
                xa = np.concatenate(xs)
                xlim = (float(xa.min()), float(xa.max()))
            ylim = _source_limits(panel, 'y')
            if ylim is None:
                ya = np.concatenate(ys)
                pad = 0.04 * (ya.max() - ya.min())
                ylim = (float(ya.min()) - pad, float(ya.max()) + pad)

            _apply_axis(ax, panel, case, 'x', xlim, 6)
            _apply_axis(ax, panel, case, 'y', ylim, 6)

            ax.set_xlabel('t')
            ax.set_ylabel('Error probability')
            ax.set_axisbelow(True)
            ax.grid(True, axis='y', linestyle='--', linewidth=0.45, alpha=0.20)
            ax.grid(False, axis='x')
            ax.text(-0.02, 1.045, '(%s)' % str(panel.get('panel_id', k)).lower(),
                    transform=ax.transAxes, fontsize=8.5, fontweight='bold',
                    ha='left', va='bottom')

        for ax in axes[len(panels):]:
            ax.set_visible(False)

        order = _method_order(case)
        handles = [Line2D([], [], color=st(m, i)['color'], linestyle=st(m, i)['ls'],
                          linewidth=1.3) for i, m in enumerate(order)]
        fig.legend(handles=handles, labels=order, loc='upper center',
                   bbox_to_anchor=(0.53, 1.01), ncol=max(len(order), 1), frameon=False,
                   fontsize=7.5, handlelength=1.9, handletextpad=0.4, columnspacing=1.2)

    fig.k_plotskill_caption = (
        'Empirical anytime error probability on two Gaussian instances. '
        '(a) μ ∈ {0.55, 0.45}¹⁰, three good arms, θ = 0.5; '
        '(b) μ = −(0.1, 0.4, 0.5, 0.6), θ = 0. '
        'Approximate digitization of the published figure.'
    )
    return fig


# ── Case 3: 12 个月覆盖率散点(4.2 in,4 列 3 行,月份同尺度)──────────────────
def _coverage_facets(case):
    mstyle = {
        'Orig Fitted': dict(color=COLOR['primary'],   mk='o', hollow=True),
        'Rescaled':    dict(color='#D76C3E',          mk='^', hollow=False),
        'Pivot':       dict(color='#75439B',          mk='s', hollow=True),
    }
    spare = [dict(color=COLOR['teal'], mk='D'), dict(color=COLOR['light'], mk='v')]

    def st(method, i):
        return mstyle.get(method, spare[i % len(spare)])

    panels = _panels_sorted(case)
    n = len(panels)
    ncol = 4
    nrow = int(np.ceil(n / float(ncol))) if n else 1
    w = float(case.get('target_width_inches', 4.2))

    # 所有月份同尺度:取各面板源轴限的并集,缺失时回退到数据范围
    def _union(axis, arrays):
        lims = [_source_limits(p, axis) for p in panels]
        lims = [l for l in lims if l is not None]
        if lims:
            return (min(l[0] for l in lims), max(l[1] for l in lims))
        a = np.concatenate(arrays)
        pad = 0.04 * (a.max() - a.min())
        return (float(a.min()) - pad, float(a.max()) + pad)

    xs = [np.asarray(s['x'], float) for p in panels for s in p['series']]
    ys = [np.asarray(s['y'], float) for p in panels for s in p['series']]
    xlim = _union('x', xs)
    ylim = _union('y', ys)

    with plt.rc_context(_RC):
        fig, axes = plt.subplots(nrow, ncol, figsize=(w, w * 1.00),
                                 sharex=True, sharey=True)
        axes = np.atleast_1d(axes).ravel()
        fig.patch.set_facecolor('white')
        fig.subplots_adjust(left=0.125, right=0.985, top=0.905, bottom=0.12,
                            hspace=0.18, wspace=0.10)

        yrefs = [r for r in case.get('references', []) if r.get('axis') == 'y']

        for j, (ax, panel) in enumerate(zip(axes, panels)):
            for r in yrefs:                    # 名义水平,每面板一条
                ax.axhline(float(r['value']), color=COLOR['muted'], linewidth=0.8,
                           linestyle=(0, (3, 2)), alpha=0.9, zorder=1)
            for i, s in enumerate(panel['series']):
                sp = st(s['method'], i)
                ax.scatter(np.asarray(s['x'], float), np.asarray(s['y'], float),
                           s=3.2, marker=sp['mk'],
                           facecolors='none' if sp.get('hollow') else sp['color'],
                           edgecolors=sp['color'], linewidths=0.26,
                           alpha=0.72, zorder=2 + i)

            cond = panel.get('condition', {}) or {}
            mo = cond.get('month')
            try:
                tag = '%02d' % int(mo)
            except (TypeError, ValueError):
                tag = str(panel.get('panel_id'))
            ax.text(0.04, 0.96, tag, transform=ax.transAxes, fontsize=7.3,
                    ha='left', va='top', color='#2f2f2f', zorder=6)

            _apply_axis(ax, panel, case, 'x', xlim, 3)
            _apply_axis(ax, panel, case, 'y', ylim, 3)
            ax.set_axisbelow(True)
            ax.grid(True, axis='y', linestyle='--', linewidth=0.35, alpha=0.18)
            ax.grid(False, axis='x')
            ax.tick_params(length=2.0, pad=1.5)

        for ax in axes[n:]:
            ax.set_visible(False)

        fig.text(0.55, 0.015, 'Respondents', ha='center', va='bottom',
                 fontsize=8.5, fontweight='normal')
        fig.text(0.016, 0.51, 'Coverage', ha='left', va='center', rotation=90,
                 fontsize=8.5, fontweight='normal')

        order = _method_order(case)
        handles = [Line2D([], [], linestyle='None', marker=st(m, i)['mk'], markersize=3.2,
                          markerfacecolor='none' if st(m, i).get('hollow') else st(m, i)['color'],
                          markeredgecolor=st(m, i)['color'], markeredgewidth=0.4,
                          color=st(m, i)['color']) for i, m in enumerate(order)]
        fig.legend(handles=handles, labels=order, loc='upper center',
                   bbox_to_anchor=(0.56, 1.005), ncol=max(len(order), 1), frameon=False,
                   fontsize=7.3, handlelength=1.2, handletextpad=0.3, columnspacing=1.0)

    fig.k_plotskill_caption = (
        'Domain-level interval coverage by month (01–12), with 166 domains per month. '
        'The dashed line marks nominal coverage of 0.50. '
        'Approximate digitization of the published figure.'
    )
    return fig


_DISPATCH = {
    'event_curve': _event_curve,
    'budget_curves': _budget_curves,
    'coverage_facets': _coverage_facets,
}


def build_figures(payload):
    figs = {}
    for case in (payload or {}).get('cases', []):
        fn = _DISPATCH.get(case.get('plot_kind'))
        if fn is None:
            continue
        figs[case['case_id']] = fn(case)
    return figs
