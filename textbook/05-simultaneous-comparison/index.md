---
title: 第五卷 · 同时阿代尔比较
volume: 5
status: planned
---

# 第五卷 · 同时阿代尔比较

**Simultaneous Adelic Comparison (SAC)**

> [!INFO] 本卷状态
> 共 6 章，均已有初稿（status: draft）。本卷依赖第四卷的阿代尔比较；主要来源是 2026-12-14 公开的同时阿代尔比较与绝对谱高度论文。

## 本卷要解决的问题

单一阿代尔比较处理一组局部测量。许多情形需要**同时**控制多个比较或滤过：

> 当多个局部算术约束必须由同一组整体参数满足时，阿代尔比较如何推广？整体上又会多出什么新的高度障碍？

核心主题：

- 从单一比较到同时比较；
- 多重局部约束；
- 同时算术逼近；
- 绝对谱高度与 projective line 上的谱高度不等式；
- 同时阿代尔比较与算术张量几何的核心定理。

## 章节地图

| 章 | 标题 | 状态 | 主要来源 |
| ---: | --- | --- | --- |
| 1 | [从单一比较到同时比较](/05-simultaneous-comparison/01-from-single-to-simultaneous) | 初稿 | 英文导论；SAC 论文 |
| 2 | [多重局部约束](/05-simultaneous-comparison/02-multiple-local-constraints) | 初稿 | SAC 论文 |
| 3 | [同时算术逼近](/05-simultaneous-comparison/03-simultaneous-arithmetic-approximation) | 初稿 | SAC 论文 |
| 4 | [绝对谱高度](/05-simultaneous-comparison/04-absolute-spectral-height) | 初稿 | *Absolute spectral height inequalities on the projective line* |
| 5 | [核心定理及证明](/05-simultaneous-comparison/05-core-theorem-and-proof) | 初稿 | SAC 论文 |
| 6 | [原始论文精读](/05-simultaneous-comparison/06-paper-reading) | 初稿 | SAC 与绝对谱高度论文 |

## 主要来源

- OpenAI, *Simultaneous adelic comparison and arithmetic tensor geometry* (2026-12-14)：
  [论文目录](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026)
- OpenAI, *Absolute spectral height inequalities on the projective line* (2026-12-14)：
  [论文目录](https://github.com/openai/math/tree/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026)
- [Family 385 Lean 文档](https://github.com/openai/math/blob/main/lean/docs/385.md)
- 与应用相关的 Beal 猜想、强大数间隙论文（第六卷展开）

> [!WARNING] 研究状态
> SAC 是 2026-12-14 才公开的最新方向；其理论陈述、证明和形式化范围必须按最新版本核对。本卷不把“同时比较”当成已经完成同行评议的成熟理论来教学，而是按“原始论文 + 研究前沿”的方式处理。

## 本卷的完成标准

- 明确“同时”的对象是什么，为什么单一比较不足；
- 对每个多重约束画出依赖关系；
- 区分“论文中的同时比较定理”“Lean 文档覆盖的陈述”与“应用推论”；
- 给出至少一个与第四卷对应的简化模型，说明新增困难在哪里。
