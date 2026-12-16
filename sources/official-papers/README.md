# OpenAI 官方论文与 Lean 文档

> 登记日期：2026-12-16。论文数量按对应 family 的 Lean 文档中列出的论文计；官方目录可能更新，引用前请再次核对。

## 入口

| 资料 | 链接 |
| --- | --- |
| 官方仓库 | <https://github.com/openai/math> |
| 论文总目录 | <https://github.com/openai/math/blob/main/CONTENTS.md> |
| 更新历史 | <https://github.com/openai/math/blob/main/history.md> |
| 预印本目录 | <https://github.com/openai/math/tree/main/preprints> |
| Lean 形式化 | <https://github.com/openai/math/tree/main/lean> |

## 与本教材直接相关的五个家族（共 23 篇）

### Family 379 — 欧氏张量几何及其在复杂度、组合中的应用（7 篇）

Lean 范围文档：<https://github.com/openai/math/blob/main/lean/docs/379.md>

1. *Euclidean geometry in the asymptotic spectrum of tensors*（2026-11-24）
2. *Paths, trees and grids separate Valiant’s hierarchy*
3. *Circuit lower bounds for Hamiltonian cycle and the permanent*
4. *The logarithmic exponent of finite Fourier transforms*
5. *The logarithmic exponent of integer multiplication on tapes*
6. *The matrix multiplication exponent is nine fourths*
7. *An exponential bound for sunflowers*

### Family 382 — 算术张量几何、周期与超越性（8 篇）

Lean 范围文档：<https://github.com/openai/math/blob/main/lean/docs/382.md>

1. *Arithmetic tensor geometry*（2026-12-11）
2. *Adelic comparison for tensors and Hodge filtrations*（2026-12-11）
3. *Monodromy and algebraic relations among periods*（2026-12-11）
4. *Schanuel’s conjecture*（2026-12-11）
5. *The Mumford–Tate conjecture for abelian varieties*（2026-12-11）
6. *Algebraic independence of odd zeta values*（2026-12-11）
7. *The conjectures of Leopoldt and Gross–Kuz’min*（2026-12-11）
8. *The p-adic Schanuel conjecture*（2026-12-11）

### Family 383 — 丢番图问题（3 篇）

Lean 范围文档：<https://github.com/openai/math/blob/main/lean/docs/383.md>

1. *The abc conjecture*（2026-12-11）
2. *Vojta’s conjecture and strong Bombieri–Lang*
3. *Effective Zilber–Pink for mixed Shimura varieties*

### Family 384 — Dedekind ζ 函数的扩展黎曼猜想（1 篇）

Lean 范围文档：<https://github.com/openai/math/blob/main/lean/docs/384.md>

1. *The extended Riemann hypothesis for Dedekind zeta functions*

### Family 385 — Beal 猜想与强力数进展（4 篇）

Lean 范围文档：<https://github.com/openai/math/blob/main/lean/docs/385.md>

1. *Beal’s conjecture and primes of order three*（2026-12-14）
2. *The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions*（2026-12-14）
3. *Simultaneous adelic comparison and arithmetic tensor geometry*（2026-12-14）
4. *Absolute spectral height inequalities on the projective line*（2026-12-14）

## 已确认的核心论文目录

| 论文 | 目录 |
| --- | --- |
| Euclidean geometry in the asymptotic spectrum of tensors | <https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026> |
| Arithmetic tensor geometry | <https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026> |
| Adelic comparison for tensors and Hodge filtrations | <https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026> |
| Simultaneous adelic comparison and arithmetic tensor geometry | <https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026> |
| Absolute spectral height inequalities on the projective line | <https://github.com/openai/math/tree/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026> |

## 研究状态说明

- 官方 README 把仓库中的手稿描述为 **raw research data**，并说明并非全部有 Lean 形式化；
- Lean 文档描述的是**对应论文的形式化范围**，不等于论文全部陈述都已经过独立数学审查；
- 社区修订（OAI Math Revised）与本教材的核对结果将记录在 `errata/` 和各章来源表；
- 每篇论文写作前必须登记：最新版本/commit、定理编号、Lean 覆盖范围、社区修订情况。

## 待办

- [ ] 补全 23 篇论文的确切预印本目录/永久链接
- [ ] 记录当前使用的 commit hash 与日期
- [ ] 为每篇论文登记 Lean 文档中的“Scope”摘要
- [ ] 与 `sources/references.bib` 双向核对
