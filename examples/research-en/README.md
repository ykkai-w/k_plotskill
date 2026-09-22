# 词汇扩张与区间校准

## 词汇扩张

新增词数量与词汇识别质量使用两个面板，共享方法顺序。比例指标用点形与颜色区分，类别之间不连成路径。

![Vocabulary expansion](figures/FORWARD-EN015-vocabulary-expansion.png)

[图注](figures/FORWARD-EN015-vocabulary-expansion-caption.md)　[论文与表7](https://www.jmlr.org/papers/v27/24-0428.html)

## 区间校准

覆盖率与平均区间长度并列呈现，50%名义覆盖水平用细虚线表示。三种方法共用行标签，接近的估计值用简短数字标出。

![Interval calibration](figures/TRANSFER-EN017-variance-sensitivity.png)

[图注](figures/TRANSFER-EN017-variance-sensitivity-caption.md)　[论文与表4](https://www.jmlr.org/papers/v27/24-1139.html)

## 重画

```sh
python examples/research-en/render.py --output output/research-en
python examples/research-en/render.py --output output/research-en-print --highres
```

[数据](data.json)　[绘图代码](plot.py)
