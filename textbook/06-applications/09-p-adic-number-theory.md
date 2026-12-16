---
title: "第 9 章 p-adic 数论猜想"
volume: 6
chapter: 9
status: draft
sources:
  - "OpenAI, *The p-adic Schanuel conjecture*（2026-12-09）"
  - "OpenAI, *The conjectures of Leopoldt and Gross–Kuz'min*；英文导论 Ch.14"
verifiedAgainst: []
---

# 第 9 章 p-adic 数论猜想

## 01 数学直觉

把 Schanuel 猜想搬到 p-adic 世界：只要 $z_i$ 在 p-adic 指数收敛圆盘内且在 Q 上线性无关，那么 $z_i$ 与 $\exp_p(z_i)$ 中至少有 n 个代数无关。OpenAI 声称证明完整 p-adic Schanuel 猜想，并由此推出 Leopoldt 与 Gross–Kuz'min 的调节子秩公式。

## 02 可视化理解

Q_p 的收敛圆盘 $D_p=\{v_p(z)>1/(p-1)\}$ 是 $\exp_p$ 的收敛域；解析延拓与指数图同代数轨迹的交，受到 ATG/阿代尔比较的高度限制。

## 03 严格数学定义

对素数 p，$C_p$ 为 $\overline{\mathbb Q_p}$ 的完备化；归一化 $v_p(p)=1$。$p$-adic 指数 $\exp_p(z)=\sum_{j\ge0}z^j/j!$ 在 $D_p=\{z\in C_p:v_p(z)>1/(p-1)\}$ 上收敛。**p-adic Schanuel**：若 $z_1,\dots,z_n\in D_p$ 在 Q 上线性无关，则 $z_i,\exp_p(z_i)$ 中至少 n 个在 $\overline{\mathbb Q}$ 上代数无关（对任意线性无关情形）。

## 04 逐步数学推导

**论文声称**（摘要）：对每个素数 p 证明完整的 p-adic Schanuel 猜想；对任意 $z\in D_p^n$，超越次数等于两个维数之和：z 的有理张成维数，以及指数图同该点代数轨迹交的局部维数。还证明固定维数 D 的代数簇上，只有有限多个图点的参数张成 D 维有理空间。另据同批论文，Leopoldt 与 Gross–Kuz'min 的调节子秩公式也被推出（见第六卷 Ch.13 与英文导论 Ch.14）。

## 05 可执行实验

**教学实验（规划中）**：在 Q_p 数值上计算 p-adic 对数的收敛例子（如 log(1+p)），并与实对数比较；验证 $|p^n|_p=p^{-n}$。

## 06 形式化证明

待补；Family 382 Lean 文档涉及 p-adic Schanuel 与 Leopoldt 论文，具体范围需核对。

## 07 例题与习题

1. 对 p=3，判断 z=1/3 是否在 $D_3$ 中。
2. p-adic Schanuel 对 $z_1=\\log_p 2, z_2=\\log_p 3$ 给出什么形式的结论？

::: details 参考提示
1. $v_3(1/3)=-1$，而 $1/(p-1)=1/2$，故不在 $D_3$。
2. 若两个对数在 Q 上线性无关，则 $\log_p2,\log_p3,2,3$ 中至少两个在 $\overline{\mathbb Q}$ 上代数无关（按陈述；需注意 $2,3$ 本身代数，因此相关的是对数与指数的联合）。更准确说四个数中至少 n=2 个代数无关。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| p-adic Schanuel、超越次数公式 | OpenAI, *The p-adic Schanuel conjecture*（2026-12-09） | 摘要；163 页 | 论文声明 |
| Leopoldt/Gross–Kuz'min 应用 | OpenAI, *The conjectures of Leopoldt and Gross–Kuz'min*；英文导论 Ch.14 | 待核 | 论文声明 |
