---
title: "第 11 章 Beal 猜想"
volume: 6
chapter: 11
status: draft
sources:
  - "OpenAI, *Beal's conjecture and primes of order three*（2026-12-14）"
  - "Family 385，`lean/docs/385.md`"
verifiedAgainst: []
---

# 第 11 章 Beal 猜想

## 01 数学直觉

Beal 猜想：若正整数 x,y,z 满足 $x^i+y^j=z^k$ 且 i,j,k≥3，则 x,y,z 必有公共素因子。等指数情形就是 Fermat 大定理；论文声称证明 Beal 猜想，并给出 FLT 的新证明以及 Nagell–Ljunggren 方程与带符号 Catalan 方程的结果。

## 02 可视化理解

把反例写成 primitive sum $x^i+y^j-z^k=0$；三个幂在素因子层面高度正则（r-full），几何/高度下界逼它们不可能互素。

## 03 严格数学定义

**Beal 猜想**：$x,y,z\in\mathbb Z_{>0}$，$x^i+y^j=z^k$，$i,j,k\ge3$ ⇒ 存在素数 p 同时整除 x,y,z。**powerful 数**：每个素因子的指数 ≥2（Ch.12 相关）。**带符号 Catalan 方程**：两个非零有理数的带符号整数幂（指数≥2且不全为 2）之和为 1；唯一解（除交换）为 9−8=1。

## 04 逐步数学推导

**论文声称**（摘要、Theorem 1.1）：证明 Beal 猜想；等指数情形给出 FLT 的新证明；解决 Nagell–Ljunggren 方程的正整数情形及有理数上的 signed Catalan 方程。证明路线涉及三阶素数、显式高度界与 3-立方下降等（由论文与同批摘要提示；本教材未重证）。注意：这是一项极强的新声明，需按原论文、形式化与独立审查核对。

## 05 可执行实验

**教学实验（规划中）**：小范围搜索满足 $x^i+y^j=z^k$ 的互素候选（i,j,k≥3），观察要么无解、要么有公共素因子；仅作直觉检查。

## 06 形式化证明

Family 385 Lean 文档的 Scope 声称形式化了 Beal 猜想等；本仓库未独立检查 Lean 文件，不能仅凭文档摘要确定其假设与完整范围。

## 07 例题与习题

1. 验证 $3^3+4^3=91$ 不是三次幂；$2^3+2^3=16$ 不满足互素条件，Beal 猜想如何处理？
2. 为什么 $x=y=z=2$ 不是反例？

::: details 参考提示
1. Beal 只对正整数的幂和等于幂且指数≥3提出；若 x,y,z 有公共素因子，则是允许的“平凡”情形（例如 3^3+4^3 不构成 Beal 反例的前提是等式本身不成立）。$2^3+2^3=4^2$ 中指数 2 不满足 ≥3，且 bases 有公共因子 2。
2. 2 整除三者，满足结论；猜想要求反例是 primitive（三者两两互素），因此不可能是反例。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| Beal 猜想、FLT 新证明、signed Catalan | OpenAI, *Beal's conjecture and primes of order three*（2026-12-14） | 摘要、Theorem 1.1；45 页 | 论文声明 |
| Lean 范围 | Family 385，`lean/docs/385.md` | Scope 声称证明 Beal 等，细节待核 | 待核 |
