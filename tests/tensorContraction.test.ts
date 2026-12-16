import test from 'node:test'
import assert from 'node:assert/strict'
import {
  clampDimension,
  contractionCounts,
  contractPartially,
  generateMatrix,
} from '../experiments/interactive/tensorContraction.ts'

test('default generator matches the Python experiment', () => {
  assert.deepEqual(generateMatrix(2, 3, 7), [
    [-1, -1, 0],
    [0, -4, -4],
  ])
  assert.deepEqual(generateMatrix(3, 2, 108), [
    [3, 0],
    [-2, 0],
    [3, -1],
  ])
})

test('default contraction produces the expected result', () => {
  const A = generateMatrix(2, 3, 7)
  const B = generateMatrix(3, 2, 108)
  assert.deepEqual(contractPartially(A, B, 3), [
    [-1, 0],
    [-4, 4],
  ])
})

test('partial contraction follows the selected k slices', () => {
  const A = generateMatrix(2, 3, 7)
  const B = generateMatrix(3, 2, 108)
  assert.deepEqual(contractPartially(A, B, 0), [
    [0, 0],
    [0, 0],
  ])
  assert.deepEqual(contractPartially(A, B, 1), [
    [-3, 0],
    [0, 0],
  ])
  assert.deepEqual(contractPartially(A, B, 2), [
    [-1, 0],
    [8, 0],
  ])
  assert.deepEqual(contractPartially(A, B, 3), [
    [-1, 0],
    [-4, 4],
  ])
})

test('operation counts match m*n*p and m*p*(n-1)', () => {
  assert.deepEqual(contractionCounts(2, 3, 2), { multiplications: 12, additions: 8 })
  assert.deepEqual(contractionCounts(2, 1, 3), { multiplications: 6, additions: 0 })
  assert.deepEqual(contractionCounts(4, 5, 3), { multiplications: 60, additions: 48 })
})

test('dimension clamping keeps controls between 1 and 6', () => {
  assert.equal(clampDimension(0), 1)
  assert.equal(clampDimension(9), 6)
  assert.equal(clampDimension(3.9), 3)
  assert.equal(clampDimension(Number.NaN), 1)
})
