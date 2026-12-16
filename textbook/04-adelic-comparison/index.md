---
title: 第四卷 · 阿代尔比较
volume: 4
status: planned
---

# 第四卷 · 阿代尔比较

**Adelic Comparison (AC)**

> [!INFO] 本卷状态
> 共 8 章，均已有初稿（status: draft）。本卷从数域、局部域与乘积公式出发，进入张量与 Hodge 滤过的阿代尔比较。

## 本卷要解决的问题

ATG 的域迹方法把共轭嵌入与单个素数处的整除性放在同一本账上。但许多数论问题需要**同时控制所有素数处**的局部信息。

本卷回答：

> 怎样把“每个位置（实数、复数、各素数）都看起来很简单”的局部描述，合并成一个全局的高度预算，并让它与几何成本对撞？

核心对象包括：

- 数域、局部域、嵌入与完备化；
- 乘积公式与阿代尔环的直觉；
- 算术高度；
- 周期与 Hodge 滤过；
- 张量的阿代尔比较及其证明。

## 章节地图

| 章 | 标题 | 状态 | 主要来源 |
| ---: | --- | --- | --- |
| 1 | [数域与局部域](/04-adelic-comparison/01-number-fields-and-local-fields) | 初稿 | Neukirch；Serre, *Local Fields* |
| 2 | [乘积公式](/04-adelic-comparison/02-product-formula) | 初稿 | 英文导论 Ch. 13；Neukirch |
| 3 | [阿代尔的数学直觉](/04-adelic-comparison/03-adelic-intuition) | 初稿 | Weil, *Basic Number Theory*；AC 论文 |
| 4 | [算术高度](/04-adelic-comparison/04-arithmetic-heights) | 初稿 | Bombieri & Gubler；英文导论 Ch. 13 |
| 5 | [周期与 Hodge 滤过](/04-adelic-comparison/05-periods-and-hodge-filtrations) | 初稿 | Voisin；Kontsevich & Zagier；AC 论文 |
| 6 | [张量的阿代尔比较](/04-adelic-comparison/06-adelic-comparison-for-tensors) | 初稿 | AC 论文 |
| 7 | [核心定理及证明](/04-adelic-comparison/07-core-theorem-and-proof) | 初稿 | AC 论文 |
| 8 | [原始论文精读](/04-adelic-comparison/08-paper-reading) | 初稿 | AC 论文全文 |

## 主要来源

- OpenAI, *Adelic comparison for tensors and Hodge filtrations* (2026-12-11)：
  [论文目录](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026)
- [Family 382 Lean 文档](https://github.com/openai/math/blob/main/lean/docs/382.md)
- [Arithmetic Tensor Geometry Done Right](https://perelmanai.github.io/atg/book.pdf)，Ch. 13：
  高度、乘积公式与阿代尔比较导引
- 经典参考：Neukirch, *Algebraic Number Theory*；Serre, *Local Fields*；
  Weil, *Basic Number Theory*；Bombieri & Gubler, *Heights in Diophantine Geometry*；
  Voisin, *Hodge Theory and Complex Algebraic Geometry*

## 本卷的完成标准

- 对每个局部概念都说明它在有理数 $\mathbb Q$ 上的具体样子；
- 乘积公式与高度都用可直接计算的例子演示；
- 区分“标量乘积公式”“矩阵阿代尔比较”和“一般张量阿代尔比较”；
- Hodge 滤过部分先给直觉与最小例子，再进入比较定理；
- 原论文中的假设、量词和范围逐项列出。
