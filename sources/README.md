# 资料库（sources/）

本目录登记《张量几何：从入门到前沿》使用的原始论文、教材、教程、视频、经典文献与社区审查记录。

## 原则

1. **只登记，不擅自再发行。** 受版权限制或许可未确认的第三方 PDF、截图、长段落与译文不进入仓库。
2. **原始论文优先。** 教学材料帮助理解，但不覆盖原始论文中的定义、假设与量词。
3. **版本可追溯。** 每条研究资料尽量记录：标题、机构/作者、日期、版本/commit、链接、访问日期、核对状态。
4. **许可单独登记。** 代码、文字、图、视频的许可可能不同；不能默认“公开可见 = 可再发行”。

## 目录

| 目录 | 内容 |
| --- | --- |
| [`official-papers/`](official-papers/README.md) | OpenAI math 家族 379、382、383、384、385 与 23 篇论文清单 |
| [`textbooks/`](textbooks/README.md) | 英文导论、日英教材、早期交互教材、教材导读 |
| [`tutorials/`](tutorials/README.md) | 交互教程、可视化页面、代码仓库入口 |
| [`classical-references/`](classical-references/README.md) | 张量、凸几何、数论、Hodge 理论等经典背景 |
| [`community-reviews/`](community-reviews/README.md) | 社区修订、勘误与观点 |
| [`videos/`](videos/README.md) | 视频讲解登记（未审看前只作线索） |
| [`references.bib`](references.bib) | 可引用的 BibTeX 条目（版本待核处已标注） |

## 状态词汇

| 状态 | 含义 |
| --- | --- |
| `accessible` | 链接在最近一次检查中可访问，不一定已精读 |
| `verified` | 编写者已核对具体内容与位置（如页码、定理号） |
| `content-pending` | 链接可访问，但尚未核读内容 |
| `license-pending` | 再发行/复用许可未确认 |
| `dead` | 最近一次检查返回错误（如 404） |
| `unreviewed` | 视频等尚未观看或审阅 |
| `outdated` | 已知版本较旧，需核对最新版 |

## 访问日志

| 日期 | 目标 | 结果 | 备注 |
| --- | --- | --- | --- |
| 2026-12-16 | `https://github.com/openai/math` 与 `lean/docs/379.md`–`385.md`（部分） | accessible | 读取目录、历史与家族范围 |
| 2026-12-16 | `https://perelmanai.github.io/atg/book.pdf` | accessible | 125 页；用户同时提供本地副本；再发行许可待核 |
| 2026-12-16 | `https://unaoya.github.io/tensor-geometry/` | accessible | 日英交互教材；许可待核 |
| 2026-12-16 | `https://unaoya.github.io/OpenAIMath1212/` | accessible | 自动指向 tensor-geometry |
| 2026-12-16 | `https://mathcommunity.github.io/oai-math-revised/` | accessible | 社区修订；具体修订条目待整理 |
| 2026-12-16 | `https://vwulf.github.io/ettuge/Deep-Dives/textbooks/arithmetic-tensor-geometry-done-right.html` | accessible | 章节导读；内容待核 |
| 2026-12-16 | `https://grandchallenge.ai/MATH-PROGRAMME/MATHEMATICAL-DEVELOPMENTS/` | **HTTP 404** | 待查找新地址，不擅自替换 |

## 新增资料的步骤

1. 在对应子目录的 Markdown 中登记，填写状态与访问日志；
2. 如需要引用，在 `references.bib` 加条目：
   - 预印本用 `@misc`，必须含标题、机构/作者、年份、URL、备注；
   - 书籍用 `@book`，至少含作者、书名、出版社、年份；
   - 不确定的字段不要编造，可写 `note = {待核}`。
3. 确认不在仓库中提交第三方原文文件；
4. 在 PR 中说明核对范围与许可状态。

## 许可提示

OpenAI math 仓库元数据显示 Apache-2.0；其论文与 Lean 文件的再利用仍需保留归属并核对具体声明。其他第三方教材、网站与视频的许可当前统一标为 `license-pending`，除非已在对应页面记录明确许可。
