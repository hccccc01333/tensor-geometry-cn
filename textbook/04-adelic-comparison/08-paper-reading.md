---
title: "第 8 章 原始论文精读"
volume: 4
chapter: 8
status: draft
sources:
  - "OpenAI, *Adelic comparison for tensors and Hodge filtrations*（2026-12-11）"
  - "*Arithmetic Tensor Geometry Done Right*"
  - "Family 382，`lean/docs/382.md`"
verifiedAgainst: []
---

# 第 8 章 原始论文精读

## 01 数学直觉

AC 论文 218 页，包含张量阿代尔比较与 Hodge 滤过两个大块。精读时应先抓张量部分的主定理，再把 Hodge 滤过看作“同一对嵌入同时控制有限测试”的结构性推广；不要一开始就被技术细节淹没。

## 02 可视化理解

论文分两个 Part：Part I（Adelic comparison and transport energy，§A–C）的 §A 给出张量阿代尔比较、乘积不等式、谱比较与高度估计，主定理在 §A 的 Theorem A.1；Part II（Finite measurements of Hodge filtrations，§D–H）构造 Hodge 滤过的有限测量，§H（Arithmetic transport）给出跨嵌入的算术转移，Theorem H.1 位于 §H，§H1 是 “Comparison on two sets of embeddings”，§H10 是 “Simultaneous choice of embeddings and phases”。

## 03 严格数学定义

关键对象：数域 K、位置 v 与权重 n_v、局部范数 F_v、全局高度 h、局部测量 P_v、全局测量 H、λ、Hodge 滤过 $F^\bullet$、编码的归一化平方位移。

## 04 逐步数学推导

**阅读步骤**：
1. 读摘要与引言，写出三条要证明的不等式（局部上界、全局期望、Hodge 同时比较）。
2. 回到 Ch.4–7 准备乘积公式、高度与 Tate/adelic 基础；对照英文导论 Ch.13。
3. 在 §A 先只看标量与矩阵例子，确认 Smith 标准形原型的每一步。
4. 再看一般张量的局部函数构造与主定理的假设、量词（尤其是“同一个 H 对所有 T、λ”）。
5. 最后读 Part II（§D–H），重点看 §H 的 Theorem H.1 与 §H10（同时选择嵌入与相位）；证明细节可先跳过。

## 05 可执行实验

**阅读实验**：制作 AC 定理依赖图，标注每步是已核读、论文声明还是待核；与 ATG 的域迹章节（第三卷 Ch. 11）比较，同一几何下界分别在何处进入。

## 06 形式化证明

Family 382 的 Lean 文档列出 AC 及相关论文，覆盖的具体定理需查最新版本；本教材在核对前仅作论文声明。

## 07 例题与习题

1. 写下 AC 两条核心不等式的量词，并说明“同一个 H”为什么重要。
2. Hodge 部分为什么要固定一组有限测试？若测试数量变化会怎样？

::: details 参考提示
1. 对每个 λ>0 与每个非零 T；同一个 H 使我们可以跨张量比较，并用于张量幂/同时比较；若 H 依赖 T，后续乘积和直和论证失去一致性。
2. “同一对嵌入服务有限列表”是结论；列表变大可能使选择依赖列表，需要额外检查一致性，具体假设见 §H1（待核）。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| AC 论文 | OpenAI, *Adelic comparison for tensors and Hodge filtrations*（2026-12-11） | 218 页；字母章节与定理编号待逐页核对 | 论文声明 |
| 配套本科导论 | *Arithmetic Tensor Geometry Done Right* | Ch. 13, pp. 76–83 | 已核（PDF 2026-12-15） |
| Lean 文档 | Family 382，`lean/docs/382.md` | 覆盖范围待核 | 待核 |
