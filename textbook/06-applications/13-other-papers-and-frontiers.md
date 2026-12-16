---
title: "第 13 章 其他论文与后续理论发展"
volume: 6
chapter: 13
status: draft
sources:
  - "OpenAI, Family 383，2026-12-11"
  - "OpenAI, Family 382；英文导论 Ch.14"
  - "OpenAI, Family 385（2026-12-14）"
  - "OpenAI history.md；OAI Math Revised"
verifiedAgainst: []
---

# 第 13 章 其他论文与后续理论发展

## 01 数学直觉

第六卷前 12 章只挑选了最受关注的应用；同一批 OpenAI 论文还包括 Vojta、Zilber–Pink、Monodromy、Leopoldt–Gross–Kuz'min、Erdős–Mollin–Walsh、同时阿代尔比较和绝对谱高度等。多人同时推进的方向更新很快，需要持续追踪版本、勘误与审查。

## 02 可视化理解

把五个家族画成时间线：11-24（ETG、复杂度、组合）→12-09（超越性、p-adic、Leopoldt）→12-11（ATG、AC、abc、ERH）→12-14（Beal、强力数、SAC、height）。

## 03 严格数学定义

**Vojta 猜想**：数域上代数簇的高度不等式，abc 是其 P^1 标记版本。**Zilber–Pink**：unlikely intersections 的定量版本；此处为 mixed Shimura varieties 的有效版本。**Monodromy/periods**：周期之间的代数关系由 monodromy 轨道结构约束。**Leopoldt/Gross–Kuz'min**：p-adic 对数调节子与局部范数调节子的秩公式（见英文导论 Ch.14）。**Erdős–Mollin–Walsh**：不存在三个连续 powerful 正整数；论文还给出 power gaps 的下界。

## 04 逐步数学推导

**已登记的后续主线**（均需按论文核对）：
1. *Vojta's conjecture and strong Bombieri–Lang*（113 页）与 *Effective Zilber–Pink for mixed Shimura varieties*（156 页）：把 ATG/AC 的高度比较推广到高维/曲线情形；
2. *Monodromy and algebraic relations among periods*（125 页）：用 monodromy 约束周期关系；
3. *The conjectures of Leopoldt and Gross–Kuz'min*（83 页）：p-adic 对数线性无关 ⇒ 代数无关，推出调节子秩公式；
4. *The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions*（187 页）：用频率区间乘积公式和高度界，结合计算机辅助搜索；
5. *Simultaneous adelic comparison and arithmetic tensor geometry* 与 absolute spectral height（见第五卷）；
6. 社区修订站 *OAI Math Revised*、Lean Family 文档和 OpenAI history.md 会持续更新；GCL 综述链接目前 404，已记录在 `errata/`。

## 05 可执行实验

**阅读/追踪实验**：建立“论文—家族—Lean 状态—社区修订—本教材章节”的追踪表；每次更新记录日期与 commit。可用仓库 `scripts/check_repo.py` 检查链接/章节结构。

## 06 形式化证明

各论文对应 Family 379–385 的 Lean 文档；具体覆盖范围不同，不能泛化为“全部已形式化”。

## 07 例题与习题

1. 列出三条尚未在本教材前 12 章展开、但属于同一研究体系的应用。
2. 为什么“有 Lean 文档”不等于“整篇论文已经过独立审查”？

::: details 参考提示
1. Vojta、Zilber–Pink、Leopoldt/Gross–Kuz'min、Erdős–Mollin–Walsh、SAC、height 等任选三条。
2. Lean 只验证形式化后的陈述；形式化范围可能不覆盖全文，假设/定义/模型也可能与论文不同，且形式化本身仍需人工理解与社区审查。
:::

## 08 原始论文对照

| 教材内容 | 来源 | 位置 / 编号 | 状态 |
| --- | --- | --- | --- |
| Vojta、Zilber–Pink | OpenAI, Family 383，2026-12-11 | 摘要/目录；待精读 | 论文声明 |
| Leopoldt–Gross–Kuz'min | OpenAI, Family 382；英文导论 Ch.14 | pp. 84–88（导论） | 论文声明/教学性解释 |
| Erdős–Mollin–Walsh | OpenAI, Family 385（2026-12-14） | 摘要；187 页 | 论文声明 |
| 版本与社区审查 | OpenAI history.md；OAI Math Revised | 待核 | 待核 |
