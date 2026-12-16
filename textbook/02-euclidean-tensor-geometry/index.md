---
title: 第二卷 · 欧氏张量几何
volume: 2
status: planned
---

# 第二卷 · 欧氏张量几何

**Euclidean Tensor Geometry (ETG)**

> [!INFO] 本卷状态
> 共 9 章，均已有初稿（status: draft）；核心来源仍在逐项核对，本卷的“共享指标几何价格”与“兼容平面测量”是第三至五卷的共同基础。

## 本卷要解决的问题

张量渐近谱给出的是代数不变量；本卷要问：

> 当若干站点被放到平面上时，共享一个标签的代价为什么由欧氏几何——具体地，由凸包的平均宽度/半周长——决定？

核心对象包括：

- 几何距离、信息成本与共享指标；
- 凸包、投影宽度、平均宽度与周长；
- 几何谱泛函、兼容平面测量及其凸性；
- 共享标签的几何价格、张量网络与最优化。

> [!WARNING] 研究声明与教材关系
> 第二卷的直接研究对象是 OpenAI 于 2026-11-24 公开的 *Euclidean geometry in the asymptotic spectrum of tensors* 及其同族论文。该理论在预印本中被提出并配有 Lean 形式化；本教材会区分“论文定义”“论文声明”“Lean 覆盖范围”和“本教材补充解释”，不把预印本结论当作已由学界充分审查的公理。

## 章节地图

| 章 | 标题 | 状态 | 主要来源 |
| ---: | --- | --- | --- |
| 1 | [从张量渐近谱到几何空间](/02-euclidean-tensor-geometry/01-from-spectrum-to-geometry) | 初稿 | ETG 论文；英文导论 Ch. 5–6 |
| 2 | [几何距离与信息成本](/02-euclidean-tensor-geometry/02-distance-and-information-cost) | 初稿 | ETG 论文；英文导论 Ch. 6 |
| 3 | [凸包与平均宽度](/02-euclidean-tensor-geometry/03-convex-hulls-and-mean-width) | 初稿 | 经典凸几何；英文导论 Ch. 4 |
| 4 | [共享指标的几何价格](/02-euclidean-tensor-geometry/04-geometric-price-of-shared-indices) | 初稿 | 英文导论 Ch. 6；ETG 论文 |
| 5 | [张量网络与几何结构](/02-euclidean-tensor-geometry/05-tensor-networks-and-geometry) | 初稿 | ETG 论文；交互教材 |
| 6 | [几何谱泛函](/02-euclidean-tensor-geometry/06-geometric-spectral-functionals) | 初稿 | ETG 论文；英文导论 Ch. 6–7 |
| 7 | [几何下界与最优化](/02-euclidean-tensor-geometry/07-lower-bounds-and-optimization) | 初稿 | 英文导论 Ch. 7；ETG 论文 |
| 8 | [核心定理及证明](/02-euclidean-tensor-geometry/08-core-theorem-and-proof) | 初稿 | ETG 论文 |
| 9 | [原始论文精读](/02-euclidean-tensor-geometry/09-paper-reading) | 初稿 | ETG 论文全文 |

## 主要来源

- OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (2026-11-24)：
  [论文目录](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026)
- [Family 379 Lean 文档](https://github.com/openai/math/blob/main/lean/docs/379.md)
- [Arithmetic Tensor Geometry Done Right](https://perelmanai.github.io/atg/book.pdf)，Ch. 1–7（以几何为重点的本科导论）
- [日英张量几何交互教材](https://unaoya.github.io/tensor-geometry/)（教学顺序与交互设计参考，许可待核）
- 经典凸几何：Schneider, *Convex Bodies*；Burago 等, *A Course in Metric Geometry*（版本待核）

## 本卷的完成标准

- 给出 ETG 核心对象的严格定义与几何直觉；
- 把共享标签的几何成本从直观推到可计算，并写出每一步假设；
- 对“兼容平面测量”等引用的存在性结果，明确哪些是原论文证明、哪些是本书补充；
- 至少有一个可拖动的交互实验展示半周长成本与共享指标价格；
- 所有研究性定理附版本、定理编号与核对状态。
