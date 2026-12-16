---
title: 第三卷 · 算术张量几何
volume: 3
status: planned
---

# 第三卷 · 算术张量几何

**Arithmetic Tensor Geometry (ATG)**

> [!INFO] 本卷状态
> 共 9 章，均已有初稿（status: draft）。本卷把第二卷的欧氏几何与整除、赋值、$p$-adic 结构结合起来；数学内容较新，阅读时必须逐条核对原文。

## 本卷要解决的问题

第二卷的几何测量假设张量是精确的。实际研究预印本里的张量往往伴随两类误差：

1. **数值误差**：Frobenius 范数很小的扰动；
2. **整除误差**：在若干二进制位/素因子处可整除的扰动。

本卷的主线是：**这两类误差同时出现时，什么条件下仍然挡不住几何下界？**

核心对象包括：

- 素数、整除性、赋值与 $p$-adic 绝对值；
- 欧氏误差与算术误差；
- 双重误差分解与双误差定理；
- 算术张量成本、算术逼近、模比较；
- 切片秩等算术下界与证明结构。

## 章节地图

| 章 | 标题 | 状态 | 主要来源 |
| ---: | --- | --- | --- |
| 1 | [从欧氏几何到算术几何](/03-arithmetic-tensor-geometry/01-from-euclidean-to-arithmetic) | 初稿 | 英文导论 Ch. 8、Ch. 10；ATG 论文 |
| 2 | [素数、整除性与赋值](/03-arithmetic-tensor-geometry/02-primes-divisibility-valuations) | 初稿 | Neukirch；Gouvêa；ATG 论文 |
| 3 | [p-adic 数与超度量](/03-arithmetic-tensor-geometry/03-p-adic-numbers-ultrametric) | 初稿 | Gouvêa；Serre |
| 4 | [欧氏误差与算术误差](/03-arithmetic-tensor-geometry/04-euclidean-and-arithmetic-errors) | 初稿 | 英文导论 Ch. 8；ATG 论文 |
| 5 | [双重误差框架](/03-arithmetic-tensor-geometry/05-two-error-framework) | 初稿 | 英文导论 Ch. 8–9；ATG 论文 |
| 6 | [算术张量成本](/03-arithmetic-tensor-geometry/06-arithmetic-tensor-cost) | 初稿 | ATG 论文 |
| 7 | [算术逼近](/03-arithmetic-tensor-geometry/07-arithmetic-approximation) | 初稿 | ATG 论文；英文导论 Ch. 10–11 |
| 8 | [核心定理及证明](/03-arithmetic-tensor-geometry/08-core-theorem-and-proof) | 初稿 | ATG 论文 |
| 9 | [原始论文精读](/03-arithmetic-tensor-geometry/09-paper-reading) | 初稿 | ATG 论文全文 |

## 主要来源

- OpenAI, *Arithmetic tensor geometry* (2026-12-11)：
  [论文目录](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)
- [Family 382 Lean 文档](https://github.com/openai/math/blob/main/lean/docs/382.md)
- [Arithmetic Tensor Geometry Done Right](https://perelmanai.github.io/atg/book.pdf)，Ch. 8–13：
  本科生友好的双误差、域迹与高度导论
- [OAI Math Revised](https://mathcommunity.github.io/oai-math-revised/)：社区修订与勘误（许可待核）
- 基础数论：Neukirch, *Algebraic Number Theory*；Gouvêa, *p-adic Numbers: An Introduction*

> [!WARNING] 研究状态
> ATG 主稿与相关论文的结果被 OpenAI 官方标记为研究预印本，部分陈述有 Lean 形式化。写作时必须区分“原论文定理”“英文导论中的教学性简化”“社区修订”与“本教材补充的推导”；不能把 Lean 文档的覆盖范围自动扩大到整篇论文。

## 本卷的完成标准

- 先讲清为什么需要两种误差，再给出精确定义；
- 所有分析不等式都在明确台数、量词和参数下写出；
- 至少有一个数值实验展示“分母误差”如何影响下界，并注明它不是证明；
- 对模比较、切片秩等核心内容，给出证明结构与关键代入步骤；
- 原论文对照表逐条登记定理号、版本与核对状态。
