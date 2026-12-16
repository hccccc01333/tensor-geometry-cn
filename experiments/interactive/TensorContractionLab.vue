<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import katex from 'katex'
import {
  clampDimension,
  contractionCounts,
  contractPartially,
  generateMatrix,
} from './tensorContraction'

const m = ref(2)
const n = ref(3)
const p = ref(2)
const seed = ref(7)
const step = ref(n.value)

const A = computed(() => generateMatrix(m.value, n.value, seed.value))
const B = computed(() => generateMatrix(n.value, p.value, seed.value + 101))
const partial = computed(() => contractPartially(A.value, B.value, step.value))
const counts = computed(() => contractionCounts(m.value, n.value, p.value))

/** 1-based index of the shared-index slice used in the next step, or null. */
const nextK = computed(() => (step.value < n.value ? step.value + 1 : null))

const formulaHtml = computed(() =>
  katex.renderToString(
    `C_{ij}=\\sum_{k=1}^{${n.value}} A_{ik}B_{kj}`,
    { throwOnError: false, displayMode: false },
  ),
)

const inlineFormulaHtml = computed(() =>
  katex.renderToString('C_{ij}=\\sum_k A_{ik}B_{kj}', {
    throwOnError: false,
    displayMode: false,
  }),
)

const stepFormulaHtml = computed(() => {
  if (step.value === 0) {
    return katex.renderToString('C^{(0)}_{ij}=0', {
      throwOnError: false,
      displayMode: false,
    })
  }
  const k = step.value
  return katex.renderToString(
    `C^{(${k})}_{ij}=C^{(${k - 1})}_{ij}+A_{i${k}}B_{${k}j}`,
    { throwOnError: false, displayMode: false },
  )
})

const isComplete = computed(() => step.value === n.value)

watch([m, n, p], () => {
  step.value = n.value
})

function updateDimension(target: typeof m, value: number | string) {
  target.value = clampDimension(Number(value))
}

function shuffle() {
  seed.value = (Math.imul(seed.value, 1103515245) + 12345) >>> 0
  step.value = n.value
}

function setStep(value: number) {
  step.value = clampDimension(value, 0, n.value)
}
</script>

<template>
  <section class="tc-lab" aria-label="张量指标收缩交互实验">
    <header class="tc-head">
      <div>
        <p class="tc-kicker">Interactive experiment · 交互实验</p>
        <h3>二阶张量收缩：把共享指标 <em>k</em> 加完</h3>
        <p class="tc-lede">
          两个矩阵在共享指标 <em>k</em> 上收缩，得到
          <span class="tc-inline-formula" v-html="inlineFormulaHtml" />。
          调整三个指标的大小，或逐步观察每个 <em>k</em> 切片的贡献。
        </p>
      </div>
      <button class="tc-button tc-button--ghost" type="button" @click="shuffle">
        重新生成矩阵
      </button>
    </header>

    <div class="tc-controls">
      <label class="tc-dim">
        <span>外部指标 <em>i</em></span>
        <span class="tc-stepper">
          <button type="button" aria-label="减小 i" @click="updateDimension(m, m - 1)">−</button>
          <input
            :value="m"
            type="number"
            min="1"
            max="6"
            aria-label="外部指标 i 的大小"
            @input="updateDimension(m, ($event.target as HTMLInputElement).value)"
          >
          <button type="button" aria-label="增大 i" @click="updateDimension(m, m + 1)">+</button>
        </span>
      </label>
      <label class="tc-dim">
        <span>共享指标 <em>k</em></span>
        <span class="tc-stepper">
          <button type="button" aria-label="减小 k" @click="updateDimension(n, n - 1)">−</button>
          <input
            :value="n"
            type="number"
            min="1"
            max="6"
            aria-label="共享指标 k 的大小"
            @input="updateDimension(n, ($event.target as HTMLInputElement).value)"
          >
          <button type="button" aria-label="增大 k" @click="updateDimension(n, n + 1)">+</button>
        </span>
      </label>
      <label class="tc-dim">
        <span>外部指标 <em>j</em></span>
        <span class="tc-stepper">
          <button type="button" aria-label="减小 j" @click="updateDimension(p, p - 1)">−</button>
          <input
            :value="p"
            type="number"
            min="1"
            max="6"
            aria-label="外部指标 j 的大小"
            @input="updateDimension(p, ($event.target as HTMLInputElement).value)"
          >
          <button type="button" aria-label="增大 j" @click="updateDimension(p, p + 1)">+</button>
        </span>
      </label>
    </div>

    <div class="tc-stats" aria-live="polite">
      <div class="tc-stat">
        <span class="tc-stat-label">结果形状</span>
        <strong>{{ m }} × {{ p }}</strong>
      </div>
      <div class="tc-stat">
        <span class="tc-stat-label">标量乘法次数</span>
        <strong>{{ counts.multiplications }}</strong>
        <small>{{ m }} × {{ n }} × {{ p }}</small>
      </div>
      <div class="tc-stat">
        <span class="tc-stat-label">标量加法次数</span>
        <strong>{{ counts.additions }}</strong>
        <small>{{ m }} × {{ p }} × max({{ n }} − 1, 0)</small>
      </div>
      <div class="tc-stat">
        <span class="tc-stat-label">当前进度</span>
        <strong>{{ step }} / {{ n }}</strong>
        <small>{{ isComplete ? '已完成全部 k 切片' : '仍在求和' }}</small>
      </div>
    </div>

    <div class="tc-formulas">
      <div class="tc-formula" v-html="formulaHtml" />
      <div class="tc-formula tc-formula--step" v-html="stepFormulaHtml" />
    </div>

    <div class="tc-stepper-row">
      <button type="button" class="tc-button" :disabled="step === 0" @click="setStep(step - 1)">
        上一步
      </button>
      <button type="button" class="tc-button" :disabled="step === n" @click="setStep(step + 1)">
        下一步
      </button>
      <button type="button" class="tc-button tc-button--ghost" @click="setStep(0)">
        从 k = 1 开始
      </button>
      <span class="tc-step-note">
        <template v-if="nextK !== null">
          下一步固定 <strong>k = {{ nextK }}</strong>：高亮 A 的第 {{ nextK }} 列与 B 的第 {{ nextK }} 行。
        </template>
        <template v-else>
          已完成全部 {{ n }} 个共享指标切片。
        </template>
      </span>
    </div>

    <div class="tc-matrices">
      <figure class="tc-matrix-card">
        <figcaption>
          <span class="tc-matrix-name">A</span>
          <span>{{ m }} × {{ n }} 矩阵</span>
          <span class="tc-matrix-index">i 行 · k 列</span>
        </figcaption>
        <div class="tc-matrix-scroll">
          <table class="tc-matrix">
            <thead>
              <tr>
                <th scope="col" class="tc-corner">i ＼ k</th>
                <th
                  v-for="kk in n"
                  :key="kk"
                  scope="col"
                  :class="{ 'is-next': nextK === kk }"
                >
                  k={{ kk }}
                </th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(row, i) in A" :key="`A-${i}`">
                <th scope="row">i={{ i + 1 }}</th>
                <td
                  v-for="(value, k) in row"
                  :key="`A-${i}-${k}`"
                  :class="{ 'is-next': nextK === k + 1 }"
                >
                  {{ value }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </figure>

      <figure class="tc-matrix-card">
        <figcaption>
          <span class="tc-matrix-name">B</span>
          <span>{{ n }} × {{ p }} 矩阵</span>
          <span class="tc-matrix-index">k 行 · j 列</span>
        </figcaption>
        <div class="tc-matrix-scroll">
          <table class="tc-matrix">
            <thead>
              <tr>
                <th scope="col" class="tc-corner">k ＼ j</th>
                <th v-for="jj in p" :key="jj" scope="col">j={{ jj }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(row, k) in B" :key="`B-${k}`">
                <th scope="row" :class="{ 'is-next': nextK === k + 1 }">k={{ k + 1 }}</th>
                <td
                  v-for="(value, j) in row"
                  :key="`B-${k}-${j}`"
                  :class="{ 'is-next': nextK === k + 1 }"
                >
                  {{ value }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </figure>

      <figure class="tc-matrix-card tc-matrix-card--result">
        <figcaption>
          <span class="tc-matrix-name">C<sup>{{ step }}</sup></span>
          <span>{{ m }} × {{ p }} 结果矩阵</span>
          <span class="tc-matrix-index">i 行 · j 列</span>
        </figcaption>
        <div class="tc-matrix-scroll">
          <table class="tc-matrix">
            <thead>
              <tr>
                <th scope="col" class="tc-corner">i ＼ j</th>
                <th v-for="jj in p" :key="jj" scope="col">j={{ jj }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(row, i) in partial" :key="`C-${i}`">
                <th scope="row">i={{ i + 1 }}</th>
                <td v-for="(value, j) in row" :key="`C-${i}-${j}`" class="is-result">
                  {{ value }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </figure>
    </div>

    <p class="tc-footnote">
      运算次数按朴素算法统计；矩阵元素由固定种子的确定性伪随机数生成，仅用于观察收缩结构。
      当 <em>n</em> = 1 时不需要加法。
    </p>
  </section>
</template>

<style scoped>
.tc-lab {
  margin: 1.75rem 0 2.5rem;
  padding: 1.25rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 0.9rem;
  background:
    radial-gradient(circle at 100% 0%, color-mix(in srgb, var(--vp-c-brand-1) 12%, transparent), transparent 38%),
    var(--vp-c-bg-soft);
  box-shadow: 0 0.75rem 2rem rgb(15 23 42 / 0.06);
}

.tc-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
}

.tc-kicker {
  margin: 0 0 0.35rem;
  color: var(--vp-c-brand-1);
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.tc-head h3 {
  margin: 0;
  font-size: 1.15rem;
  font-weight: 700;
  line-height: 1.4;
}

.tc-lede {
  margin: 0.55rem 0 0;
  color: var(--vp-c-text-2);
  font-size: 0.88rem;
  line-height: 1.7;
}

.tc-lab em {
  font-family: var(--vp-font-family-mono);
  font-style: normal;
  font-weight: 700;
}

.tc-inline-formula {
  white-space: nowrap;
}

.tc-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem 1.25rem;
  margin-top: 1.15rem;
}

.tc-dim {
  display: flex;
  align-items: center;
  gap: 0.55rem;
  color: var(--vp-c-text-2);
  font-size: 0.85rem;
  font-weight: 600;
}

.tc-stepper {
  display: inline-flex;
  overflow: hidden;
  align-items: center;
  border: 1px solid var(--vp-c-divider);
  border-radius: 0.45rem;
  background: var(--vp-c-bg);
}

.tc-stepper button {
  width: 1.9rem;
  height: 1.9rem;
  color: var(--vp-c-text-1);
  font-size: 1rem;
  transition: background-color 0.15s ease;
}

.tc-stepper button:hover {
  background: var(--vp-c-brand-soft);
}

.tc-stepper input {
  width: 2.3rem;
  height: 1.9rem;
  border: 0;
  border-right: 1px solid var(--vp-c-divider);
  border-left: 1px solid var(--vp-c-divider);
  background: transparent;
  color: var(--vp-c-text-1);
  font: inherit;
  font-weight: 700;
  text-align: center;
  appearance: textfield;
}

.tc-stepper input::-webkit-inner-spin-button,
.tc-stepper input::-webkit-outer-spin-button {
  margin: 0;
  appearance: none;
}

.tc-stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0.7rem;
  margin-top: 1.15rem;
}

.tc-stat {
  display: flex;
  min-height: 5.2rem;
  flex-direction: column;
  justify-content: center;
  padding: 0.7rem 0.85rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 0.65rem;
  background: color-mix(in srgb, var(--vp-c-bg) 78%, transparent);
}

.tc-stat-label {
  color: var(--vp-c-text-3);
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.02em;
}

.tc-stat strong {
  margin-top: 0.15rem;
  color: var(--vp-c-brand-1);
  font-size: 1.45rem;
  line-height: 1.25;
}

.tc-stat small {
  margin-top: 0.1rem;
  color: var(--vp-c-text-3);
  font-size: 0.68rem;
}

.tc-formulas {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem 1.5rem;
  align-items: center;
  margin-top: 1rem;
  padding: 0.6rem 0.9rem;
  border-left: 3px solid var(--vp-c-brand-1);
  border-radius: 0 0.4rem 0.4rem 0;
  background: color-mix(in srgb, var(--vp-c-brand-1) 7%, transparent);
  overflow-x: auto;
  font-size: 0.95rem;
}

.tc-formula--step {
  color: var(--vp-c-text-2);
  font-size: 0.88rem;
}

.tc-stepper-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  align-items: center;
  margin-top: 0.95rem;
}

.tc-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 2rem;
  padding: 0.3rem 0.75rem;
  border: 1px solid var(--vp-c-brand-1);
  border-radius: 0.45rem;
  background: var(--vp-c-brand-1);
  color: #fff;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition:
    transform 0.12s ease,
    opacity 0.12s ease;
}

.tc-button:hover:not(:disabled) {
  transform: translateY(-1px);
}

.tc-button:disabled {
  cursor: not-allowed;
  opacity: 0.4;
}

.tc-button--ghost {
  background: transparent;
  color: var(--vp-c-brand-1);
}

.tc-step-note {
  color: var(--vp-c-text-2);
  font-size: 0.78rem;
  line-height: 1.5;
}

.tc-step-note strong {
  color: var(--vp-c-text-1);
}

.tc-matrices {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.75rem;
  margin-top: 1rem;
}

.tc-matrix-card {
  min-width: 0;
  margin: 0;
  padding: 0.7rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 0.65rem;
  background: var(--vp-c-bg);
}

.tc-matrix-card--result {
  border-color: color-mix(in srgb, var(--vp-c-brand-1) 45%, var(--vp-c-divider));
  background: color-mix(in srgb, var(--vp-c-brand-1) 4%, var(--vp-c-bg));
}

.tc-matrix-card figcaption {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem 0.5rem;
  align-items: baseline;
  margin-bottom: 0.5rem;
  color: var(--vp-c-text-2);
  font-size: 0.72rem;
}

.tc-matrix-name {
  color: var(--vp-c-text-1);
  font-family: var(--vp-font-family-mono);
  font-size: 0.9rem;
  font-weight: 700;
}

.tc-matrix-index {
  color: var(--vp-c-text-3);
}

.tc-matrix-scroll {
  overflow-x: auto;
  padding-bottom: 0.1rem;
}

.tc-matrix {
  width: 100%;
  border-collapse: collapse;
  font-family: var(--vp-font-family-mono);
  font-size: 0.75rem;
  font-variant-numeric: tabular-nums;
}

.tc-matrix th,
.tc-matrix td {
  min-width: 2.1rem;
  padding: 0.32rem 0.28rem;
  border: 1px solid var(--vp-c-divider);
  text-align: center;
  white-space: nowrap;
  transition: background-color 0.15s ease;
}

.tc-matrix thead th {
  color: var(--vp-c-text-3);
  font-weight: 500;
}

.tc-matrix tbody th {
  color: var(--vp-c-text-3);
  font-weight: 500;
}

.tc-corner {
  color: var(--vp-c-text-3);
  font-weight: 600 !important;
}

.tc-matrix th.is-next,
.tc-matrix td.is-next {
  background: color-mix(in srgb, #f59e0b 24%, transparent);
  color: var(--vp-c-text-1);
  font-weight: 700;
}

.tc-matrix td.is-result {
  background: color-mix(in srgb, var(--vp-c-brand-1) 9%, transparent);
  color: var(--vp-c-text-1);
  font-weight: 700;
}

.tc-footnote {
  margin: 0.85rem 0 0;
  color: var(--vp-c-text-3);
  font-size: 0.72rem;
  line-height: 1.65;
}

@media (max-width: 860px) {
  .tc-stats {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .tc-matrices {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 520px) {
  .tc-lab {
    padding: 0.85rem;
  }

  .tc-head {
    flex-direction: column;
  }

  .tc-stats {
    grid-template-columns: 1fr;
  }
}
</style>
