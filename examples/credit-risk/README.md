# 信用违约模型

比较两种Knockoff-Cox方法在D1、D2中的变量选择与估计。每格给出系数及相对风险，蓝橙色区分系数正负，缺项用短横线表示。

![信用违约模型估计](figures/preview.png)

[图注](caption.md)　[数据](data.json)　[代码](plot.py)

```sh
python examples/credit-risk/plot.py --output output/credit-risk
python examples/credit-risk/plot.py --output output/credit-risk-print --highres
```

来源为《多源数据的Knockoff-Cox整合分析模型及其信用违约预警应用》，《统计研究》2026年表4、表5。[论文](https://doi.org/10.19343/j.cnki.11-1302/c.2026.02.009)。
