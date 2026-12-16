export type Matrix = number[][]

/**
 * Deterministic small-integer matrix generator for the interactive lab.
 * It is intentionally not cryptographic: the same seed always yields the
 * same matrix, so screenshots, exercises and tests stay reproducible.
 */
export function generateMatrix(rows: number, cols: number, seed: number): Matrix {
  let state = (seed >>> 0) || 1
  const matrix: Matrix = []
  for (let i = 0; i < rows; i += 1) {
    const row: number[] = []
    for (let j = 0; j < cols; j += 1) {
      state = (Math.imul(state, 1664525) + 1013904223) >>> 0
      row.push((state % 9) - 4)
    }
    matrix.push(row)
  }
  return matrix
}

/**
 * Contract A (m x n) with B (n x p) over the shared index k.
 * C_{ij} = sum_k A_{ik} B_{kj}.
 */
export function contractPartially(A: Matrix, B: Matrix, steps: number): Matrix {
  const m = A.length
  const p = B[0]?.length ?? 0
  const limit = Math.min(steps, A[0]?.length ?? 0, B.length)
  const C: Matrix = Array.from({ length: m }, () => Array<number>(p).fill(0))
  for (let i = 0; i < m; i += 1) {
    for (let k = 0; k < limit; k += 1) {
      for (let j = 0; j < p; j += 1) {
        C[i][j] += A[i][k] * B[k][j]
      }
    }
  }
  return C
}

export function contractionCounts(m: number, n: number, p: number): {
  multiplications: number
  additions: number
} {
  return {
    multiplications: m * n * p,
    additions: m * p * Math.max(0, n - 1),
  }
}

export function clampDimension(value: number, min = 1, max = 6): number {
  if (!Number.isFinite(value)) return min
  return Math.min(max, Math.max(min, Math.trunc(value)))
}
