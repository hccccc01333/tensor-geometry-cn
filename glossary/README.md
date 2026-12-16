# 术语库

人类可读版本见站点[术语库](/glossary/)或 `textbook/glossary/index.md`；机器可读条目见 [`terms.yaml`](terms.yaml)。

## 约定

- 首次出现：中文（English, 缩写）；
- 符号统一，若与不同来源冲突，在 `status`/`notes` 中记录；
- 没有通行中译的术语保留英文并附解释；
- 术语定义必须和教材正文、TL;DR 一致；
- 修改术语时搜索全书引用，并在 PR 中列出受影响章节。

## 新增字段

```yaml
- zh: 中文名
  en: English name
  symbol: 可选符号
  definition: 一句话定义
  status: verified | sample | pending
  sources: []
  notes: 可选
```
