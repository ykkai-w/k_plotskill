---
name: k-plotskill
description: >-
  Use this skill whenever the user wants to create publication-quality charts, plots, or data visualizations for academic papers, journals, or research reports — using Matplotlib or Plotly. Triggers include any mention of 'academic chart', 'publication figure', 'journal-quality plot', 'Nature figure', 'Science figure', 'matplotlib', 'plotly', forest plot, heatmap, time series visualization, financial charts (equity curves, drawdown, Sharpe ratio), residual diagnostics, S-curve fitting, multi-panel layout, or any request for professional data visualization with a scholarly aesthetic. This skill covers TWO publication paradigms: Nature/Science/Cell (Arial sans-serif + editable SVG) and Springer/Elsevier/Wiley (Times serif + high-DPI PNG). Default to Springer paradigm (small canvas, Times) unless the user explicitly targets Nature-family journals. Use this skill even for casual requests like 'make a chart' or 'visualize this data' — default to academic style unless told otherwise.
---

# k_plotskill — 学术级可视化 Skill

## 绘图原则（优先于下文示例中的默认值）

采用紧凑的学术图风格、蓝橙灰配色和高精度导出。以下原则用于多指标、区间结果和较密集的图；简单任务可直接采用对应模板。

不使用同心圆、三层光晕或靶心式强调。事件位置需要指出时，用一条细线、短标签或单层小标记即可；普通空心散点可以保留，用于表示数据与区分方法。参考论文的图要逐项选择值得学的设计，不因刊物或发表状态照搬整套外观。

1. **先分清比较对象与量。** 多个指标若量纲或含义不同，分别成面板、成图或按列组成数值矩阵，不能把原值放在同一指标轴上比较。方法顺序与视觉编码保持对应。矩阵图可以用各列相对位置辅助着色，但格内仍显示原值，图注写清着色口径，不把各列颜色当作跨指标的绝对大小；不要因版面需要擅自改变计算口径。缺失与零值使用不同表示。
2. **轴范围由图型与数据决定。** 柱图保留零基线；点图、折线和区间图按实际数值、区间端点及有意义的参照值安排范围，并把刻度写清楚。不能机械套用0到max×1.12截掉负值或区间。相同含义的并列面板需要直接比较时保持尺度一致；不同量纲分别定轴。名义覆盖率等判读基准可以画参照线。
3. **区间按原意绘制。** 标准差、标准误、置信区间、预测区间和平均区间长度是不同的量。上下端点需转成不对称误差长度；已报告的区间长度本身作为独立结果展示。只标材料明确提供的区间类型和水平，不从均值补出误差棒。
4. **按最终版面作图。** 未指定版面时，单图先按约3.5英寸宽设计，密集多面板先按约7英寸宽设计；这是工作默认值，不是期刊规定。字号按实际保存的图宽计算，不能画成12英寸后缩进7英寸版面。最终宽度下，刻度与表内文字优先维持7–9pt；通过短标签、减少非必要刻度、共享图例、上下排列或分图解决拥挤，不持续缩字。方法多、指标多且主要任务是逐行比较时，可以改为带原值的数值矩阵；需要读曲线、距离或区间时保留相应图形。识别用编号或符号与全称的对应须能在随图图注或正文查到，不要求两者同时堆在图内。保存后必须查看实际导出图。已清楚的简单图无需另换图型。

   八行区间结果仍可用单栏图，不因行数达到八行就自动加宽；先按方法名称宽度留左边距，按行数安排高度。比较两个方案时同时看实际论文尺寸和相同显示宽度下的字、点、线比例。没有重叠、字号达到下限，只说明可读，不说明画面已经紧凑。

   面板增加时，先在目标图宽下试合适的行列数，再决定是否增加图高或拆图；不要一律增加行数，把原本紧凑的图拉成长条，也不要把刻度、条件标签和图例字号逐级调小。同场景原图对照优先保留面板的排列与顺序，便于逐项查看；改变排列时仍按条件或时间顺序阅读。生成代码时先给文字设定同一组可读字号，再安排数据区。共享轴名和共享图例也占版面，须与外侧刻度分开；不要把supxlabel/supylabel贴在画布边缘后寄希望于保存时自动避让。布局选一种方式：受约束布局让共享文字参与测量，或用subplots_adjust为它们明确留边。已经设置好布局，保存函数就不再无条件调用tight_layout。

5. **图内文字只承担识别和读数。** 轴标签写量名与必要单位，图例写方法，面板写月份或条件的短标。先逐项对照参考图，删掉重复的修饰词、双语括注、完整条件句和已有图例的再次解释；简称、符号须能从图注或正文直接辨认。“累计”“差分”、单位和区间水平等会改变读法的信息不能为求短而丢掉。数据来源、计算定义、较长条件与结果解释放到随图图注，用短句写清即可。“保留符号”“不得截断”“全部保留”等是操作要求，执行即可，不改成另一句解释塞进图中。数值与区间已通过位置表达时，不强制把每个精确值再标一遍；需要区分接近的结果或用户要求读出精确值时才补数值。

   单条事件线或阈值线的位置已能从刻度读出时，默认只画线，把其含义写入图注，不再在线旁重复“剪枝 t = −15”等名称和坐标。方法选择的理由与结果解释放正文。需要区分多条不同事件线、且图注难以逐一对应时，才在图内使用简短标签；不把这项选择扩大为禁止所有图内标注。

   成图后逐项检查轴名、面板名、图例、注释和图注，删掉重复信息与不影响识别、读数的词，直接修改并重新导出查看，不只列待改建议。月份身份已明确时可用01—12；量名和方法不为凑字数随意缩写。参数列已有λ₁—λ₄等明确符号时，列头保留符号，较长的机制名称在图注按下标对应一次，不再加三四行全称。图注只补读者需要的定义、条件、符号含义与来源，通常不写“保留了所有点”“未作平滑”“各面板共享坐标”等执行说明，也不复述一遍可见布局；参照线含义在图例或图注说明一次即可。第一遍输出后仍有冗余，就完成这一遍修订后再交付。
6. **文字排版与数值坐标分开。** 图旁需要精确数值列时，使用独立文字区、独立表格轴或轴相对坐标，并提供简短列名；数据轴范围由数据与比较目的决定，不为安放文字扩出大片空白。柱端标数值时也为整个文字宽度留位置，负值端尤其要检查文字是否穿过边框，不能只给柱端加一点数据坐标偏移。矩阵文字按实际底色选黑或白，不仅凭归一化数值设阈值；浅色单元格用深色文字。图注承接实验条件和图的解释，避免把条件堆成长轴标题。

7. **先定字体，再计算布局。** 中文标签使用已安装且覆盖所用字形的黑体类字体，例如STHeiti、SimHei、Noto Sans CJK SC或Arial Unicode MS。若全局为serif，仅设置font.sans-serif不会让中文生效；为含中文的Text明确指定FontProperties(fname=实际字体路径)，保留其字号和其他样式。在tight_layout、受约束布局或首次draw之前绑定字体，不能先用缺字的字体测量再替换。纯英文、数字与数学文字沿用所选风格，不把所有非ASCII字符一律换成中文字体。导出出现missing glyph警告或方框时，修好后重新计算布局、保存和查看。

8. **代码按实际绘图库执行。** 配色使用有效的颜色字面量或绘图库的颜色转换函数，不用字符串拼接凑色号。为不同观测设置不同误差条颜色时，逐个调用errorbar并传入单一颜色，或用线段集合；不要把颜色列表直接交给含端帽的errorbar。先运行生成预览，再核对字号、中文和遮挡，最后导出高分辨率图。只要求返回代码的任务仍按这些兼容写法编写，不声称已经运行。

数据的完整性指数字和含义可追溯，不要求把每个数字反复印进图。保留原始精度的数据副本；图内标注按比较需要选取。下文模板中的数据和具体尺寸是示例，不能代替当前任务的数据与版面。

连续路径、阶梯变化和组内散布本身就是结果。需要比较完整路径时，不用末端排名代替曲线；需要看组内分布时，不用均值图替代散点。保留输入路径顺序及同一横坐标处的跳变，不擅自平滑或去掉重复横坐标。累计值、单期值、差分和滚动量须在轴标签或图例中分清。

密集散点先保证比较对象都看得见，再求图面清淡。并列方法不因排在第三个或叫baseline就自动降成淡灰；点色与参照线颜色应易区分。颜色配合点形、空心与实心作冗余编码，缩到最终宽度后看稀疏区能否对应方法、密集区是否被某一层盖成深色块。增加描边、换叉号或降低透明度并不必然更清楚，实际变差就保留原方案。图例对应点色、点形与填充方式，比较方法的关键身份不能只靠透明度。连续量坐标不为避重叠而抖动或偏移，也不删观测。密集多面板中，轴名可用常规字重，让数据和图例更醒目；不是所有字都需要加粗。

与原刊图对照时，先核对图中数据、坐标尺度、刻度和分面条件是否一并传入。按给定的线性或对数尺度重画，不因数据跨度大就自动换轴。若研究问题确实需要另一种尺度，另画并说明用途，不把两种尺度的外观差别归为风格改善。

交付前用数据定义核对成图上的量名与单位，百分比的原值和百分号应对应；区间的类型与材料给出的水平写在图内或随图图注中。不要把预测区间、标准误等统一叫置信区间，也不为了核对而强加数值列。密集矩阵的列名优先水平或换行，色条靠近它实际对应的矩阵；不同矩阵分别编码时，让读者能直接认清各自含义。图注随图片交付，承接必要实验条件，避免把它们堆进轴标题。

需要检查密集图在论文里的实际字号，或中文缺字时，参照 [导出检查](references/EXPORT_CHECKS.md)。附带工具只辅助定位问题，查看最终图片后再交付；普通简单图无需增加复杂流程。

延续紧凑、清楚的学术图风格。图内不重复整图标题；月份、组别、工况等面板身份应保留，必要解释由图注与正文承接。

本 skill 包括以下绘图方法:
1. **移除装饰性事件标记**，按需使用简短注释与参照线
2. **双范式骨架**: Nature 档(Arial + SVG) 与 Springer 档(Times + PNG) 并列
3. **多面板信息组织**(主面板 + 概览→偏差→关系)
4. **语义化配色规则、分领域调色板、Forest plot 模板**

---

## Part 0: 期刊范式分流(开工前必做)

**先选范式,再画图。** 两条范式的字体、输出格式、画布逻辑根本不同,不能混。

### 决策树

```
目标期刊是 Nature / Science / Cell / Nat XXX / Sci Adv / NMI ?
├── 是  → 范式 A (Arial 无衬线 + SVG-first)
└── 否  → 目标期刊是 Elsevier / Springer / Wiley / IEEE / 经管类?
         ├── 是      → 范式 B (Times 衬线 + 高 DPI PNG)
         └── 不确定  → 默认范式 B (适用面更广)
```

### 范式 A: Nature 档

| 维度 | 设定 |
|---|---|
| 字体 | Arial / Helvetica (无衬线) |
| 输出主格式 | **SVG**(`svg.fonttype='none'`,文本可编辑) |
| 输出副格式 | PNG @ 1200 DPI |
| 画布 | 横幅为主,宽:高 ≈ 3:1~4:1(对比柱);其他类型按需 |
| 字号基线 | 16(常规)/ 24(大柱图)/ 7~9(双栏密集多面板) |
| 配色 | 语义化(蓝=自家方法、绿=改进、红=baseline) |
| 多面板 | hero panel 主导 + 信息层级递进 |

### 范式 B: Springer/Elsevier 档(默认)

| 维度 | 设定 |
|---|---|
| 字体 | Times New Roman (衬线) |
| 输出主格式 | **PNG @ 1200 DPI** |
| 输出副格式 | PDF(矢量) |
| 画布 | **(3.5, 2.5) 小画布优先** |
| 字号基线 | 9 |
| 配色 | 蓝橙对比(色盲友好) |
| 多面板 | gridspec 紧凑排列 |

### 切勿混用

- ❌ Times + SVG(衬线在 SVG 各编辑器渲染差异大)
- ❌ 一图用 Arial 另一图用 Times(同一论文图风必须统一)
- ❌ Nature 档只导 SVG 不导 PNG 备份(预览/合作者 review 需要)

---

## Part 1: 全局 rcParams

### 范式 A: Nature 档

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

> **`svg.fonttype='none'` 为什么不能省**: 默认值 `'path'` 会把每个字符转成贝塞尔路径,导致文本在 Illustrator/Inkscape 不可选、不可搜、不可重排。设 `'none'` 后文本保留为 SVG `<text>` 节点,字体在渲染时替换。投稿后审稿要求"调整字距/换字号"时,SVG 几秒搞定,PNG 整张作废重画。

### 范式 B: Springer/Elsevier 档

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

### 中文场景(两档通用,画布仍用各自默认)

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

## Part 2: 配色体系

### 2.1 范式 B 通用配色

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

### 2.2 范式 A 语义化配色(新增,Nature 档专用)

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

### 2.3 NMI 柔和族(新增,密集多面板专用)

当一页有 6+ 个方法,需要让整页"读起来像一张图"时,用同族不同明度,而非 6 种饱和色:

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

### 2.4 分领域调色板(新增)

不同领域的论文有不同的视觉惯例,套通用蓝橙在某些领域显业余:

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

### 2.5 暖色金融配色(Plotly 金融场景专用)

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

### 2.6 配色硬规则(两档共用)

1. **同一图主色 ≤ 3 种**,靠明度/透明度拉开层次
2. **对比用蓝 vs 橙**(色盲友好),不用红 vs 绿
3. **普通辅助元素优先灰色系**。参与比较的方法不属于辅助元素，使用灰色时也须与参照线区分，并保持可辨的对比度。剪枝、干预或决策位置是当前比较的重点时，可单独强调。单条线的含义默认写在图注；多条不同事件线难以对应时，才补短标签或图例。
4. **同一方法在同一论文中只能用同一颜色**——绝不能在 panel a 是蓝、panel c 变绿
5. **饱和色克制使用**——通常意味着"真实实验通道"或"被高亮的子组",不是装饰

### 2.7 何时用哪套配色

| 场景 | 用哪套 |
|---|---|
| 默认经管/统计/经济论文 | `COLOR`(2.1) |
| 投 Nature/Science,方法 vs baseline 对比 | `PALETTE_NATURE`(2.2) |
| 投 NMI/ICML/NeurIPS,6+ 方法密集对比 | `PALETTE_NMI_PASTEL`(2.3) |
| 显微/荧光/医学影像 | `PALETTE_IMAGING`(2.4) |
| 材料/物理 schematic | `PALETTE_MATERIAL`(2.4) |
| 临床随访/纵向 | `PALETTE_CLINICAL`(2.4) |
| 基因组/系统生物 | `PALETTE_GENOMICS`(2.4) |
| 量化金融/回测 | 暖色金融(2.5) |

### 2.8 Ablation 透明度编码

消融同一方法的有序变体时，可用单一颜色加透明度或明度阶梯；仅在缩印后每个变体仍清楚时使用。无自然顺序、或曲线彼此重叠时，优先用可辨颜色与线型，不能把低透明度当作普遍默认值：

```python
import numpy as np
color_rgb = (0.215686, 0.458824, 0.729412)   # blue_secondary 的 RGB
alphas = np.linspace(0.2, 1.0, n_variants)
colors = [(*color_rgb, a) for a in alphas]
# alpha=1.0 = 完整方法, alpha=0.2 = 最被消融的变体
```

---

## Part 3: 事件与参照标注

本节只讨论对特定位置的额外强调。折线上的采样点和散点图的观测点是数据，不受事件标注数量限制。

### 3.1 先判断是否需要标注

只标研究实际讨论的干预、阈值、剪枝或转折位置，不自动突出最后一点、最高点或每个交叉点。已有刻度和图例足以读图时，不加额外标记。需要标注时，在细参照线、短标签或单层小点中选够用的一种安排，不层层叠加装饰。

### 3.2 位置与身份

单个事件位置能从坐标刻度读出时，用细虚线即可，含义放在随图图注。

```python
ax.axvline(event_x, color=COLOR['muted'], linewidth=0.8,
           linestyle='--', zorder=1)
# 随图交付，不画到坐标区域内。
caption = f'竖虚线表示{event_label}位置。'
```

若参照线会穿过太多数据，也可用一个与主线大小相称的实心点。多条不同事件线需要就地识别时可用短标签，不遮数据，也不重复刻度已有的数值；图注已说明的位置不再堆一段图内解释。

### 3.3 不采用的装饰

不把同一个坐标画成多层圆圈、独立白环加色芯或半透明光晕，不使用靶心式标记，也不因“只有一个重要点”恢复这种设计。普通空心圆、方块、三角形仍可用于区分数据系列；细描边也可用于分隔相邻数据点。这些单层数据符号与额外叠画的装饰性强调不同。

---

## Part 4: 通用模式

### 4.1 每张图的起手式(范式 B)

```python
fig, ax = plt.subplots(figsize=(3.5, 2.5))
fig.patch.set_facecolor('white')

ax.set_axisbelow(True)
ax.grid(True, axis='y', linestyle='--', linewidth=0.5, alpha=0.25)
ax.grid(False, axis='x')
```

### 4.1' 每张图的起手式(范式 A)

```python
fig, ax = plt.subplots(figsize=(7, 4.5))   # 横幅为主
fig.patch.set_facecolor('white')

# 范式 A 默认无网格 (Nature 习惯)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
```

### 4.2 线宽层级

```
范式 B:
  主数据线        linewidth=1.8~2.2, zorder=3+
  辅助/拟合线     linewidth=1.2~1.5, alpha=0.6, zorder=2
  MA移动平均      linewidth=1.2, linestyle=(0,(6,2)), alpha=0.30~0.65
  参考/阈值线     linewidth=1.0~1.2, linestyle=(0,(5,3)) 或 '-.'
  边界/总量线     linewidth=2.0

范式 A:
  主数据线        linewidth=2.5~3.0
  辅助线          linewidth=1.5~2.0
  参考线          linewidth=1.2, linestyle='--', alpha=0.3
```

### 4.3 MA 线使用警告(新增)

类似红点,**MA 线也容易被滥用**。MA 线的目的是揭示原序列的趋势,不是装饰。

❌ 不要在以下情况加 MA 线:
- 数据本身已经平滑(如 GDP 季度数据)
- MA 线和原线几乎重合(读者得不到额外信息)
- 序列长度 < 30(MA 窗口大于 1/3 序列时,首尾损失太多)
- "图看起来太单薄"——单薄不是加 MA 的理由,是数据本来就这样

✓ 仅当满足:序列有明显高频噪声,且 MA 揭示的低频趋势在论文正文中被讨论。

### 4.4 年份透明度渐变

同图多年数据,越近越实(适合时序对比):

```python
alphas = {2021: 0.25, 2022: 0.43, 2023: 0.58, 2024: 0.77, 2025: 1.00}
for year in years:
    ax.plot(x, y, color=COLOR['primary'], alpha=alphas[year], linewidth=2.2)
```

⚠ 仅在比较"相同结构、不同年份"的曲线时使用。不同方法/不同变量切勿用透明度区分(会和 ablation alpha 冲突)。

### 4.5 交叉点线性插值

两线交叉的精确位置(不依赖离散格点):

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

**注意**: 算出来的交叉点默认不额外强调。正文确实讨论该位置时，按Part 3使用短标签、细线或单层小标记。

### 4.6 预测线无缝衔接

预测从最后一个实际值开始,避免断裂:

```python
forecast_index = pd.DatetimeIndex([last_date]).append(future_index)
forecast_values = pd.concat([
    pd.Series([actual.iloc[-1]], index=[last_date]),
    pd.Series(predicted.values, index=future_index),
])
```

### 4.7 Y轴上限 & 保存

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

## Part 5: 多面板信息层级(新增 — 顶层布局哲学)

先区分两种多面板。**对等分面**用相同量比较月份、数据集、工况或参数设置，面板可以同样大小、使用相同轴名称；差别由简短的月份或条件标签说明。**异类组合图**用不同面板展示互补结果，再考虑概览、偏差、关系等层次，不为凑结构增加无用面板。

对等分面需要跨组直接读差值时使用共同尺度；各实例的观测范围本来不同、主要比较各实例内的方法时，可保留各自轴范围并清楚标刻度。名义水平等判读基准在每个相关面板中重复，外侧轴标题与共享图例则可集中。不要为了“不同科学问题”改变量纲、删掉月份或制造主次。

### 5.1 异类组合图的可选递进结构

| 层级 | 回答的问题 | 典型编码 |
|---|---|---|
| **Overview** | "整体格局是什么?" | 堆叠柱、组成图 |
| **Deviation** | "每组的特异性在哪?" | Z-score 偏差热图(diverging cmap) |
| **Relationship** | "变量之间如何共变?" | 散点 / 气泡图 |

### 5.2 异类组合图的反冗余检查

定稿前自查:

- [ ] panel b **不是** panel a 的另一种视觉表达(同一数据换图形 ≠ 新信息)
- [ ] panel c 增加了 a 和 b 都没有的维度(如相关性、生物学关系)
- [ ] 每个面板有实际用途；同量按条件分面不因轴名称相同就算冗余

### 5.3 常见冗余陷阱

| 陷阱 | 例子 | 修法 |
|---|---|---|
| 绝对 + 绝对 | 堆叠柱(%) + 同样 % 的热图 | 把热图换成 z-score 偏差图 |
| 子集即父集 | 完整堆叠柱 + 仅展示其中一类的排名柱 | 换成两类比例的散点 |
| 双排名 | 两张相关指标的排名柱 | 一张换成散点/气泡 |
| 异图同片 | 饼图 + 堆叠柱(同一份数据) | 合并或一张换成关系图 |

### 5.4 Hero Panel 主导原则

在不同职能的组合图中，可让主要结果占更多版面；对等月份、实验条件或数据集的比较优先使用等大面板，不为装饰强设主图。

- Schematic-led(机制/材料论文): 示意图占 45~60% 高度,小柱图/曲线在下方做支撑
- Asymmetric hero(基因组/系统): 一个圆形/网络图占据多个网格,周围小图答细节
- Clinical triptych(临床): 上行纵向曲线 + 中行 forest + 下行汇总柱(列对齐,行共享图例)

```python
# Hero + 支撑面板示例(范式 A)
import matplotlib.pyplot as plt
fig = plt.figure(figsize=(14, 8))
gs = fig.add_gridspec(3, 4, hspace=0.4, wspace=0.3)

ax_hero    = fig.add_subplot(gs[0:2, 0:3])   # 大: 占左上 2x3
ax_support = [fig.add_subplot(gs[i, 3]) for i in range(3)]   # 右侧三小图
ax_bottom  = fig.add_subplot(gs[2, 0:3])     # 底部跨列汇总
```

### 5.5 共享图例策略

多面板方法相同时优先考虑共享图例，减少重复并留出数据区:

```python
# 一行多图,顶部共享一条图例条
handles, labels = ax_first.get_legend_handles_labels()
fig.legend(handles, labels, loc='upper center',
           ncol=len(labels), frameon=False,
           bbox_to_anchor=(0.5, 1.02))
```

面板需要独立阅读、局部图例不遮挡数据且仍有足够绘图区时，也可分别放紧凑图例；按实际阅读距离与版面选择，不把共享当作硬规定。

---

## Part 6: 图表模板库

### A. 双轴柱线图(范式 B)

左轴柱状图 + 右轴折线,带移动平均和参考线。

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

### B. 多线对比(主线 + 可选 MA)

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

### C. 时序预测(实际 + 拟合 + 预测 + 置信区间)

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

### D. S 型曲线拟合(散点 + 平滑拟合 + 外推)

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

### E. 残差诊断(2×2)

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
```

子图标签只写 `(a)(b)(c)(d)`,具体含义由论文正文说明。

### F. 堆叠面积图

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

### G. 分组柱状图(透明度渐变)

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

### H. 模型对比 — 提供两种实现,**默认用 H2 分组柱图**

#### H1. 折线版(适合"模型预测 vs 真实曲线"的场景)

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

#### H2. 分组柱图版(模型间指标对比,例如多个 holdout 期的 MAPE)

> **这是最容易被画丑的图,严格遵守以下"反过度装饰"规则。**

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

**反例对照(刻在脑子里)**

| ❌ 不要 | ✓ 这样 |
|---|---|
| `figsize=(14, 5)` 横幅 | `figsize=(3.5, 2.5)` 紧凑 |
| `width=0.35` 粗柱 | `width=0.18` 细柱 |
| 顶部水平图例条 `ax.legend(loc='upper center', ncol=4)` 占地大 | 图内右上紧凑图例(`loc='upper right'`+ `frameon=False`+ 紧凑参数) |
| 末柱旁直接标 model name 让位掉 1 个数值标注 | 用紧凑图例,所有 n 列数值标注完整保留 |
| 同一柱头标 `4.8` + `-45%` 双标 | 只标 `4.8`(绝对值)或只标 `-45%`(降幅),二选一 |
| `text='ours mean = 5.0%'` 灰色斜体说明 | 删除,由 caption 承担 |
| X 轴 `'2022-Q1\n2022-Q2'` 双行 | `'2022 H1'` 单行 |
| 每根柱都标精确值 | 只标自家方法那 1 列(但 5 期都要标全) |
| 默认 legend 占地大,推挤数据 | 紧凑参数: `handlelength=0.8`, `handletextpad=0.3`, `labelspacing=0.25`, `borderpad=0.2` |

### I. 热力图(深蓝渐变)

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

### J. STL 分解(4 行共享 x 轴)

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

### K. Forest Plot(新增 — 临床/Meta 分析专用)

效应量 + 置信区间的标准呈现。可加分组背景带。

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

### L. Z-score 偏差热图(新增 — 多面板第二级)

当 panel a 已是绝对组成,panel b 应该展示**偏离**而非重复绝对值:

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

### M. 气泡散点(新增 — 多面板第三级)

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

### N. 暗底图像板(新增 — 显微/荧光)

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

### O. Hero + 支撑面板(新增 — 顶层布局)

参见 5.4。

---

## Part 7: 函数化 API(新增 — 工程化场景)

适合需要批量生成大量图、或在脚本中复用的场景。手写细节优先用 Part 6 模板;成规模时切到本节。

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

### 7.3 is_dark(color) — 按实际底色选文字颜色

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

### 7.4 finalize_figure(fig, out_path) — 双范式分流输出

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

## Part 8: Plotly 交互图(金融/量化场景)

### 8.1 配色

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

### 8.2 通用布局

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

### 8.3 多线净值对比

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

### 8.4 回撤面积图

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

### 8.5 月度收益热力图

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

### 8.6 收益分布(盈亏分色)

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

### 8.7 滚动夏普比率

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

### 8.8 持仓信号(K 线 + 色块)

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

### 8.9 Plotly 技巧

1. `<extra></extra>` 隐藏 hover 默认 trace 名
2. Georgia 衬线字体给交互图学术质感
3. 所有颜色用 rgba 控制透明度
4. 对数坐标手动 `tickvals`/`ticktext` 映射成百分比

---

## Part 9: 尺寸联动体系(范式 B 的核心规范)

### 核心原则: 最终版面上的紧凑与可读

简单单图优先使用约 (3.5, 2.5) 英寸的小画布。密集多面板依内容选择高度和排列，先在最终约7英寸宽度内安排，避免宽幅图缩小后文字难读。

保存使用tight bbox时，实际导出宽度可能与figsize不同。最终字号约等于原字号×目标宽度÷实际导出宽度。缩小到论文尺寸看一次，再决定是否需要改排布。

### 简单单图的默认配置

```
figsize = (3.5, 2.5)    ← 简单单图的起点，按实际版面调整
font.size = 9
axes.labelsize = 10
legend.fontsize = 8
主线 lw = 1.8,  辅助线 lw = 1.2
marker = 3~5,   事件标注大小与当前主线和数据点相称
figure.dpi = 600,  savefig.dpi = 1200
```

### 仅在以下场景使用大画布

| 场景 | figsize | 字号覆写 |
|---|---|---|
| 残差诊断 2×2 四宫格 | (7, 5.5) | font.size=9，按最终导出宽度检查 |
| STL 分解 4×1 共享 x 轴 | (5, 7) | font.size=9 |
| 热力图 (≥ 8×8 格子) | (5, 4) | font.size=9, annot_kws={'size': 7} |
| 区间图 / Forest plot | 单栏先按约(3.5, 2.8)，再按行数增加高度 | font.size=9；长名称先留左边距，不按行数自动加宽 |
| 多面板 hero + 支撑(范式 A) | (14, 8) | 见 Part 0 范式 A |
| 仪表板/PPT(非论文) | (8, 5) | M 档(下方) |

注意: 即使是多面板图,也应尽量保持紧凑思维——用 `gridspec` 排列,而不是无脑放大 figsize。

### M 档参考(仅限非论文展示场景)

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

## Part 10: Marker 规则

| 角色 | marker | size(范式 B 小画布) | size(范式 A 横幅) |
|---|---|---|---|
| 主数据 | `'o'` | 3~5 | 8~10 |
| 对比系列 | `'s'` | 3~4 | 7~9 |
| 第三系列 | `'^'` | 4 | 8 |
| 第四系列 | `'D'` | 4 | 8 |

> 注: 这里的marker表示观测点；Part 3讨论的是对少数事件位置的额外说明。普通数据点不因事件标注规则而删掉。密集连续曲线可用markevery稀疏显示点符号，但底层折线仍使用全部输入坐标；纯散点图不以此抽掉观测。

---

## Part 11: 无重叠硬规则(Mandatory Quality Gate)

> **这是不可商量的最终质量门槛。**
> **任何提交给用户的图,必须先完成无重叠自检——这是 skill 的责任,不是用户的责任。**
> **如果用户需要指出"两个标签重叠了",说明本规则没有被执行。**

本节检查文字、图例、边框等排版遮挡。散点的天然重叠、曲线交叉和置信带相交是数据关系，不通过移动观测、删点或篡改区间消除。

### 11.1 必须排查的 11 类重叠

| # | 重叠类型 | 高频出现位置 | 检查重点 |
|---|---|---|---|
| 1 | 文字标注 vs 数据点/线 | 散点旁的标签 | 标签是否压在曲线上 |
| 2 | 文字标注 vs 文字标注 | 多组数值标注挤在一起 | 邻近 `ax.text()` 调用是否冲突 |
| 3 | 图例 vs 数据 | 折线进入图例区域 | `loc='upper left'` 处数据是否密集 |
| 4 | tick label vs 轴标题 | 长 tick 文字穿过 axis label | y 轴 tick 数字位数过多 |
| 5 | tick label 之间 | 时间轴文字过长被斜切 | X 轴 tick 是否需要 `rotation` 或更换格式 |
| 6 | 子图标签 (a)(b)(c) vs 数据 | 标签压在曲线上 | `transform=ax.transAxes` 的位置选取 |
| 7 | 双轴 spine 之间 | twinx 后右轴和左轴刻度数字重叠 | `ax2.spines['right'].set_position()` |
| 8 | 图例条之间 | 顶部 ncol 太大造成图例换行覆盖 | 顶部水平图例首选直接标签替代 |
| 9 | colorbar vs 子图 | colorbar 蹭到下个 panel | `gridspec` 的 `wspace` |
| 10 | 标题/caption 区域 | tight_layout 不够,边缘被裁 | 用 `bbox_inches='tight'` 而非依赖 pad |
| 11 | annotation arrow vs 数据 | 箭头穿过其他重要曲线 | 起止点重新选 |

### 11.2 每张图保存前必跑的自检流程

先运行得到预览，再在实际成图中检查下面6项。仅允许返回代码的任务，可先核对相应调用，交给执行方完成预览检查，不能把心算当作实际看图。

```
[ ] 步 1. 数值标签与注释 — 完整文字是否避开数据、轴框与邻近标签，负值端是否有足够留白?
[ ] 步 2. ax.legend() — loc 落在数据稀疏区?或者根本不需要 legend(改用直接标签)?
[ ] 步 3. tick label — 是否需要 rotation? 数字位数是否过多?
[ ] 步 4. annotation arrows — 起止点是否穿过其他重要数据?
[ ] 步 5. 多面板 — gridspec hspace/wspace 是否充足?子图标签是否在画布内?
[ ] 步 6. 双轴 — twinx 后右轴 spine 是否压住左轴 ticks?
```

### 11.3 处理重叠的优先级(代价从低到高)

遇到排版遮挡时，先保住最终字号，再安排留白。数据点的天然重叠不按此处理。

1. **删除**(最优解):
   - "这条信息真有必要吗?能否由 caption 承担?"
   - 例: `'ours mean = 5.0%'` 灰色斜体 → 直接删除
   - 例: 图例文字带 metric `'Method A (MAPE=4.8)'` → 删 metric 部分

2. **重定位**:
   - 图例换 `loc='upper right'` 或用 `bbox_to_anchor`
   - 标注从 `va='bottom'` 改 `va='top'`

3. **调整版面**:
   - 给共享轴名、刻度和图例分别留出边距
   - 在既定图宽下增加行数或高度，或将内容分图
   - 只保留足够读数的刻度，不随面板增加而自动缩字

4. **改用直接标签**:
   - 末柱旁标 model name → 替代顶部图例条
   - 折线末端标系列名 → 替代 legend

5. **放弃同时显示**:
   - 同一柱不双标(绝对值 + 降幅,选一个)
   - 同一点不堆多种标记

6. **检查最终字号**:
   - 需要微调字号时，按实际导出宽度确认仍清楚；普通论文图的刻度、图例与条件标签先按7–9pt安排
   - 紧凑靠减少重复和安排间距，不靠让文字难读。用户指定的印刷宽度不随意改变

### 11.4 图例选择决策树(顶刊审稿人三问)

图例不是装饰,是图的导航。选错了,审稿人会用三个问题挑出来:

1. **等价性**: 每一列/每一组数据是否承担同样的角色? 还是某一列被迫兼任"图例载体",失去等价性?
2. **稳健性**: 如果数据分布稍变(例如某次 SARIMA 高于 Naive),图例方案是否还成立? 还是只对当前这组数据的偶然顺序有效?
3. **视觉重心**: 图例标签是否在它对应的数据元素的"视觉中心线"上? 还是靠颜色和高度阶梯让读者脑补对应?

任何方案都必须扛住这三问。下面是按推荐度排序的图例方案:

| # | 方案 | 适用条件 | 配方 |
|---|---|---|---|
| 1(首选) | **图内右上紧凑图例** | 数据右上有空白(常见于 MAPE / loss / drawdown 等"越好越低"的指标) | `ax.legend(loc='upper right', frameon=False, fontsize=7, handlelength=0.8, handletextpad=0.3, labelspacing=0.25, borderpad=0.2)` |
| 2 | **图外右侧图例** | 单图右上不空,或多面板共享 | `ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left', frameon=False)` |
| 3 | **顶部共享图例条** | 多面板等价对比,共享一条图例 | `fig.legend(handles, labels, loc='upper center', ncol=N, frameon=False, bbox_to_anchor=(0.5, 1.02))` |
| 4(末选) | **末柱/末点直接标注** | 同时满足: 方法名极短(≤ 1 词) + 数据右上不空 + 方法顺序与柱高顺序一致 | 末柱头上方 `ax.text(...)` |

> **末柱直接标注是脆弱方案**: 看起来"高级",但只在三个条件都成立时好用。条件不全时就回到首选。
> **它最大的代价**: 末列承担"图例载体"职责,失去与其他列的等价性,数值标注会被迫漏标一格。

#### 紧凑图例的关键参数(无之则图例占地推挤数据)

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

#### 决策时的步骤

```
开图前先问:
1. 我的数据分布像什么? → 哪个角落/边缘是空的?
2. 这是单图还是多面板?
   ├── 单图 → 看右上是否空
   │       ├── 空 → 方案 1(图内右上紧凑图例)
   │       └── 不空 → 方案 2(图外右侧)
   └── 多面板 → 看是否需要共享
           ├── 共享 → 方案 3(顶部共享条)
           └── 各自独立 → 每个 panel 用方案 1 或 2

仅当所有四个条件成立才选方案 4:
- 方法名 ≤ 1 词(如 'Ours' 行, 'A' 'B' 'C')
- 数据右上不空(没法塞图例)
- 方法顺序在所有柱组中都与柱高顺序一致(数据稳健)
- 末列承担图例载体的代价可接受
```

### 11.5 反例库:常见过度装饰

❌ 同一柱子既标绝对值又标百分比降幅(双标 = 视觉竞争)
❌ 顶部水平图例条 + 柱旁直接标签(二选一,不要同时)
❌ "X 表示 Y" 类英文说明性文字(交给 caption,不要进图)
❌ X 轴双行标签 `'2022-Q1\n2022-Q2'` → 合并为 `'2022 H1'`
❌ legend 文字带指标 `'Method (MAPE=4.8)'` — 真有需要,在末柱旁标即可
❌ 每根柱都标数值 — 只标自家方法或最关键的那一列
❌ 在散点图每个点旁都标 ID — 改用交互或表格
❌ 双轴 ticks 都用 4 位数 → 单位换算把数量级降下来(`÷ 1000` + ylabel 加 `(thousands)`)
❌ 末柱直接标注 model name + 末列漏标自家方法数值(违反等价性)
❌ 默认 `ax.legend()` 不调紧凑参数(占地大,推挤数据)

### 11.6 复杂图的辅助检查

使用[导出检查](references/EXPORT_CHECKS.md)中的工具，覆盖共享轴名、轴内外图例、刻度、轴名和面板文字，而不是只查看ax.texts。其结果是需要核看的候选位置；导出后实际查看图片，确认文字与数据、边框之间也没有遮挡。保存阶段不另加tight_layout来覆盖已有的手动或受约束布局。

---

## Part 12: 终结 Checklist

### 共用项

- [ ] 已选定范式(A 或 B),整篇论文/报告所有图统一
- [ ] 不重复整图标题；月份、组别和工况等面板身份清楚保留
- [ ] `fig.patch.set_facecolor('white')`(暗底图板除外)
- [ ] 网格仅 y 轴, alpha < 0.25, dashed(范式 B);范式 A 通常无网格
- [ ] **检查 Part 3**: 无靶心式、多层圆环或光晕；事件标注简短且不遮数据
- [ ] **检查 4.3**: MA 线非装饰性使用
- [ ] 轴范围覆盖当前数据、区间和参照值，柱图保留零基线
- [ ] 字体绑定后完成所选布局；共享轴名、图例与刻度互不遮挡，保存不重新覆盖布局
- [ ] `plt.close()` 释放内存
- [ ] 多面板: 检查 5.2 反冗余清单
- [ ] **【强制】检查 Part 11 全部 11 类重叠 — 无任何元素重叠才能保存**
- [ ] **【强制】图内无解释性英文说明文字(`ours mean=X`、`X represents Y` 等),全部交给 caption**
- [ ] **【强制】同一数据点最多一种数值标注(绝对值 OR 降幅,不双标)**

### 范式 A 特有

- [ ] 强制三行 rcParams(`font.family`, `font.sans-serif`, `svg.fonttype='none'`)在所有 figure 创建之前
- [ ] **保存为 SVG 主格式**, PNG 1200 DPI 副本
- [ ] panel 标签使用小写粗体 a/b/c/d,左上角
- [ ] 同一方法跨 panel 颜色一致
- [ ] 使用语义化配色,饱和色克制

### 范式 B 特有

- [ ] `figsize=(3.5, 2.5)` 默认(除非命中 Part 9 的大画布场景)
- [ ] `savefig(dpi=1200, facecolor='white')`
- [ ] 英文风格字体生效，中文标签无缺字，最终版面下字号可读

---

## Part 13: 绘图方法速查

| 模块 | 当前方法 |
|---|---|
| 范式与字体 | Nature 档采用 Arial，Springer 档采用 Times；按目标版面选择 |
| 输出 | SVG 与1200 dpi PNG，保存后检查实际字号、缺字和裁切 |
| 事件强调 | 按需使用细线、短标签或单层小标记 |
| MA 线 | 按分析用途使用，避免装饰性平滑 |
| 配色 | 按方法身份与比较目的编码，提供通用、金融和分领域调色板 |
| 模板 | 时间序列、模型比较、区间、Z-score、气泡与多面板等实现 |
| 多面板 | 按概览、偏差与关系安排信息，统一方法身份和必要尺度 |
| 函数 | apply_publication_style、finalize_figure 等通用入口 |
| 排版检查 | 文字、图例、色条、面板和轴名的遮挡排查与保存前自检 |
| 图内文字 | 识别与读数放图内，定义、条件与解释放图注 |
| 数值标注 | 根据读数需要选取，避免同一数据点重复标注 |
| Plotly 金融 | 交互式金融图模板 |
| 中文支持 | 字体覆盖与实际导出检查 |
