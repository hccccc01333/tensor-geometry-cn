# 贡献指南

感谢你参与《张量几何：从入门到前沿》。本项目的首要原则是：**来源可追溯、数学可核对、范围写得清**。

完整写作规则见 [编写规范](textbook/00-introduction/writing-guide.md)；站点版见 <https://hccccc01333.github.io/tensor-geometry-cn/00-introduction/writing-guide.html>。

## 先读这些

1. [README](README.md) 的项目状态与边界；
2. [NOTICE](NOTICE) 与 [资料与许可](textbook/00-introduction/sources-and-licenses.md)；
3. [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 可以贡献什么

| 类型 | 入口 | 验收重点 |
| --- | --- | --- |
| 内容撰写 / 审校 | `textbook/01-*` 到 `06-*` | 八模块齐全，定义、定理与证明可核对 |
| 原始论文核对 | `sources/`、`errata/` | 版本/commit、定理号、Lean 覆盖范围 |
| 交互实验 | `experiments/interactive/` | 真正解释数学关系、无后端、SSR 构建通过 |
| Python / SymPy / SageMath | `experiments/python/` + `tests/` | 可复现，测试通过，注明与交互实验的对应 |
| Lean 4 | `lean/` | CI 可编译，范围声明清楚，不夸大覆盖 |
| 术语与翻译 | `glossary/terms.yaml` | 中英一致、无歧义、附来源 |
| 目录调整 | `website/catalog.json` | 同步章节状态与导航 |

## 写作与审校红线

- 不编造定理、作者、年份、定理编号、实验输出或 Lean 范围；
- 不把预印本声明写成“已由学界公认”；
- 不把数值实验或有限 Lean 引理说成完整证明；
- 不提交受版权限制的 PDF、截图、题目译文或大段原文；
- 不静默覆盖原始论文与社区修订的差异，登记到勘误；
- 任何“待核”内容都显式写在正文与来源对照表中。

## 写作流程（建议）

1. 在 Issue 中认领一个章节或问题；
2. 按 `sources/` 模板登记来源，至少核对原始论文与一个补充来源；
3. 按八个模块写初稿；每一条研究性陈述标注“已核 / 论文声明 / 社区审查 / 待核 / 教学性解释”；
4. 运行本地构建与测试；
5. 提交 PR，说明核对范围与未完成部分。

## 本地检查

```bash
pnpm install
pnpm build
pnpm test
pnpm test:ts
pnpm check
```

如修改 Lean 文件：

```bash
cd lean
lake build
```

## 提交信息

建议使用 Conventional Commits：

```text
docs(vol2-ch04): 补充共享指标几何价格的来源对照
fix(lab): 修复 k=1 时的加法次数显示
chore(ci): 更新 Pages 工作流
```

## 许可

提交内容即表示你同意：

- 原创文字、图示与题目以 CC BY 4.0 发布；
- 代码、交互实验、Lean 文件与配置以 MIT 发布；
- 你有权提交所贡献的内容，并已按要求标明第三方归属。
