# 打印与 PDF

## 现有预览版

`textbook/public/downloads/tensor-geometry-cn-preview-v0.1.pdf` 是 17 页的**样章预览版**：

- 内容：本页签、第一卷 第 1–2 章、样章图表与交互实验的静态版；
- 生成方式：VitePress 的[样章打印页](sample-preview.md)（通过 `@include` 汇总当前样章）在本地预览服务器中渲染后，
  用 Chromium/Edge 的 headless `--print-to-pdf` 导出；
- 状态：用于展示版式与离线阅读体验，**不是**完稿教材，也不包含 51 个占位章节。

## 重新生成（示例，Windows）

```powershell
pnpm build
pnpm preview --host 127.0.0.1 --port 4173

# 另开一个终端，在仓库根目录：
$edge = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$pdf  = (Join-Path (Get-Location) "textbook\public\downloads\tensor-geometry-cn-preview-v0.1.pdf")
& $edge --headless=new --disable-gpu --no-first-run `
  --user-data-dir="$env:TEMP\tg-edge-pdf-profile" `
  --virtual-time-budget=12000 --no-pdf-header-footer `
  --print-to-pdf="$pdf" `
  "http://127.0.0.1:4173/tensor-geometry-cn/print/sample-preview.html"
```

生成后请：

1. 打开 PDF 检查分页、公式与图片；
2. 更新页数说明（本页、`README.md`、首页）；
3. 运行 `python scripts/check_repo.py`，确认新增 PDF 在允许列表中。

## 正式全本 PDF

待六卷正文完成后，计划提供完整 PDF、按卷分册 PDF 与稳定版本快照。正式版本将：

- 由 CI 自动生成（不再依赖手工 Edge 命令）；
- 记录生成时的 commit、版本与日期；
- 自动检查目录、页码、链接与图片；
- 在 Release 中附带，并保留历史版本。
