# 示例与来源

## 机制组合的预测表现与权重

《多种通胀机制约束的时序卷积网络模型改进及其在CPI预测中的应用》，《统计研究》，2026年第2期，表2。[DOI 10.19343/j.cnki.11-1302/c.2026.02.010](https://doi.org/10.19343/j.cnki.11-1302/c.2026.02.010)

9种机制组合、6项预测指标和4项机制权重。格内为论文报告值；蓝色按各列相对表现着色，橙色表示权重，未纳入机制与零权重分别表示。图注解释 λ 下标与机制名称的对应。

查看[代码](../examples/transfer-cn/plot.py)、[数据](../examples/transfer-cn/data.json)和[图注](../examples/transfer-cn/figures/caption.md)。

```bash
python examples/transfer-cn/plot.py --output output/cn --highres
```

## 零误差估计与置信区间

Marc Jourdan, Andrée Delahaye-Duriez, Clémence Réda. An Anytime Algorithm for Good Arm Identification. Journal of Machine Learning Research, 27(19):1–90, 2026, Table 12。[论文页面](https://www.jmlr.org/papers/v27/24-0680.html)

NoA1 实例，预算 T = 150，1,000次运行。8个点估计及16个95% Wilson区间端点按表格精度录入，保留5个零估计对应的非零区间上端。APGAI为原论文提出的方法，以蓝色显示。

查看[代码](../examples/transfer-en/plot.py)、[数据](../examples/transfer-en/data.json)和[图注](../examples/transfer-en/figures/caption.md)。

```bash
python examples/transfer-en/plot.py --output output/en --highres
```

## 原刊曲线与散点复现

以下三图从已发表图形的矢量路径与点标记近似取数，按原轴刻度校准。输入保留路径顺序、坐标尺度和分面条件，可用同一命令复现。

① 陈晓红、肖粲然、刘咏梅，《基于可解释深度学习的碳交易价格驱动因素研究》，《系统工程理论与实践》，2026，46(5)，图6。[DOI 10.12011/SETP2024-0495](https://doi.org/10.12011/SETP2024-0495)。41个事件索引与累计SHAP贡献，虚线对应剪枝位置。

![累计事件贡献](../examples/originals/figures/ORIGINAL-CN047-fig6-timeshap.png)

② An Anytime Algorithm for Good Arm Identification, Journal of Machine Learning Research, 2026, Figure 2。[论文页面](https://www.jmlr.org/papers/v27/24-0680.html)。两种Gaussian实例中的误差路径，共8条曲线、3,400个路径顶点，各面板沿用其原始尺度。

![两种实例的误差路径](../examples/originals/figures/EN016-fig02-anytime-error.png)

③ Simulation-based Calibration of Uncertainty Intervals under Approximate Bayesian Estimation, Journal of Machine Learning Research, 2026, Figure 8。[论文页面](https://www.jmlr.org/papers/v27/24-1139.html)。12个月、3种方法、每月166个域，共5,976点；虚线为名义覆盖率0.50。

![按月份比较覆盖率](../examples/originals/figures/EN017-fig08-domain-coverage.png)

查看[代码](../examples/originals/plot.py)、[运行入口](../examples/originals/render.py)、[数据](../examples/originals/data.json)和[图注](../examples/originals/figures/EN017-fig08-domain-coverage-caption.txt)。

```bash
python examples/originals/render.py --output output/paper-figures --highres
```

## 信用违约模型

《多源数据的Knockoff-Cox整合分析模型及其信用违约预警应用》，《统计研究》，2026年第2期，表4与表5。[DOI 10.19343/j.cnki.11-1302/c.2026.02.009](https://doi.org/10.19343/j.cnki.11-1302/c.2026.02.009)

两种方法分别在D1、D2数据中估计5项变量。矩阵按论文报告值显示13组系数与相对风险，7个缺项用短横线表示，蓝橙色区分系数正负。变量名称按原文定义对应，括号内为相对风险。

![信用违约模型](../examples/credit-risk/figures/preview.png)

查看[代码](../examples/credit-risk/plot.py)、[数据](../examples/credit-risk/data.json)和[图注](../examples/credit-risk/caption.md)。

```bash
python examples/credit-risk/plot.py --output output/credit-risk --highres
```

## 词汇扩张与区间校准

① Extrapolated Markov Chain Oversampling Method for Imbalanced Text Classification, Journal of Machine Learning Research, 2026, Table 7。[论文页面](https://www.jmlr.org/papers/v27/24-0428.html)。4种方法的新增词数量与3项词汇识别指标，共16个报告值。数量和比例分别成面板，方法类别用独立点比较。

![词汇扩张与识别](../examples/research-en/figures/FORWARD-EN015-vocabulary-expansion.png)

② Simulation-based Calibration of Uncertainty Intervals under Approximate Bayesian Estimation, Journal of Machine Learning Research, 2026, Table 4。[论文页面](https://www.jmlr.org/papers/v27/24-1139.html)。3种方法的平均覆盖率与平均区间长度分别成面板，虚线表示0.50的名义覆盖率。模拟设定为150个域、200次模拟、500次重采样，真实方差为2。

![区间校准](../examples/research-en/figures/TRANSFER-EN017-variance-sensitivity.png)

查看[代码](../examples/research-en/plot.py)、[数据](../examples/research-en/data.json)和[图注入口](../examples/research-en/README.md)。

```bash
python examples/research-en/render.py --output output/research-en --highres
```

## 输出文件

机制矩阵与零误差区间示例生成 `.preview.png`、`.svg` 和 `caption.md`，加上 `--highres` 后另存 `.1200dpi.png`。原刊曲线、散点和英文研究示例默认保存180 dpi PNG、SVG与各图图注，`--highres` 另存1200 dpi PNG。信用违约示例默认保存 `preview.png`；启用 `--highres` 时保存1200 dpi `figure.png` 与 `figure.svg`，两种模式均附 `caption.md`。
