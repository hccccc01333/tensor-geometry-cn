---
title: "第 6 章 原始论文精读"
volume: 5
chapter: 6
status: draft
sources:
  - "OpenAI, *Simultaneous adelic comparison and arithmetic tensor geometry*"
  - "OpenAI, *Absolute spectral height inequalities on the projective line*"
  - "Family 385，`lean/docs/385.md`"
verifiedAgainst: []
---

# 第 6 章 原始论文精读

## 01 数学直觉

SAC 与 absolute spectral height 是 2026-12-14 才公开的最新工作，尚未经过长时间审查；阅读时要随时区分“摘要声称”“定理陈述”“证明细节”和“Lean 形式化覆盖”。

## 02 可视化理解

两篇论文的关系：absolute spectral height 处理 P^1 上的绝对高度与多位置同时接近；SAC 处理张量/多项式的统一几何-局部测量。二者共享‘统一选择与绝对高度’主题，但对象不同。

## 03 严格数学定义

阅读 SAC 时关注：张量条目为代数整数、平面位置、同一个 H 与每个素数一个 μ_p、所有 T 与 λ、有限环极限、频率区间、多项式最小重标赋值。阅读 height 论文时关注：P^1 上代数点、有限位置 ν_v、filtration/一阶层 d_v、绝对高度 h_2、显式二次型 b_2。

## 04 逐步数学推导

**阅读顺序建议**：
1. SAC 摘要+引言，先画“AC 的哪些量被统一了”的对照表； 
2. 读定理陈述与主假设（不要先陷入技术引理）；
3. 再读有限环/频率区间构造与多项式成本； 
4. height 论文先读 Theorem 1.1 及引言，理解 b_2 型估计与高度常数的含义；
5. 对照 Family 385 Lean 文档，记录形式化的定理/假设范围与仍未覆盖的部分； 
6. 将发现的疑问写入 `errata/` 或章节来源表，标“待核”。

## 05 可执行实验

**阅读实验**：为两篇论文各建立一页“对象—量词—主不等式—Lean 覆盖”表；尝试把 SAC 的抽象陈述在 Q 的简单矩阵情形复述出来。

## 06 形式化证明

目前只确认 Family 385 文档列出了相关论文；本教材未独立核对 Lean 文件或定理级覆盖。

## 07 例题与习题

1. 列出 SAC 与 AC 的三个主要差异。
2. height 论文的“没有次数依赖”在数论应用中为什么重要？

::: details 参考提示
1. 统一几何/概率律对所有 T 和尺度；对象限制为代数整数条目；有限环/频率区间构造与多项式成本。
2. 若误差界随数域次数增长，就无法对无限族数域/点同时得到一致矛盾；去掉次数因子使结论可用于更一般的代数点，但也需要更精细的高度控制。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| SAC 论文 | OpenAI, *Simultaneous adelic comparison and arithmetic tensor geometry* | 2026-12-14；162 页 | 论文声明 |
| 绝对谱高度论文 | OpenAI, *Absolute spectral height inequalities on the projective line* | 2026-12-14；207 页 | 论文声明 |
| Lean 文档 | Family 385，`lean/docs/385.md` | 覆盖范围待核 | 待核 |
