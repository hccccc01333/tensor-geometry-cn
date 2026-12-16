# 交互实验组件

## 现有组件

### `TensorContractionLab.vue`

用于演示两个矩阵沿共享指标 $k$ 的收缩：

$$
 C_{ij}=\sum_{k=1}^n A_{ik}B_{kj}.
$$

功能：

- 调整外部指标 $i$、共享指标 $k$、外部指标 $j$（1–6）；
- 确定性生成小整数矩阵，可重新生成；
- 逐步固定 $k$，高亮 $A$ 的对应列与 $B$ 的对应行；
- 实时显示结果形状、乘法/加法次数与当前进度；
- 使用 KaTeX 渲染动态公式。

计算核心在 `tensorContraction.ts`，纯函数、无副作用：

- `generateMatrix(rows, cols, seed)`
- `contractPartially(A, B, steps)`
- `contractionCounts(m, n, p)`
- `clampDimension(value, min, max)`

## 在 VitePress 中使用

组件在 `website/.vitepress/theme/index.ts` 中全局注册，因此在教材 Markdown 中可以直接写：

```md
<TensorContractionLab />
```

例如：`textbook/experiments/index.md` 和 `textbook/01-tensor-spectrum/02-tensor-product-contraction.md`。

## 开发约定

- 只使用 Vue 3 与 TypeScript，不引入 UI 框架、状态管理库或后端调用；
- 保证 SSR 可构建：不在模块顶层访问 `window`/`document`；
- 交互控件要有可见文本与 `aria-label`；
- 数学公式优先使用 KaTeX 渲染，静态正文公式由 Markdown 中的 `$...$`/`$$...$$` 提供；
- 新增计算核心函数时，在 `tests/` 增加对应 Python 对照测试或 Node 测试（后续可接入 Vitest）；
- 样式使用 VitePress CSS 变量，兼容浅色与深色模式；
- 不修改生成的站点目录 `website/.vitepress/dist`。

## 计划

- `SharedIndexTriangleLab.vue`：拖动三角形顶点，显示 $\Delta$、半周长与绕路增益（第二卷 第 3–4 章）；
- `TwoErrorLab.vue`：调节 $b,q,\varepsilon$，显示几何下界和分母占比（第三卷 第 4–5 章）。
