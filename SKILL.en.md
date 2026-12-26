---
name: k-plotskill
description: >-
  Use this skill whenever the user wants to create publication-quality charts, plots, or data visualizations for academic papers, journals, or research reports — using Matplotlib or Plotly. Triggers include any mention of 'academic chart', 'publication figure', 'journal-quality plot', 'Nature figure', 'Science figure', 'matplotlib', 'plotly', forest plot, heatmap, time series visualization, financial charts (equity curves, drawdown, Sharpe ratio), residual diagnostics, S-curve fitting, multi-panel layout, or any request for professional data visualization with a scholarly aesthetic. This skill covers TWO publication paradigms: Nature/Science/Cell (Arial sans-serif + editable SVG) and Springer/Elsevier/Wiley (Times serif + high-DPI PNG). Default to Springer paradigm (small canvas, Times) unless the user explicitly targets Nature-family journals. Use this skill even for casual requests like 'make a chart' or 'visualize this data' — default to academic style unless told otherwise.
---

# k_plotskill — Academic Visualization Skill

## Plotting principles (take precedence over defaults in the examples below)

Use a compact academic style, a blue–orange–gray palette, and high-precision export. The following principles apply to multiple metrics, interval results, and dense figures; simple tasks can use the corresponding template directly.

Do not use concentric circles, three-layer halos, or bullseye emphasis. When an event location needs highlighting, a thin line, short label, or small single-layer marker is sufficient. Ordinary hollow scatter markers may still represent data and distinguish methods. Select worthwhile design choices from reference figures individually; do not copy an entire appearance merely because of the journal or publication status.

1. **Identify the comparison and the quantities first.** Metrics with different units or meanings belong in separate panels, separate figures, or columns of a numerical matrix, not on one shared metric axis in their original values. Keep method order consistent with visual encoding. Matrix colors may reflect relative positions within each column, but cells must still show the original values and the caption must explain the coloring. Do not interpret colors across columns as absolute cross-metric magnitudes or change calculations to accommodate a layout. Distinguish missing values from zero.
2. **Set axis ranges from the chart type and data.** Bar charts retain a zero baseline. For points, lines, and intervals, cover the observed values, interval endpoints, and meaningful reference values, with clear ticks. Do not mechanically apply a range of 0 to max×1.12 that cuts off negative values or intervals. Use matching scales when directly comparing panels of the same quantity; quantities with different units require their own axes. Reference lines can show benchmarks such as nominal coverage.
3. **Draw intervals according to their meaning.** Standard deviations, standard errors, confidence intervals, prediction intervals, and average interval lengths are distinct quantities. Convert lower and upper endpoints into asymmetric error lengths. Reported interval lengths are results in their own right. Label only the interval type and level supplied in the materials; do not invent error bars from means.
4. **Design at the final publication size.** When no layout is specified, start at about 3.5 inches wide for a single plot and about 7 inches for a dense multi-panel figure. These are working defaults, not journal requirements. Calculate text sizes using the actual exported width rather than drawing at 12 inches and shrinking into a 7-inch space. Aim to keep ticks and in-table text at 7–9 pt at the final width. Resolve crowding with shorter labels, fewer unnecessary ticks, shared legends, vertical arrangements, or separate figures, not progressively smaller text. When many methods and metrics mainly require row-by-row comparison, a numerical matrix with original values may work better; retain graphical forms when curves, distances, or intervals need to be read. The correspondence between identifying numbers or symbols and full names must be available in the accompanying caption or text; both need not be crammed into the figure. Inspect the actual exported figure after saving. A simple figure that is already clear does not need a new chart type.

   Eight rows of interval results can still fit a single-column plot; do not automatically widen it because there are eight rows. Reserve the left margin for method-name widths and set height from the number of rows. Compare alternatives both at actual publication size and at equal displayed widths, considering the proportions of text, points, and lines. Passing overlap and minimum-font-size checks establishes readability, not compactness.

   As panels are added, try suitable row and column counts at the target width before increasing height or splitting the figure. Do not always add rows until a compact figure becomes a long strip, or successively reduce tick, condition-label, and legend sizes. For comparisons against an original figure of the same scenario, prefer the original panel arrangement and order so that individual panels can be matched. If the arrangement changes, preserve condition or time order. Set one coherent group of readable text sizes before arranging the data areas. Shared axis labels and legends also require space and must be separate from outer tick labels. Do not put supxlabel/supylabel against the canvas edge and hope saving will resolve collisions. Choose one layout approach: constrained layout that includes shared text in its measurements, or explicit margins with subplots_adjust. Once layout is established, the save function must not unconditionally call tight_layout.

5. **Use text inside the figure for identification and reading values.** Axis labels name quantities and necessary units; legends name methods; panels carry short month or condition labels. Compare against the reference figure item by item, removing repetitive modifiers, bilingual parenthetical glosses, full conditional sentences, and explanations already supplied by the legend. Abbreviations and symbols must be identifiable from the caption or manuscript. Do not shorten away information that changes interpretation, such as “cumulative,” “difference,” units, or interval levels. Put sources, calculation definitions, longer conditions, and result interpretation into concise accompanying captions. Instructions such as “preserve symbols,” “do not truncate,” and “retain everything” should be executed, not rewritten as explanations inside the figure. When positions already convey values and intervals, do not label every exact value by default. Add values when close results need distinguishing or the user requests precise readings.

   If the position of a single event or threshold line is readable from the ticks, draw the line and explain it in the caption by default; do not repeat a name and coordinate such as “剪枝 t = −15” (“pruning t = −15”) beside it. Explain method choices and results in the manuscript. Use short in-figure labels only when multiple distinct event lines are difficult to match through a caption. This choice is not a ban on all annotations.

   After plotting, inspect axis names, panel names, legends, annotations, and captions individually. Remove repeated information and words unnecessary for identification or reading values, then edit, export, and inspect again rather than only listing suggestions. Use 01–12 when the month identity is already clear; do not arbitrarily shorten quantity or method names to meet a word count. Where parameter columns already have clear symbols such as λ₁–λ₄, retain those as headers and map longer mechanism names to their subscripts once in the caption, instead of adding three or four header lines. Captions supply needed definitions, conditions, symbol meanings, and sources. They normally omit execution notes such as “all points were retained,” “no smoothing was applied,” and “all panels share coordinates,” and do not narrate the visible layout. Explain a reference line once in either the legend or caption. If the first output still contains redundancy, complete this revision before delivery.
6. **Separate text layout from numerical coordinates.** When exact value columns are needed beside a plot, use a separate text area, table axis, or axes-relative coordinates with short column names. Set data-axis ranges from the data and comparison rather than creating large blank regions to accommodate text. Reserve space for the full width of bar-end labels, especially at negative endpoints where labels can cross the frame; a small data-coordinate offset alone is insufficient. Choose black or white matrix text from the actual background color, not solely a normalized-value threshold. Light cells need dark text. Captions carry experimental conditions and explanations so these do not become long axis titles.

7. **Select fonts before computing layout.** Chinese labels need an installed sans-serif CJK font covering the required glyphs, such as STHeiti, SimHei, Noto Sans CJK SC, or Arial Unicode MS. If the global family is serif, setting font.sans-serif alone will not activate a Chinese font. Explicitly apply FontProperties(fname=the_actual_font_path) to each Text object containing Chinese while retaining its size and other styles. Bind fonts before tight_layout, constrained layout, or the first draw; do not measure with a font missing glyphs and substitute afterward. Keep the selected style for English, numbers, and mathematical text rather than applying a Chinese font to every non-ASCII character. If export produces missing-glyph warnings or boxes, fix the fonts, recompute layout, save, and inspect again.

8. **Use APIs supported by the plotting library.** Use valid color literals or the library’s color-conversion functions instead of assembling color codes by string concatenation. To give observations different error-bar colors, call errorbar separately with a single color each time or use a line collection. Do not pass a list of colors to errorbar with caps. Run the code to produce a preview, check text sizes, Chinese glyphs, and occlusion, and then export at high resolution. For code-only requests, still use compatible API patterns and do not claim the code was executed.

Data completeness means that values and their meanings are traceable, not that every number must be printed repeatedly. Preserve a copy of the data at its original precision and choose labels according to the comparison. Data and dimensions in the templates below are examples, not substitutes for the current task’s data and layout.

Continuous paths, step changes, and within-group spread are themselves results. Do not replace full curves with endpoint rankings when the path matters, or scatter plots with means when within-group distributions matter. Preserve input order and jumps at repeated x coordinates; do not smooth or remove repeated x coordinates without authorization. Distinguish cumulative values, single-period values, differences, and rolling quantities in axis labels or legends.

For dense scatter plots, make every comparison method visible before trying to lighten the appearance. Do not automatically render a method in pale gray merely because it is third in the list or called a baseline. Point colors must be distinguishable from reference lines. Combine color with shape and hollow/filled markers for redundant encoding. At the final width, check that methods can be identified in sparse regions and that no layer masks dense regions with a solid dark patch. Outlines, crosses, and lower opacity do not necessarily improve clarity; retain the previous design if they make it worse. Legends must match color, shape, and fill. Essential method identity cannot depend on opacity alone. Do not jitter or shift continuous coordinates to avoid overlap, or delete observations. In dense multi-panel figures, regular-weight axis names can let data and legends stand out; not every word needs bold type.

When comparing with a published figure, first check that its data, axis scales, ticks, and faceting conditions were all provided. Redraw using the given linear or logarithmic scale; a wide data range alone is not a reason to change it. If the research question genuinely needs another scale, draw a separate figure and explain its purpose. Do not call the visual difference between two scales a style improvement.

Before delivery, check quantity names and units against the data definitions; raw percentage values must agree with their percent signs. Put the supplied interval type and level in the figure or its accompanying caption. Do not call prediction intervals and standard errors confidence intervals, or force in a value column just to aid checking. Prefer horizontal or wrapped column names for dense matrices, and place each colorbar near its own matrix. If matrices use different encodings, make their meanings clear. Deliver captions with the images, including necessary experimental conditions rather than packing them into axis titles.

For checks of text sizes in dense figures at publication size, or missing Chinese glyphs, consult [Export checks](references/EXPORT_CHECKS.md). The supplied tools only help locate problems; inspect the final image before delivery. Ordinary simple plots do not need an elaborate workflow.

Maintain a compact, clear academic style. Do not repeat the overall figure title inside the chart. Preserve panel identities such as months, groups, and conditions; put necessary explanations in captions and the manuscript.

This skill includes:
1. **Removing decorative event markers**, with short annotations and reference lines where needed.
2. **Two style frameworks**: Nature (Arial + SVG) and Springer (Times + PNG).
3. **Multi-panel information organization** (a leading panel plus overview → deviation → relationship).
4. **Semantic color rules, field-specific palettes, and forest-plot templates**.

---

## Part 0: Choose a journal style (before plotting)

**Choose the style before drawing.** The two styles have different fonts, export formats, and canvas conventions; do not mix them.

### Decision tree

```
Is the target Nature / Science / Cell / Nat XXX / Sci Adv / NMI?
├── Yes → Style A (Arial sans-serif + SVG-first)
└── No  → Is the target Elsevier / Springer / Wiley / IEEE / economics or management?
          ├── Yes     → Style B (Times serif + high-DPI PNG)
          └── Unsure  → Default to Style B (broader applicability)
```

### Style A: Nature

| Dimension | Setting |
|---|---|
| Font | Arial / Helvetica (sans-serif) |
| Primary output | **SVG** (`svg.fonttype='none'`, editable text) |
| Secondary output | PNG @ 1200 DPI |
| Canvas | Prefer wide formats; width:height ≈ 3:1–4:1 for comparison bars; other chart types as needed |
| Baseline font size | 16 (regular) / 24 (large bar charts) / 7–9 (dense, two-column multi-panel figures) |
| Colors | Semantic (blue = proposed method, green = improvement, red = baseline) |
| Multi-panel | Leading hero panel + progressive information hierarchy |

### Style B: Springer/Elsevier (default)

| Dimension | Setting |
|---|---|
| Font | Times New Roman (serif) |
| Primary output | **PNG @ 1200 DPI** |
| Secondary output | PDF (vector) |
| Canvas | **Prefer a small (3.5, 2.5) canvas** |
| Baseline font size | 9 |
| Colors | Blue–orange contrast (color-vision friendly) |
| Multi-panel | Compact gridspec arrangement |

### Do not mix styles

- ❌ Times + SVG (serif rendering varies considerably across SVG editors).
- ❌ Arial in one figure and Times in another (keep one style across a paper).
- ❌ Nature-style SVG without a PNG backup (needed for previews and coauthor review).

---

## Part 1: Global rcParams

### Style A: Nature

```python
import matplotlib.pyplot as plt

plt.rcParams.update({
    # ── 强制三行: 必须放在所有 figure 创建之前 ──
    'font.family':       'sans-serif',
    'font.sans-serif':   ['Arial', 'Helvetica', 'DejaVu Sans', 'Liberation Sans'],
    'svg.fonttype':      'none',          # 文本保留为 <text>, 可在 Illustrator 编辑

    # 字号
    'font.size':         16,
    'axes.labelsize':    16,
    'axes.labelweight':  'normal',
    'xtick.labelsize':   14,
    'ytick.labelsize':   14,
    'legend.fontsize':   14,

    # 轴框架
    'axes.spines.top':   False,
    'axes.spines.right': False,
    'axes.linewidth':    2.5,             # 大柱图用 3, 紧凑图用 2
    'axes.grid':         False,

    # 图例
    'legend.frameon':    False,

    # 输出
    'figure.dpi':        150,             # 屏显
    'savefig.dpi':       1200,            # PNG 副本(高分辨率, 与 Springer 档统一)
    'savefig.bbox':      'tight',
})
```

> **Why `svg.fonttype='none'` matters**: the default `'path'` turns each character into Bézier paths, making text impossible to select, search, or reflow in Illustrator/Inkscape. With `'none'`, text remains in SVG `<text>` nodes and fonts are resolved when rendered. A review request to adjust letter spacing or font size can then be handled in seconds in SVG; the PNG would need to be regenerated.

### Style B: Springer/Elsevier

```python
plt.rcParams.update({
    # 字体
    'font.family':       'serif',
    'font.serif':        ['Times New Roman', 'DejaVu Serif'],
    'mathtext.fontset':  'stix',
    'font.size':         9,

    # 轴标签
    'axes.labelsize':    10,
    'axes.labelweight':  'bold',
    'axes.labelpad':     6,

    # 轴框架
    'axes.spines.top':   False,
    'axes.spines.right': False,
    'axes.linewidth':    1.0,
    'axes.grid':         False,

    # 刻度
    'xtick.direction':   'out',
    'ytick.direction':   'out',
    'xtick.labelsize':   9,
    'ytick.labelsize':   9,
    'xtick.major.size':  4,
    'ytick.major.size':  4,

    # 图例
    'legend.frameon':    False,
    'legend.fontsize':   8,

    # 尺寸与输出
    'figure.figsize':    (3.5, 2.5),
    'figure.dpi':        600,
    'savefig.dpi':       1200,
    'savefig.bbox':      'tight',
})
```

### Chinese text (both styles; retain each style’s canvas defaults)

```python
from matplotlib import font_manager
from matplotlib.text import Text
import re

# 先确认本机可用字体；不要填入不存在的字体并忽略警告。
cjk_path = font_manager.findfont('STHeiti', fallback_to_default=False)
for text in fig.findobj(match=Text):
    if re.search(r'[\u3400-\u4dbf\u4e00-\u9fff]', text.get_text()):
        prop = text.get_fontproperties().copy()
        prop.set_file(cjk_path)
        text.set_fontproperties(prop)
# 对已创建的文字执行，放在tight_layout或首次draw之前。
# 若后续又创建图例或标签，先为新文字绑定字体，再重新计算布局。
# STHeiti只是本机示例；其他系统选当地已安装、确实覆盖标签字符的字体。
```

---

## Part 2: Color system

### 2.1 General palette for Style B

```python
COLOR = {
    'primary':    '#2171b5',   # 蓝 — 主数据
    'secondary':  '#ef8a62',   # 橙 — 对比数据
    'emphasis':   '#2f2f2f',   # 近黑 — 最重要的线
    'accent':     '#d62728',   # 红 — 关键标记/预测线
    'muted':      '#6e6e6e',   # 中灰 — 移动平均等辅助线
    'light':      '#969696',   # 浅灰 — 参考线/阈值
    'fitted':     '#6baed6',   # 浅蓝 — 拟合值
    'ci':         '#bdbdbd',   # 灰 — 置信区间填充
    'deep':       '#08519c',   # 深蓝 — 趋势分量
    'dark':       '#525252',   # 深灰 — 饱和线/边界线
}
```

### 2.2 Semantic palette for Style A (added; Nature style only)

```python
PALETTE_NATURE = {
    # Proposed / 自家方法
    'blue_main':      '#0F4D92',   # 深蓝 — 主英雄方法
    'blue_secondary': '#3775BA',   # 中蓝 — 第二方法

    # Positive / 改进 (light → dark)
    'green_1':        '#DDF3DE',
    'green_2':        '#AADCA9',
    'green_3':        '#8BCF8B',

    # Baseline / 对比 (light → dark)
    'red_1':          '#F6CFCB',
    'red_2':          '#E9A6A1',
    'red_strong':     '#B64342',

    # Neutral support
    'neutral_light':  '#CFCECE',
    'neutral_mid':    '#767676',
    'neutral_dark':   '#4D4D4D',
    'neutral_black':  '#272727',

    # Accent / 标注 (用得克制)
    'gold':           '#FFD700',
    'teal':           '#42949E',
    'violet':         '#9A4D8E',
}
DEFAULT_COLORS_NATURE = ['#0F4D92', '#8BCF8B', '#B64342',
                        '#42949E', '#9A4D8E', '#CFCECE']
```

### 2.3 Soft NMI color families (added; dense multi-panel figures)

When a page compares 6+ methods and needs to read as one coherent figure, use shades within related color families rather than six saturated colors:

```python
PALETTE_NMI_PASTEL = {
    'baseline_dark':  '#484878',
    'baseline_mid':   '#7884B4',
    'baseline_soft':  '#B4C0E4',
    'ours_tiny':      '#E4E4F0',
    'ours_base':      '#E4CCD8',
    'ours_large':     '#F0C0CC',
    'delta_up':       '#2E9E44',   # 仅用于上升箭头/增益
    'delta_down':     '#E53935',   # 仅用于下降箭头/损失
}
```

### 2.4 Field-specific palettes (added)

Different fields have different visual conventions. A generic blue–orange palette can look out of place in some fields:

```python
# 显微成像 / 荧光通道(暗底)
PALETTE_IMAGING = {
    'bg':       '#000000',
    'context':  '#B8B8B8',  # 灰度背景
    'cyan':     '#22D7E6',  # 通道 1
    'magenta':  '#FF2AD4',  # 通道 2
    'white':    '#FFFFFF',  # scale bar
}

# 材料 / 物理 / 机制示意
PALETTE_MATERIAL = {
    'aqua':         '#77D7D1',
    'teal':         '#33B5A5',
    'lilac':        '#B9A7E8',
    'violet':       '#7C6CCF',
    'callout_red':  '#E53935',  # 仅用于 zoom 框
    'neutral':      '#D9D9D9',
}

# 临床 / 纵向随访
PALETTE_CLINICAL = {
    'baseline':     '#272727',  # 黑 = 基线/参考
    'week6':        '#E28E2C',
    'week13':       '#D24B40',
    'week26':       '#5B8FD6',
    'year1':        '#7BAA5B',
    'year2':        '#C45AD6',
    'group_band':   '#F2E6D9',  # forest plot 背景带
}

# 基因组 / 系统生物学
PALETTE_GENOMICS = {
    'neutral_light': '#D8D8D8',
    'neutral_mid':   '#8F8F8F',
    'wave1':         '#D9544D',  # 红族 — 一个生物状态
    'wave2':         '#5B7FCA',  # 蓝族 — 另一状态
    'wave3':         '#B89BD9',
    'outline':       '#4D4D4D',
}
```

### 2.5 Warm finance palette (Plotly finance tasks only)

```python
PRIMARY   = "#A0403C"   # 深红(主线/盈利)
SECONDARY = "#3D5A80"   # 深蓝(对比线)
NEUTRAL   = "#B8B2A8"   # 暖灰
SUCCESS   = "#5A8A6A"   # 柔和绿(亏损, A股红涨绿跌)
WARNING   = "#C49A4B"   # 暖金(均值线)
BG_COLOR  = "#FAFAF7"   # 暖白背景
GRID      = "#E8E4DE"
TEXT      = "#2D2A26"
```

### 2.6 Color requirements (both styles)

1. **Use at most three main colors per figure**, separating levels through lightness or opacity.
2. **Use blue versus orange for comparisons** (color-vision friendly), not red versus green.
3. **Prefer grays for ordinary supporting elements.** Methods being compared are not supporting elements. Even when gray is used, distinguish them from reference lines and retain readable contrast. A pruning, intervention, or decision point may receive separate emphasis when it is central to the comparison. Explain a single line in the caption by default; add short labels or a legend only when several distinct event lines are difficult to match.
4. **Use the same color for a method throughout a paper**—never blue in panel a and green in panel c.
5. **Use saturated colors sparingly**—they usually signify an actual experimental channel or highlighted subgroup, not decoration.

### 2.7 Choosing a palette

| Scenario | Palette |
|---|---|
| Default management/statistics/economics paper | `COLOR` (2.1) |
| Nature/Science submission, method versus baseline | `PALETTE_NATURE` (2.2) |
| NMI/ICML/NeurIPS submission, dense comparisons of 6+ methods | `PALETTE_NMI_PASTEL` (2.3) |
| Microscopy/fluorescence/medical imaging | `PALETTE_IMAGING` (2.4) |
| Materials/physics schematic | `PALETTE_MATERIAL` (2.4) |
| Clinical follow-up/longitudinal study | `PALETTE_CLINICAL` (2.4) |
| Genomics/systems biology | `PALETTE_GENOMICS` (2.4) |
| Quantitative finance/backtesting | Warm finance palette (2.5) |

### 2.8 Opacity encoding for ablations

Ordered variants of one method may use one color with stepped opacity or lightness, but only if every variant remains distinguishable after reduction to publication size. Without a natural order, or when curves overlap, prefer distinct colors and line styles. Low opacity is not a universal default:

```python
import numpy as np
color_rgb = (0.215686, 0.458824, 0.729412)   # blue_secondary 的 RGB
alphas = np.linspace(0.2, 1.0, n_variants)
colors = [(*color_rgb, a) for a in alphas]
# alpha=1.0 = 完整方法, alpha=0.2 = 最被消融的变体
```

---

## Part 3: Event and reference annotations

This section concerns additional emphasis on specific locations. Sampled points along a line and observations in a scatter plot are data, not subject to limits on event annotations.

### 3.1 Decide whether an annotation is needed

Mark only interventions, thresholds, pruning points, or turning points actually discussed in the research. Do not automatically highlight the last point, the maximum, or every intersection. If ticks and legends already make the figure readable, add no extra marks. When an annotation is needed, choose a sufficient arrangement using a thin reference line, short label, or small single-layer point rather than stacked decoration.

### 3.2 Location and identity

When a single event location can be read from the ticks, a thin dashed line is enough; explain its meaning in the accompanying caption.

```python
ax.axvline(event_x, color=COLOR['muted'], linewidth=0.8,
           linestyle='--', zorder=1)
# 随图交付，不画到坐标区域内。
caption = f'竖虚线表示{event_label}位置。'
```

If a reference line would cross too much data, a filled point proportionate to the main line can be used instead. Short labels may identify multiple distinct events in place, without covering data or repeating coordinates already shown by ticks. Do not add an in-figure paragraph explaining a location already covered in the caption.

### 3.3 Decorations not used

Do not draw the same coordinate as multiple circles, a separate white ring with a colored center, or a translucent halo. Do not use bullseye markers or reinstate them because “there is only one important point.” Ordinary hollow circles, squares, and triangles may distinguish data series, and thin outlines may separate adjacent points. These single-layer data symbols differ from overlaid decorative emphasis.

---

## Part 4: General patterns

### 4.1 Starting each figure (Style B)

```python
fig, ax = plt.subplots(figsize=(3.5, 2.5))
fig.patch.set_facecolor('white')

ax.set_axisbelow(True)
ax.grid(True, axis='y', linestyle='--', linewidth=0.5, alpha=0.25)
ax.grid(False, axis='x')
```

### 4.1' Starting each figure (Style A)

```python
fig, ax = plt.subplots(figsize=(7, 4.5))   # 横幅为主
fig.patch.set_facecolor('white')

# 范式 A 默认无网格 (Nature 习惯)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
```

### 4.2 Line-width hierarchy

```
Style B:
  Main data          linewidth=1.8~2.2, zorder=3+
  Supporting/fitted  linewidth=1.2~1.5, alpha=0.6, zorder=2
  Moving average     linewidth=1.2, linestyle=(0,(6,2)), alpha=0.30~0.65
  Reference/threshold linewidth=1.0~1.2, linestyle=(0,(5,3)) or '-.'
  Boundary/total     linewidth=2.0

Style A:
  Main data          linewidth=2.5~3.0
  Supporting lines   linewidth=1.5~2.0
  Reference lines    linewidth=1.2, linestyle='--', alpha=0.3
```

### 4.3 Caution with moving averages (added)

Like red markers, **moving-average lines are easy to overuse**. Their purpose is to reveal trends in the original series, not to decorate it.

❌ Do not add a moving average when:

- The data are already smooth, such as quarterly GDP.
- It almost coincides with the original line and adds no information.
- The series has fewer than 30 observations; a window longer than one-third of the series loses too much at the ends.
- “The figure looks too empty”—that is not a reason to add a moving average; it may simply reflect the data.

✓ Use one only when the series has clear high-frequency noise and the low-frequency trend revealed by the moving average is discussed in the manuscript.

### 4.4 Opacity gradients across years

For multiple years in one plot, more recent observations can be more opaque when comparing time patterns:

```python
alphas = {2021: 0.25, 2022: 0.43, 2023: 0.58, 2024: 0.77, 2025: 1.00}
for year in years:
    ax.plot(x, y, color=COLOR['primary'], alpha=alphas[year], linewidth=2.2)
```

⚠ Use this only for curves with the same structure across different years. Do not distinguish different methods or variables through opacity, which would conflict with ablation encoding.

### 4.5 Linear interpolation at crossings

Locate the exact crossing of two lines rather than relying on discrete grid points:

```python
import numpy as np, matplotlib.dates as mdates

diff = (y1 - y2).values
cross_idx = np.where((diff[1:] >= 0) & (diff[:-1] < 0))[0]
if len(cross_idx) > 0:
    i = int(cross_idx[0] + 1)
    x0 = mdates.date2num(dates.iloc[i-1].to_pydatetime())
    x1 = mdates.date2num(dates.iloc[i].to_pydatetime())
    t = float(diff[i-1] / (diff[i-1] - diff[i]))
    x_cross = x0 + t * (x1 - x0)
    y_cross = float(y1.iloc[i-1] + t * (y1.iloc[i] - y1.iloc[i-1]))
```

**Note**: do not highlight a computed crossing by default. If the manuscript discusses that location, use a short label, thin line, or small single-layer marker as in Part 3.

### 4.6 Connect forecasts seamlessly

Start the forecast at the last observed value to avoid a gap:

```python
forecast_index = pd.DatetimeIndex([last_date]).append(future_index)
forecast_values = pd.concat([
    pd.Series([actual.iloc[-1]], index=[last_date]),
    pd.Series(predicted.values, index=future_index),
])
```

### 4.7 Upper y limit and saving

```python
import numpy as np
ax.set_ylim(0, np.ceil(data.max() * 1.12 / round_to) * round_to)

plt.tight_layout(pad=0.3)

# 范式 B
plt.savefig('output.png', dpi=1200, facecolor='white')
# 范式 A (SVG-first)
plt.savefig('output.svg', bbox_inches='tight')
plt.savefig('output.png', dpi=1200, bbox_inches='tight')   # 高分辨率副本

plt.close()
```

---

## Part 5: Information hierarchy in multi-panel figures (added — overall layout)

First distinguish two kinds of multi-panel figures. **Comparable facets** show the same quantity across months, datasets, operating conditions, or parameter settings. Their panels can be equal in size and share axis names, with short month or condition labels identifying the differences. **Composite figures** use different panels for complementary results; only then consider layers such as overview, deviation, and relationship. Do not add useless panels to fill a structure.

Use shared scales when directly reading differences across comparable facets. If instances naturally cover different ranges and the main comparison is between methods within each instance, retain individual ranges with clear ticks. Repeat benchmarks such as nominal levels in every relevant panel, while consolidating outer axis titles and shared legends. Do not change units, remove months, or invent a hierarchy to manufacture “different scientific questions.”

### 5.1 Optional progression for composite figures

| Level | Question answered | Typical encoding |
|---|---|---|
| **Overview** | “What is the overall pattern?” | Stacked bars, composition plots |
| **Deviation** | “What distinguishes each group?” | Z-score deviation heatmap with a diverging colormap |
| **Relationship** | “How do variables covary?” | Scatter/bubble plot |

### 5.2 Redundancy check for composite figures

Before finalizing:

- [ ] Panel b is **not** just another visual encoding of panel a; the same data in a different chart is not new information.
- [ ] Panel c adds a dimension absent from a and b, such as correlation or a biological relationship.
- [ ] Every panel has a purpose. Faceting the same quantity by condition is not redundant merely because axis names match.

### 5.3 Common redundancy traps

| Trap | Example | Revision |
|---|---|---|
| Absolute + absolute | Stacked bars (%) and a heatmap of the same percentages | Replace the heatmap with Z-score deviations |
| Subset duplicates the whole | Full stacked bars and ranked bars for only one component | Use a scatter plot of the two component proportions |
| Two rankings | Ranked bars for two correlated metrics | Replace one with a scatter/bubble plot |
| Different charts, identical slice | Pie chart and stacked bars of the same data | Merge them or replace one with a relationship plot |

### 5.4 A leading hero panel

In a composite figure whose panels serve different purposes, the main result can receive more space. Comparisons of equivalent months, conditions, or datasets should generally use equal-size panels. Do not impose a hero panel for decoration.

- Schematic-led (mechanisms/materials): the schematic occupies 45–60% of the height, with small supporting bars or curves below.
- Asymmetric hero (genomics/systems): a circular or network plot spans several grid cells, surrounded by smaller plots answering detailed questions.
- Clinical triptych: longitudinal curves above, a forest plot in the middle, and summary bars below, with columns aligned and legends shared by row.

```python
# Hero + 支撑面板示例(范式 A)
import matplotlib.pyplot as plt
fig = plt.figure(figsize=(14, 8))
gs = fig.add_gridspec(3, 4, hspace=0.4, wspace=0.3)

ax_hero    = fig.add_subplot(gs[0:2, 0:3])   # 大: 占左上 2x3
ax_support = [fig.add_subplot(gs[i, 3]) for i in range(3)]   # 右侧三小图
ax_bottom  = fig.add_subplot(gs[2, 0:3])     # 底部跨列汇总
```

### 5.5 Shared legends

When panels compare the same methods, consider a shared legend first to reduce repetition and leave room for data:

```python
# 一行多图,顶部共享一条图例条
handles, labels = ax_first.get_legend_handles_labels()
fig.legend(handles, labels, loc='upper center',
           ncol=len(labels), frameon=False,
           bbox_to_anchor=(0.5, 1.02))
```

Separate compact legends are also appropriate when panels need to be read independently, local legends do not cover data, and sufficient plotting space remains. Choose according to the actual reading distance and layout; sharing is not mandatory.

---

## Part 6: Chart templates

### A. Dual-axis bars and line (Style B)

Bars on the left axis and a line on the right, with a moving average and reference line.

```python
from matplotlib.ticker import MaxNLocator, FuncFormatter

fig, ax1 = plt.subplots(figsize=(3.5, 2.5))
fig.patch.set_facecolor('white')

# 柱状图(左轴)
bar_width_days = 22
ax1.bar(bar_left, values, width=bar_width_days, align='edge',
        color=COLOR['primary'], alpha=0.75, edgecolor='black',
        linewidth=0.5, zorder=2)
ax1.set_ylabel('Label A')
ax1.yaxis.set_major_locator(MaxNLocator(nbins=6))
ax1.set_axisbelow(True)
ax1.grid(True, axis='y', linestyle='--', linewidth=0.5, alpha=0.25)
ax1.grid(False, axis='x')

# 折线(右轴)
ax2 = ax1.twinx()
ax2.patch.set_alpha(0)
ax2.plot(x, rate, color=COLOR['emphasis'], linewidth=1.8, zorder=4)
# MA 线 — 仅当数据有显著高频噪声时才加, 否则删除下面这行
ax2.plot(x, rate_ma3, color=COLOR['muted'], linewidth=1.2,
         linestyle=(0,(6,2)), alpha=0.65, zorder=3)
ax2.spines['right'].set_visible(True)
ax2.spines['right'].set_linewidth(0.8)
ax2.yaxis.set_major_formatter(FuncFormatter(lambda x,p: f'{x:.0f}%'))

# 参考线
ax2.axhline(threshold, color=COLOR['light'], linewidth=1.2, linestyle=(0,(2,2)))
```

### B. Multiple lines (main lines + optional moving average)

```python
fig, ax = plt.subplots(figsize=(3.5, 2.5))
fig.patch.set_facecolor('white')

# 主线(marker 区分系列)
ax.plot(x, y_A, color=COLOR['primary'], linewidth=1.8,
        marker='o', markersize=3.2, zorder=3)
ax.plot(x, y_B, color=COLOR['secondary'], linewidth=1.8,
        marker='s', markersize=3.2, zorder=3)

# MA — 仅在数据明显有高频噪声时才加, 否则删除
# ax.plot(x, ma_A, color=COLOR['primary'], linewidth=1.2,
#         linestyle=(0,(6,2)), alpha=0.30, zorder=1)

ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
```

### C. Time-series forecasting (observed + fitted + forecast + confidence interval)

```python
fig, ax = plt.subplots(figsize=(3.5, 2.5))
fig.patch.set_facecolor('white')

ax.plot(actual.index, actual.values,
        color=COLOR['primary'], linewidth=1.8, label='Actual', zorder=3)
ax.plot(fitted.index, fitted.values,
        color=COLOR['fitted'], linewidth=1.2, linestyle='--', alpha=0.6, zorder=2)
ax.plot(forecast.index, forecast.values,
        color=COLOR['accent'], linewidth=1.8, label='Forecast', zorder=4)
ax.fill_between(ci.index, ci.iloc[:,0], ci.iloc[:,1],
                color=COLOR['ci'], alpha=0.3, label='95% CI', zorder=1)

ax.legend(loc='upper left', fontsize=9)
```

### D. S-curve fitting (scatter + smooth fit + extrapolation)

```python
fig, ax = plt.subplots(figsize=(3.5, 2.5))
fig.patch.set_facecolor('white')

# 实际散点(白色描边增加辨识度)
ax.scatter(dates, actual, color=COLOR['primary'], s=35, alpha=0.7,
           edgecolors='white', linewidths=0.5, zorder=3)
# 拟合曲线(500 点平滑)
t_smooth = np.linspace(0, len(data)-1, 500)
ax.plot(dates_smooth, model(t_smooth, *params),
        color=COLOR['accent'], linewidth=1.8, zorder=2)
# 外推(虚线)
ax.plot(future_dates, model(future_t, *params),
        color=COLOR['accent'], linewidth=1.8, linestyle='--', zorder=2)
# 饱和上限
ax.axhline(y=K, color=COLOR['dark'], linestyle='-.', linewidth=1.2, alpha=0.6)
```

### E. Residual diagnostics (2×2)

```python
from scipy import stats
from statsmodels.graphics.tsaplots import plot_acf

fig = plt.figure(figsize=(11, 9))
gs = fig.add_gridspec(2, 2, hspace=0.4, wspace=0.3,
                      top=0.96, bottom=0.09, left=0.08, right=0.96)
fig.patch.set_facecolor('white')

# (a) 残差时序
ax1 = fig.add_subplot(gs[0, 0])
ax1.plot(resid.index, resid.values, color=COLOR['primary'], linewidth=1.2, alpha=0.8)
ax1.axhline(y=0, color=COLOR['accent'], linestyle='--', linewidth=1, alpha=0.7)
ax1.text(0.5, -0.18, '(a)', transform=ax1.transAxes, ha='center', va='top', fontsize=10)

# (b) ACF
ax2 = fig.add_subplot(gs[0, 1])
plot_acf(resid.dropna(), ax=ax2, lags=24, alpha=0.05, color=COLOR['primary'])
ax2.set_title('')
ax2.text(0.5, -0.18, '(b)', transform=ax2.transAxes, ha='center', va='top', fontsize=10)

# (c) 直方图 + 正态拟合
ax3 = fig.add_subplot(gs[1, 0])
ax3.hist(resid, bins=20, density=True, color=COLOR['primary'], alpha=0.7,
         edgecolor='white', linewidth=1)
x_fit = np.linspace(resid.min(), resid.max(), 200)
ax3.plot(x_fit, stats.norm.pdf(x_fit, resid.mean(), resid.std()),
         color=COLOR['accent'], linewidth=2.5, alpha=0.9)
ax3.text(0.5, -0.18, '(c)', transform=ax3.transAxes, ha='center', va='top', fontsize=10)

# (d) Q-Q 图
ax4 = fig.add_subplot(gs[1, 1])
stats.probplot(resid, dist="norm", plot=ax4)
ax4.set_title('')
ax4.get_lines()[0].set(color=COLOR['primary'], markersize=4, alpha=0.7,
                        markeredgecolor='white', markeredgewidth=0.5)
ax4.get_lines()[1].set(color=COLOR['accent'], linewidth=2, linestyle='--')
ax4.text(0.5, -0.18, '(d)', transform=ax4.transAxes, ha='center', va='top', fontsize=10)
```\n
Label subplots only with `(a)(b)(c)(d)`; explain their meanings in the manuscript.

### F. Stacked area plot

```python
fig, ax = plt.subplots()
fig.patch.set_facecolor('white')

ax.stackplot(dates, series_A, series_B,
             colors=[COLOR['primary'], COLOR['secondary']],
             alpha=0.75, edgecolor='none')
ax.plot(dates, series_A, color=COLOR['dark'], linewidth=0.8, alpha=0.5, zorder=2)
ax.plot(dates, total,    color=COLOR['dark'], linewidth=2.0, zorder=3)

# 峰值标记 — 仅当该峰值在论文中被讨论时才加 (见 Part 3)
# 否则不要标
```

### G. Grouped bars (opacity gradient)

```python
width = 0.35
alphas = [0.35, 0.52, 0.66, 0.82, 1.00]

for i in range(n):
    ax.bar(x[i]-width/2, A[i], width, color=COLOR['primary'],   alpha=alphas[i])
    ax.bar(x[i]+width/2, B[i], width, color=COLOR['secondary'], alpha=alphas[i])

# 最新一期高亮描边(可选)
bars[-1][0].set_edgecolor(COLOR['primary'])
bars[-1][0].set_linewidth(2.5)

# 仅标注首尾数值(不要每根都标)
for i in [0, -1]:
    ax.text(x[i], val[i]+offset, f'{val[i]:.0f}',
            ha='center', va='bottom', fontsize=9,
            color=COLOR['primary'], weight='bold')
```

### H. Model comparisons — two implementations; **default to H2 grouped bars**

#### H1. Lines (for model predictions versus an observed curve)

```python
fig, ax = plt.subplots(figsize=(3.5, 2.5))
fig.patch.set_facecolor('white')

ax.plot(x, actual, color=COLOR['primary'], linewidth=1.8,
        marker='o', markersize=3.5, markerfacecolor='white',
        markeredgecolor=COLOR['primary'], markeredgewidth=1.0,
        label='Actual', zorder=5)
ax.plot(x, pred_A, color=COLOR['accent'], linewidth=1.5,
        marker='s', markersize=3, label='Model A', zorder=4)
ax.plot(x, pred_B, color=COLOR['secondary'], linewidth=1.5,
        marker='^', markersize=3, label='Model B', zorder=3)

ax.legend(loc='upper left', fontsize=8)
# 注意: 图例只写模型名, 不要写 'Model A (MAPE=4.8%)' — MAPE 数值留给表格或 caption
```

#### H2. Grouped bars (comparing model metrics, such as MAPE across holdout periods)

> **This chart is particularly easy to overdecorate. Follow the constraints below carefully.**

```python
"""
关键约束(违反则图会变丑):
1. 画布: figsize=(3.5, 2.5), 不要拉成横幅 (10, 5.5)
2. 柱宽: width <= 0.20, 柱细 + 间距大 = 高级感
3. 标注: 绝对值 OR 相对降幅, 二选一, 绝不双标
4. 图例: 默认用图内右上紧凑图例(见下); 仅在严苛条件下才用末柱直接标注
        (条件 = 方法名极短 + 数据右上不空 + 方法顺序与柱高顺序一致)
        详细决策树见 Part 11.4
5. 解释性文字: 'ours mean=5.0' 这类英文说明严禁出现, 由 caption 承担
6. X 标签: 单行简洁 ('2022 H1'), 不要 '2022-Q1\\n2022-Q2' 双行
7. 数值标注: 仅标自家方法那 1 列, 但要 5 列都标全(不能为图例让位而漏标)
"""
import numpy as np

models    = ['Naive', 'SARIMA', 'Hybrid', 'Ours']
periods   = ['2022 H1', '2022 H2', '2023 H1', '2023 H2', '2024 H1']
# mape: shape (n_periods, n_models)
mape      = np.array([
    [12.3, 8.1, 6.2, 4.8],
    [13.7, 9.3, 7.4, 5.9],
    [14.1, 8.9, 6.8, 5.4],
    [11.6, 7.7, 5.8, 4.3],
    [13.0, 8.4, 6.2, 4.7],
])
n_periods, n_models = mape.shape
width = 0.18                                          # 细柱
x = np.arange(n_periods)

bar_colors = [COLOR['light'], COLOR['accent'], COLOR['fitted'], COLOR['deep']]

fig, ax = plt.subplots(figsize=(3.5, 2.5))
fig.patch.set_facecolor('white')

# 用 label 参数让 legend 自动拾取
for i, (model, color) in enumerate(zip(models, bar_colors)):
    offset = (i - (n_models - 1) / 2) * width
    ax.bar(x + offset, mape[:, i], width=width, color=color,
           edgecolor='white', linewidth=0.4, label=model, zorder=2)

# ── 数值标注: 仅自家方法, 全部 n_periods 列都标 ──
ours_idx = n_models - 1
ours_offset = (ours_idx - (n_models - 1) / 2) * width
for i in range(n_periods):
    ax.text(x[i] + ours_offset, mape[i, ours_idx] + 0.15,
            f'{mape[i, ours_idx]:.1f}',
            ha='center', va='bottom', fontsize=7,
            color=COLOR['deep'], weight='bold')

# ── 图例: 图内右上紧凑(关键参数, 否则图例占地推挤数据) ──
ax.legend(loc='upper right', frameon=False, fontsize=7,
          handlelength=0.8, handletextpad=0.3,
          labelspacing=0.25, borderpad=0.2)

ax.set_xticks(x)
ax.set_xticklabels(periods)                            # 单行,不分两行
ax.set_ylabel('MAPE (%)')
ax.set_ylim(0, np.ceil(mape.max() * 1.18))
ax.set_axisbelow(True)
ax.grid(True, axis='y', linestyle='--', linewidth=0.4, alpha=0.25)
ax.grid(False, axis='x')

plt.tight_layout(pad=0.3)
```

**Counterexamples to remember**

| ❌ Avoid | ✓ Use instead |
|---|---|
| Wide `figsize=(14, 5)` | Compact `figsize=(3.5, 2.5)` |
| Thick bars with `width=0.35` | Thin bars with `width=0.18` |
| Space-consuming top legend: `ax.legend(loc='upper center', ncol=4)` | Compact upper-right in-plot legend: `loc='upper right'` + `frameon=False` + compact spacing |
| Labeling a model beside the last bar at the expense of a value label | Compact legend with all n value labels retained |
| Both `4.8` and `-45%` over one bar | Either `4.8` (absolute value) or `-45%` (reduction), not both |
| Gray italic `text='ours mean = 5.0%'` | Remove it and explain it in the caption |
| Two-line x label `'2022-Q1\n2022-Q2'` | Single-line `'2022 H1'` |
| Exact values on every bar | Values only for the proposed method, across all five periods |
| Default legend spacing that crowds out data | `handlelength=0.8`, `handletextpad=0.3`, `labelspacing=0.25`, `borderpad=0.2` |

### I. Heatmap (deep-blue gradient)

```python
from matplotlib.colors import LinearSegmentedColormap
import seaborn as sns

blues = ['#f0f5ff','#c6dbef','#9ecae1','#6baed6',
         '#4292c6','#2171b5','#08519c','#08306b']
cmap = LinearSegmentedColormap.from_list('DeepBlue', blues)

sns.heatmap(pivot, cmap=cmap, annot=False,
            linewidths=1.5, linecolor='white',
            cbar_kws={'shrink': 0.8})
```

### J. STL decomposition (four rows sharing the x axis)

```python
fig, axes = plt.subplots(4, 1, figsize=(9, 9), sharex=True)
fig.patch.set_facecolor('white')

panels = [
    (original,  COLOR['primary'], 1.8, '(a)'),
    (trend,     COLOR['deep'],    2.0, '(b)'),
    (seasonal,  COLOR['fitted'],  1.5, '(c)'),
    (residual,  COLOR['ci'],      1.2, '(d)'),
]
for ax, (data, color, lw, tag) in zip(axes, panels):
    ax.plot(data.index, data.values, color=color, linewidth=lw)
    ax.grid(True, axis='y', alpha=0.18)
    ax.text(0.02, 0.95, tag, transform=ax.transAxes, fontsize=10, va='top')

for ax in axes[2:]:
    ax.axhline(y=0, color=COLOR['dark'], linestyle='--', linewidth=0.8, alpha=0.5)
```

### K. Forest plot (added — clinical/meta-analysis tasks)

Standard presentation of effect sizes and confidence intervals, with optional background bands for groups.

```python
def forest_plot(ax, labels, estimates, ci_low, ci_high,
                colors=None, ref=0.0, xlabel='Effect size',
                xlim=None, group_bands=None):
    """
    labels      : list[str]
    estimates   : list[float]
    ci_low/high : list[float]
    ref         : float — 参考线(无效应=0,OR=1)
    group_bands : list[(start, end, color)] — 行索引区间的背景带
    """
    y = np.arange(len(labels))[::-1]
    if colors is None:
        colors = ['#B64342'] * len(labels)

    # 分组背景带(可选)
    if group_bands:
        for start, end, color in group_bands:
            ax.axhspan(end-0.5, start+0.5, color=color, alpha=0.4, zorder=0)

    # CI 横线 + 中心点
    for yi, est, lo, hi, color in zip(y, estimates, ci_low, ci_high, colors):
        ax.plot([lo, hi], [yi, yi], color=color, lw=1.5, zorder=2)
        ax.plot(est, yi, marker='o', ms=6, color=color, zorder=3,
                markeredgecolor='white', markeredgewidth=1.0)

    # 参考线
    ax.axvline(ref, color='#767676', linestyle='--', linewidth=1.2, alpha=0.8)

    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    if xlabel: ax.set_xlabel(xlabel)
    if xlim:   ax.set_xlim(xlim)
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.tick_params(axis='y', length=0)
```

### L. Z-score deviation heatmap (added — second level of a composite figure)

When panel a already shows absolute composition, panel b should show **deviations**, not repeat absolute values:

```python
import matplotlib as mpl

# heat: DataFrame (cohorts × categories), 值为百分比
z = (heat - heat.mean(axis=0)) / heat.std(axis=0)

im = ax.imshow(z.values, cmap='RdBu_r', aspect='auto',
               vmin=-2.5, vmax=2.5)
cbar = fig.colorbar(im, ax=ax, shrink=0.7)
cbar.set_label('Z-score vs cohort mean')

ax.set_xticks(range(len(z.columns)))
ax.set_xticklabels(z.columns, rotation=30, ha='right')
ax.set_yticks(range(len(z.index)))
ax.set_yticklabels(z.index)
ax.set_frame_on(False)
```

### M. Bubble scatter plot (added — third level of a composite figure)

```python
# x: 主导维度 (例: tumor %)
# y: 功能输出 (例: immune-cell %)
# size: 第三变量 (例: stroma %)
ax.scatter(x, y, s=stroma * scale, c=colors,
           edgecolors='white', linewidth=0.8, alpha=0.9)

# 象限参考线(中位数)
ax.axvline(np.median(x), lw=1.2, ls='--', color='#767676', alpha=0.6)
ax.axhline(np.median(y), lw=1.2, ls='--', color='#767676', alpha=0.6)

# 象限标签(灰色小字, 不抢戏)
ax.text(0.02, 0.95, 'Immune-hot / low tumor', transform=ax.transAxes,
        fontsize=8, color='#767676', va='top')
```

### N. Dark image panel (added — microscopy/fluorescence)

```python
def style_dark_image_ax(ax, facecolor='black'):
    """显微/体渲染图板专用样式"""
    ax.set_facecolor(facecolor)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    return ax

# 使用
fig, ax = plt.subplots(figsize=(5, 5))
style_dark_image_ax(ax)
ax.imshow(img_array)
# 通道叠加: 用 PALETTE_IMAGING 的 cyan / magenta
# scale bar 用白色
```

### O. Hero panel with supporting panels (added — overall layout)

See 5.4.

---

## Part 7: Functional API

Use these functions when generating many figures in batches or reusing plotting code. For individual custom details, prefer the templates in Part 6; move to this section as the workflow scales.

### 7.1 apply_publication_style()

```python
def apply_publication_style(paradigm='B', font_size=None, axes_linewidth=None, use_tex=False):
    """
    一键应用学术 rcParams.
    paradigm: 'A' (Nature) | 'B' (Springer/Elsevier, 默认)
    """
    if paradigm == 'A':
        plt.rcParams['font.family']     = 'sans-serif'
        plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica',
                                            'DejaVu Sans', 'Liberation Sans']
        plt.rcParams['svg.fonttype']    = 'none'
        plt.rcParams['font.size']       = font_size or 16
        plt.rcParams['axes.linewidth']  = axes_linewidth or 2.5
    else:  # paradigm B
        plt.rcParams['font.family']     = 'serif'
        plt.rcParams['font.serif']      = ['Times New Roman', 'DejaVu Serif']
        plt.rcParams['mathtext.fontset']= 'stix'
        plt.rcParams['font.size']       = font_size or 9
        plt.rcParams['axes.labelsize']  = 10
        plt.rcParams['axes.labelweight']= 'bold'
        plt.rcParams['axes.linewidth']  = axes_linewidth or 1.0
        plt.rcParams['figure.figsize']  = (3.5, 2.5)
        plt.rcParams['figure.dpi']      = 600
        plt.rcParams['savefig.dpi']     = 1200

    # 两档共用
    plt.rcParams['axes.spines.top']   = False
    plt.rcParams['axes.spines.right'] = False
    plt.rcParams['legend.frameon']    = False
    plt.rcParams['savefig.bbox']      = 'tight'

    if use_tex:
        plt.rcParams['text.usetex'] = True
```

### 7.2 add_panel_label(ax, label)

```python
def add_panel_label(ax, label, x=-0.06, y=1.02, fontsize=14,
                    color='black', fontweight='bold'):
    """Nature 风格 panel 标签 (a/b/c/d)"""
    ax.text(x, y, label, transform=ax.transAxes,
            fontsize=fontsize, fontweight=fontweight, color=color,
            ha='left', va='bottom')
# 暗底图板用: add_panel_label(ax, 'a', x=0.01, y=0.98, color='white')
```

### 7.3 is_dark(color) — choose text color from the actual background

```python
def is_dark(color, background='white'):
    """比较黑白文字与实际合成底色的对比；True表示白字对比更高。"""
    import numpy as np
    from matplotlib.colors import to_rgba, to_rgb
    rgba = np.asarray(to_rgba(color))
    rgb = rgba[:3] * rgba[3] + np.asarray(to_rgb(background)) * (1 - rgba[3])
    linear = np.where(rgb <= 0.04045, rgb / 12.92,
                      ((rgb + 0.055) / 1.055) ** 2.4)
    luminance = float(linear @ np.array([0.2126, 0.7152, 0.0722]))
    return 1.05 / (luminance + 0.05) > (luminance + 0.05) / 0.05
```

### 7.4 finalize_figure(fig, out_path) — export by style

```python
def finalize_figure(fig, out_path, paradigm='B',
                    formats=None, dpi=None, close=True):
    """
    按范式自动选输出格式与 DPI.
    out_path: 不带扩展名时, 自动按 paradigm 选格式
    """
    import os
    from pathlib import Path

    # 字体及布局由绘图代码确定。这里仅导出，不重排已安排好的共享轴名/图例。

    if formats is None:
        formats = ['svg', 'png'] if paradigm == 'A' else ['png']
    if dpi is None:
        dpi = 1200   # 两档统一 1200 DPI, 满足顶刊高分辨率需求

    base = Path(out_path).with_suffix('')
    os.makedirs(base.parent, exist_ok=True) if base.parent != Path('') else None

    saved = []
    for fmt in formats:
        p = f'{base}.{fmt}'
        kw = {} if fmt == 'svg' else {'dpi': dpi, 'facecolor': 'white'}
        fig.savefig(p, **kw)
        saved.append(p)

    if close:
        plt.close(fig)
    return saved

# 用法
# finalize_figure(fig, './figures/result', paradigm='A')   # → result.svg + result.png
# finalize_figure(fig, './figures/result', paradigm='B')   # → result.png @ 1200 DPI
```

---

## Part 8: Interactive Plotly charts (finance/quantitative tasks)

### 8.1 Colors

```python
PRIMARY   = "#A0403C"   # 深红(主线/盈利)
SECONDARY = "#3D5A80"   # 深蓝(对比线)
NEUTRAL   = "#B8B2A8"   # 暖灰
SUCCESS   = "#5A8A6A"   # 柔和绿(亏损, A 股红涨绿跌)
WARNING   = "#C49A4B"   # 暖金(均值线)
BG_COLOR  = "#FAFAF7"   # 暖白背景
GRID      = "#E8E4DE"
TEXT      = "#2D2A26"
FONT      = "Georgia, 'Times New Roman', serif"
```

### 8.2 General layout

```python
import plotly.graph_objects as go

def get_layout(title="", height=600):
    return dict(
        title=dict(text=title, font=dict(size=18, color=TEXT, family=FONT),
                   x=0.02, xanchor='left'),
        font=dict(family=FONT, color=TEXT),
        paper_bgcolor=BG_COLOR, plot_bgcolor=BG_COLOR,
        height=height,
        margin=dict(l=60, r=40, t=60, b=50),
        legend=dict(bgcolor='rgba(250,250,247,0.95)',
                    bordercolor='#D4CFC7', borderwidth=1),
        xaxis=dict(gridcolor=GRID, gridwidth=1, showgrid=True, zeroline=False),
        yaxis=dict(gridcolor=GRID, gridwidth=1, showgrid=True, zeroline=False),
        hovermode='x unified',
    )
```

### 8.3 Comparing equity curves

```python
def equity_curve(curves: dict, log_scale=True):
    fig = go.Figure()
    colors = [PRIMARY, SECONDARY, NEUTRAL]
    for i, (name, curve) in enumerate(curves.items()):
        ret = (curve.iloc[-1] / curve.iloc[0] - 1) * 100
        color = colors[i % len(colors)]
        fig.add_trace(go.Scatter(
            x=curve.index, y=curve.values, mode='lines',
            name=f'{name} ({ret:+.1f}%)',
            line=dict(color=color, width=3 - i*0.5),
            hovertemplate=f'<b>{name}</b><br>%{{x|%Y-%m-%d}}<br>%{{y:.4f}}<extra></extra>',
        ))
        # 收益率已在图例中给出，不再给每条曲线末端叠加高亮点和重复数值。
    layout = get_layout()
    if log_scale:
        layout['yaxis'].update(type='log', tickformat='.0%',
            tickvals=[1.0,1.25,1.5,2.0,2.5,3.0],
            ticktext=['0%','+25%','+50%','+100%','+150%','+200%'])
    fig.update_layout(**layout)
    return fig
```

### 8.4 Drawdown area plot

```python
def drawdown_chart(curves: dict):
    fig = go.Figure()
    colors = [PRIMARY, SECONDARY]
    for i, (name, curve) in enumerate(curves.items()):
        dd = (curve - curve.cummax()) / curve.cummax()
        color = colors[i % len(colors)]
        fig.add_trace(go.Scatter(
            x=dd.index, y=dd.values, mode='lines', name=name,
            line=dict(color=color, width=1.5), fill='tozeroy',
            fillcolor=f'rgba({int(color[1:3],16)},{int(color[3:5],16)},{int(color[5:7],16)},0.15)',
        ))
    layout = get_layout()
    layout['yaxis']['tickformat'] = '.0%'
    fig.update_layout(**layout)
    return fig
```

### 8.5 Monthly return heatmap

```python
def monthly_heatmap(equity):
    monthly = equity.resample('M').last().pct_change()
    df = monthly.to_frame('ret')
    df['Year'], df['Month'] = df.index.year, df.index.month
    pivot = df.pivot(index='Year', columns='Month', values='ret')
    ytd = [(equity[str(y)].iloc[-1]/equity[str(y)].iloc[0]-1) for y in pivot.index]
    pivot[13] = ytd
    labels = [f'{m}月' for m in range(1,13)] + ['全年']
    text = [[f'{v:.1%}' if pd.notna(v) else '' for v in row]
            for row in pivot.values]
    colorscale = [[0,'#3D6B4F'],[0.35,'#5A8A6A'],[0.45,'#D5E1D8'],
                  [0.5,'#FAFAF7'],[0.55,'#E8D0CC'],[0.65,'#B85450'],[1,'#A0403C']]
    fig = go.Figure(data=go.Heatmap(
        z=pivot.values, x=labels, y=pivot.index.astype(str),
        text=text, texttemplate='%{text}', textfont=dict(size=11, color='black'),
        colorscale=colorscale, zmid=0, zmin=-0.15, zmax=0.15,
        colorbar=dict(tickformat='.0%'),
    ))
    layout = get_layout()
    layout['yaxis']['autorange'] = 'reversed'
    fig.update_layout(**layout)
    return fig
```

### 8.6 Return distribution (separate colors for gains and losses)

```python
def return_distribution(returns, bin_size=0.02):
    profits, losses = returns[returns>0], returns[returns<=0]
    win_rate, mean_ret = len(profits)/len(returns), returns.mean()
    fig = go.Figure()
    fig.add_trace(go.Histogram(x=losses, name=f'Loss ({len(losses)})',
        marker=dict(color='rgba(90,138,106,0.35)',
                    line=dict(color=SUCCESS, width=1)),
        xbins=dict(size=bin_size)))
    fig.add_trace(go.Histogram(x=profits, name=f'Profit ({len(profits)})',
        marker=dict(color='rgba(160,64,60,0.35)',
                    line=dict(color=PRIMARY, width=1)),
        xbins=dict(size=bin_size)))
    fig.add_vline(x=0, line=dict(color=NEUTRAL, width=1.5))
    fig.add_vline(x=mean_ret, line=dict(color=WARNING, width=1.5, dash='dot'))
    fig.add_annotation(
        text=f'<b>N={len(returns)} | WR={win_rate:.1%} | Avg={mean_ret:.2%}</b>',
        xref="paper", yref="paper", x=0.98, y=0.98,
        xanchor='right', yanchor='top', showarrow=False,
        font=dict(size=11, color=TEXT, family=FONT),
        bgcolor='rgba(250,250,247,0.9)', bordercolor=GRID,
        borderwidth=1, borderpad=10)
    layout = get_layout()
    layout['barmode'] = 'relative'
    layout['xaxis']['tickformat'] = '.0%'
    fig.update_layout(**layout)
    return fig
```

### 8.7 Rolling Sharpe ratio

```python
def rolling_sharpe(curves, window=252, rf=0.02):
    fig = go.Figure()
    colors = [PRIMARY, SECONDARY]
    for i, (name, curve) in enumerate(curves.items()):
        r = curve.pct_change().dropna()
        sr = r.rolling(window).apply(
            lambda x: (x.mean()*252-rf)/(x.std()*252**0.5) if x.std()>0 else 0)
        fig.add_trace(go.Scatter(x=sr.index, y=sr.values, mode='lines',
            name=name, line=dict(color=colors[i%2], width=2)))
    for val, label in [(0,'Zero'),(1,'SR=1')]:
        fig.add_hline(y=val, line=dict(color=NEUTRAL, width=1, dash='dash'),
                      annotation_text=label, annotation_position='right')
    fig.update_layout(**get_layout())
    return fig
```

### 8.8 Position signals (candlesticks + shaded regions)

```python
def trade_signals(df, trades, year, asset):
    sub = df[df.index.year == year]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=sub.index, y=sub['close'], mode='lines',
        line=dict(color=PRIMARY, width=1.5)))
    shapes = []
    for t in trades:
        if t.asset != asset or t.entry_date.year != year: continue
        c = PRIMARY if t.return_pct > 0 else SUCCESS
        shapes.append(dict(type='rect', xref='x', yref='paper',
            x0=t.entry_date, x1=t.exit_date, y0=0, y1=1,
            fillcolor=f'rgba({int(c[1:3],16)},{int(c[3:5],16)},{int(c[5:7],16)},0.1)',
            line=dict(width=0), layer='below'))
    layout = get_layout()
    layout['shapes'] = shapes
    fig.update_layout(**layout)
    return fig
```

### 8.9 Plotly tips

1. `<extra></extra>` hides the default trace name in hover text.
2. Georgia gives interactive charts an academic serif style.
3. Use rgba colors to control opacity.
4. On logarithmic axes, map `tickvals`/`ticktext` to percentages manually.

---

## Part 9: Coordinating dimensions (central to Style B)

### Core principle: compact and readable at the final publication size

For simple single plots, start with a small canvas of about (3.5, 2.5) inches. Choose the height and arrangement of dense multi-panel figures according to their contents, starting within a final width of about 7 inches so that reducing a wide figure does not make text illegible.

A tight bounding box can make the actual exported width differ from figsize. The final font size is approximately the original font size × target width ÷ actual exported width. Inspect the figure at publication size before deciding whether to change its arrangement.

### Default configuration for a simple single plot

```
figsize = (3.5, 2.5)    ← Starting point for a simple plot; adjust to the actual layout
font.size = 9
axes.labelsize = 10
legend.fontsize = 8
Main line lw = 1.8,  supporting line lw = 1.2
marker = 3~5,   event markers proportionate to the main line and data points
figure.dpi = 600,  savefig.dpi = 1200
```

### Use larger canvases only in these scenarios

| Scenario | figsize | Font-size override |
|---|---|---|
| Residual diagnostics, 2×2 | (7, 5.5) | font.size=9; check at actual exported width |
| STL decomposition, 4×1 shared x | (5, 7) | font.size=9 |
| Heatmap, at least 8×8 cells | (5, 4) | font.size=9, annot_kws={'size': 7} |
| Interval/forest plot | Start near (3.5, 2.8) for one column, then increase height with row count | font.size=9; reserve a left margin for long names rather than widening automatically with more rows |
| Hero + supporting panels (Style A) | (14, 8) | See Style A in Part 0 |
| Dashboard/slides, not a paper | (8, 5) | M setting below |

Even multi-panel figures should remain compact: arrange panels with `gridspec` rather than indiscriminately increasing figsize.

### M setting (non-paper presentations only)

```python
# ── M 档: 屏幕/PPT 展示专用 ──
plt.rcParams.update({
    'figure.figsize':   (8, 5),
    'font.size':        12,
    'axes.labelsize':   14,
    'axes.labelweight': 'bold',
    'xtick.labelsize':  12,
    'ytick.labelsize':  12,
    'legend.fontsize':  10,
    'figure.dpi':       600,
    'savefig.dpi':      1200,
})
# 主线 lw=2.2, 辅助线 lw=1.5, marker=4~6
```

---

## Part 10: Marker rules

| Role | marker | Size (Style B, small canvas) | Size (Style A, wide canvas) |
|---|---|---|---|
| Main data | `'o'` | 3–5 | 8–10 |
| Comparison series | `'s'` | 3–4 | 7–9 |
| Third series | `'^'` | 4 | 8 |
| Fourth series | `'D'` | 4 | 8 |

> These markers represent observations. Part 3 concerns extra annotation of a few event locations. Do not remove ordinary data points because of the event-annotation rules. For dense continuous curves, markevery may show fewer marker symbols while the underlying line still uses all input coordinates. Do not use it to remove observations from a pure scatter plot.

---

## Part 11: No-overlap requirements (Mandatory Quality Gate)

> **This is a non-negotiable final quality check.**
> **Every figure delivered to the user must first pass an overlap check. This is the skill’s responsibility, not the user’s.**
> **If the user has to point out that two labels overlap, this rule was not followed.**

This section checks layout occlusion involving text, legends, frames, and related elements. Natural overlap between scatter points, crossings of curves, and intersecting confidence bands are data relationships; do not remove them by moving observations, deleting points, or changing intervals.

### 11.1 Eleven overlap types to check

| # | Overlap | Common location | What to check |
|---|---|---|---|
| 1 | Annotation versus data points/lines | Labels beside scatter points | Whether a label lies over a curve |
| 2 | Annotation versus annotation | Crowded groups of value labels | Conflicts between nearby `ax.text()` calls |
| 3 | Legend versus data | A curve enters the legend area | Whether data are dense at `loc='upper left'` |
| 4 | Tick label versus axis title | Long tick text crosses an axis label | Too many digits in y-axis ticks |
| 5 | Tick label versus tick label | Long time labels overlap diagonally | Whether x ticks need `rotation` or a different format |
| 6 | Panel label (a)(b)(c) versus data | A panel label covers a curve | Position in `transform=ax.transAxes` |
| 7 | Dual-axis spines | Right spine overlaps left-axis tick numbers after twinx | `ax2.spines['right'].set_position()` |
| 8 | Legend rows | Large ncol causes wrapping and overlap at the top | Prefer direct labels as a replacement for a top horizontal legend |
| 9 | Colorbar versus panel | A colorbar encroaches on the next panel | `gridspec` `wspace` |
| 10 | Title/caption region | tight_layout leaves clipped edges | Use `bbox_inches='tight'` rather than relying on padding |
| 11 | Annotation arrow versus data | An arrow crosses an important curve | Reposition its start and endpoint |

### 11.2 Checks required before saving each figure

Run the code to produce a preview, then inspect the six items below in the actual figure. For tasks allowing only returned code, inspect the corresponding calls first and leave preview inspection to the executing party. Mental simulation is not actual image inspection.

```
[ ] Step 1. Value labels and annotations — Does the entire text avoid data, frames, and nearby labels? Is there enough room at negative endpoints?
[ ] Step 2. ax.legend() — Is loc in a sparse area? Is a legend needed at all, or would direct labels work?
[ ] Step 3. Tick labels — Is rotation needed? Are there too many digits?
[ ] Step 4. Annotation arrows — Do their start and endpoints cross important data?
[ ] Step 5. Multiple panels — Is gridspec hspace/wspace sufficient? Are panel labels inside the canvas?
[ ] Step 6. Dual axes — Does the right spine created with twinx overlap left-axis ticks?
```

### 11.3 Resolving overlap, from lower to higher cost

For layout collisions, preserve readable final text sizes before allocating whitespace. Natural overlap between observations is not handled this way.

1. **Remove unnecessary content** (preferred):
   - “Is this information necessary? Can the caption carry it?”
   - Example: gray italic `'ours mean = 5.0%'` → remove it.
   - Example: a metric in a legend label, `'Method A (MAPE=4.8)'` → remove the metric.

2. **Reposition**:
   - Move the legend to `loc='upper right'` or use `bbox_to_anchor`.
   - Change an annotation from `va='bottom'` to `va='top'`.

3. **Adjust the layout**:
   - Reserve separate margins for shared axis names, ticks, and legends.
   - Add rows or height within the fixed figure width, or split the figure.
   - Retain enough ticks for reading values; do not automatically shrink fonts as panel counts rise.

4. **Use direct labels**:
   - Label a model beside its last bar instead of using a top legend.
   - Label a series at the line endpoint instead of using a legend.

5. **Do not show everything simultaneously**:
   - Do not label a bar with both its absolute value and reduction; choose one.
   - Do not pile multiple markers onto one point.

6. **Check final text sizes**:
   - If a small font adjustment is needed, check readability at the actual exported width. Start with 7–9 pt ticks, legends, and condition labels for ordinary paper figures.
   - Achieve compactness by removing repetition and managing spacing, not by making text unreadable. Do not arbitrarily change the print width specified by the user.

### 11.4 Choosing a legend (three questions a journal reviewer may ask)

A legend is navigation, not decoration. A poor choice can fail these three tests:

1. **Equivalence**: does every column/group of data serve the same role, or has one column been forced to double as the legend?
2. **Robustness**: would the scheme still work if the data changed slightly, for example if SARIMA exceeded Naive in one period? Or does it depend on an incidental ordering in this dataset?
3. **Visual alignment**: is the label aligned with the visual center of its data element, or must readers infer correspondence from colors and a staircase of heights?

Every option must pass these tests. The following choices are ranked in order of preference:

| # | Option | Conditions | Recipe |
|---|---|---|---|
| 1 (preferred) | **Compact upper-right legend inside the plot** | Blank space at the upper right, often for lower-is-better metrics such as MAPE, loss, or drawdown | `ax.legend(loc='upper right', frameon=False, fontsize=7, handlelength=0.8, handletextpad=0.3, labelspacing=0.25, borderpad=0.2)` |
| 2 | **Legend outside on the right** | No upper-right space in a single plot, or a shared multi-panel legend | `ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left', frameon=False)` |
| 3 | **Shared top legend** | Equivalent multi-panel comparisons sharing one legend | `fig.legend(handles, labels, loc='upper center', ncol=N, frameon=False, bbox_to_anchor=(0.5, 1.02))` |
| 4 (last choice) | **Direct labels on final bars/points** | All three: very short method names (≤1 word), no space at the upper right, and method order matching bar-height order | `ax.text(...)` above the final bar |

> **Direct labels on final bars are fragile**: they may look sophisticated, but work well only when all three conditions hold. Otherwise return to the preferred option.
> **Their main cost**: the last column doubles as a legend, loses equivalence with the other columns, and can force a value label to be omitted.

#### Compact legend parameters (without them, the legend crowds out data)

```python
ax.legend(
    loc='upper right',         # 落在数据稀疏区
    frameon=False,             # 去掉边框
    fontsize=7,                # 比正文字号小一档(范式 B 正文 9, 图例 7~8)
    handlelength=0.8,          # 颜色方块短(默认 2.0 太长)
    handletextpad=0.3,         # 方块和文字距离近(默认 0.8)
    labelspacing=0.25,         # 行间距紧(默认 0.5)
    borderpad=0.2,             # 内边距小(默认 0.4)
)
```

#### Decision steps

```
Before plotting, ask:
1. What does the data distribution look like? → Which corner or edge is empty?
2. Is this one plot or multiple panels?
   ├── One plot → Is the upper right empty?
   │             ├── Yes → Option 1 (compact legend inside, upper right)
   │             └── No  → Option 2 (outside, on the right)
   └── Multiple panels → Should the legend be shared?
                         ├── Yes → Option 3 (shared top legend)
                         └── No  → Option 1 or 2 for each panel

Choose Option 4 only when all four conditions hold:
- Method names have at most one word, such as 'Ours', 'A', 'B', or 'C'.
- There is no upper-right space for a legend.
- Method order matches bar-height order in every group (robust to the data).
- The cost of making the final column serve as the legend is acceptable.
```

### 11.5 Counterexamples: common overdecoration

❌ Absolute value and percentage reduction on the same bar (competing labels).
❌ Both a top horizontal legend and direct bar labels (choose one).
❌ Explanatory English such as “X represents Y” inside the figure (put it in the caption).
❌ Two-line x labels `'2022-Q1\n2022-Q2'` → use `'2022 H1'`.
❌ Metrics in legend text, such as `'Method (MAPE=4.8)'`; if needed, place the value beside the final bar.
❌ Values on every bar; label only the proposed method or the most important column.
❌ An ID beside every scatter point; use interactivity or a table instead.
❌ Four-digit tick labels on both axes; rescale the units (`÷ 1000` and `(thousands)` in the y label).
❌ Direct model names on the final bars at the expense of the proposed method’s value label in the last column (violates equivalence).
❌ Default `ax.legend()` without compact spacing, crowding out data.

### 11.6 Additional checks for complex figures

Use the tools in [Export checks](references/EXPORT_CHECKS.md) to cover shared axis names, legends inside and outside axes, ticks, axis names, and panel text rather than checking only ax.texts. Their results identify candidate locations to inspect. After exporting, view the image to confirm that text also avoids data and frames. Do not add tight_layout at save time to override an existing manual or constrained layout.

---

## Part 12: Final checklist

### Shared checks

- [ ] Style A or B has been selected and is consistent across all figures in the paper/report.
- [ ] The overall figure title is not repeated; month, group, and condition identities are retained.
- [ ] `fig.patch.set_facecolor('white')`, except for dark image panels.
- [ ] Grid only on the y axis, dashed with alpha <0.25 for Style B; usually no grid for Style A.
- [ ] **Check Part 3**: no bullseyes, multiple rings, or halos; event annotations are short and do not cover data.
- [ ] **Check 4.3**: moving averages serve an analytical purpose, not decoration.
- [ ] Axis ranges cover the current data, intervals, and reference values; bar charts keep a zero baseline.
- [ ] Fonts were bound before the chosen layout was completed; shared axis names, legends, and ticks do not overlap; saving does not override the layout.
- [ ] `plt.close()` releases memory.
- [ ] Multi-panel figures pass the redundancy checks in 5.2.
- [ ] **Mandatory: check all 11 overlap types in Part 11; save only after layout elements are free from overlap.**
- [ ] **Mandatory: explanatory English such as `ours mean=X` or `X represents Y` belongs in the caption, not the figure.**
- [ ] **Mandatory: at most one numerical label per data point—absolute value OR reduction, not both.**

### Style A checks

- [ ] The three required rcParams (`font.family`, `font.sans-serif`, `svg.fonttype='none'`) precede all figure creation.
- [ ] **SVG is the primary output**, with a 1200 DPI PNG copy.
- [ ] Panel labels use bold lowercase a/b/c/d at the upper left.
- [ ] Method colors are consistent across panels.
- [ ] Semantic colors are used, with saturation kept restrained.

### Style B checks

- [ ] Default `figsize=(3.5, 2.5)`, unless a larger-canvas scenario in Part 9 applies.
- [ ] `savefig(dpi=1200, facecolor='white')`.
- [ ] English-style fonts are applied, Chinese labels have no missing glyphs, and text is readable at publication size.

---

## Part 13: Quick reference

| Module | Current approach |
|---|---|
| Style and fonts | Arial for Nature style, Times for Springer style; choose for the target layout |
| Output | SVG and 1200 dpi PNG; inspect actual text sizes, missing glyphs, and clipping after saving |
| Event emphasis | Thin lines, short labels, or small single-layer markers as needed |
| Moving averages | Use for analysis, not decorative smoothing |
| Colors | Encode method identity and the comparison; general, finance, and field-specific palettes are available |
| Templates | Time series, model comparisons, intervals, Z-scores, bubbles, and multi-panel figures |
| Multiple panels | Arrange overview, deviation, and relationship information; keep method identities and necessary scales consistent |
| Functions | General helpers such as apply_publication_style and finalize_figure |
| Layout checks | Check occlusion of text, legends, colorbars, panels, and axis names before saving |
| In-figure text | Identification and value reading inside; definitions, conditions, and explanations in captions |
| Numerical labels | Select by reading needs; avoid repeated labels for the same point |
| Plotly finance | Interactive financial chart templates |
| Chinese support | Font coverage and checks of actual exports |
