#!/usr/bin/env python3
"""Contract a matrix A (m x n) with a matrix B (n x p) over the shared index.

This is the Python counterpart of the interactive lab in
``experiments/interactive/TensorContractionLab.vue``. Both use the same
deterministic small-integer generator, so the displayed matrices can be
reproduced exactly.

Run:
    python experiments/python/tensor_contraction.py
    python experiments/python/tensor_contraction.py 2 3 2
"""

from __future__ import annotations

import argparse

Matrix = list[list[int]]


def generate_matrix(rows: int, cols: int, seed: int) -> Matrix:
    """Deterministic generator matching the TypeScript interactive lab."""
    state = (seed & 0xFFFFFFFF) or 1
    matrix: Matrix = []
    for _ in range(rows):
        row: list[int] = []
        for _ in range(cols):
            state = (state * 1664525 + 1013904223) & 0xFFFFFFFF
            row.append(state % 9 - 4)
        matrix.append(row)
    return matrix


def contract(A: Matrix, B: Matrix) -> Matrix:
    """Return C with C[i][j] = sum_k A[i][k] * B[k][j]."""
    if not A or not B or not A[0] or not B[0]:
        raise ValueError("A and B must be nonempty rectangular matrices")
    if len(A[0]) != len(B):
        raise ValueError("A's columns must equal B's rows (shared index k)")
    if any(len(row) != len(A[0]) for row in A) or any(len(row) != len(B[0]) for row in B):
        raise ValueError("A and B must be rectangular")
    m, n, p = len(A), len(A[0]), len(B[0])
    C = [[0] * p for _ in range(m)]
    for i in range(m):
        for k in range(n):
            for j in range(p):
                C[i][j] += A[i][k] * B[k][j]
    return C


def contraction_counts(m: int, n: int, p: int) -> tuple[int, int]:
    """Return (scalar multiplications, scalar additions) for naive contraction."""
    return m * n * p, m * p * max(n - 1, 0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("m", nargs="?", type=int, default=2, help="size of external index i")
    parser.add_argument("n", nargs="?", type=int, default=3, help="size of shared index k")
    parser.add_argument("p", nargs="?", type=int, default=2, help="size of external index j")
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    if not (1 <= args.m <= 6 and 1 <= args.n <= 6 and 1 <= args.p <= 6):
        parser.error("m, n, p must be between 1 and 6")

    A = generate_matrix(args.m, args.n, args.seed)
    B = generate_matrix(args.n, args.p, args.seed + 101)
    C = contract(A, B)
    multiplications, additions = contraction_counts(args.m, args.n, args.p)

    print("A =")
    for row in A:
        print(" ", row)
    print("B =")
    for row in B:
        print(" ", row)
    print("C = A @ B =")
    for row in C:
        print(" ", row)
    print(f"result shape: {args.m} x {args.p}")
    print(f"scalar multiplications: {multiplications} ({args.m} x {args.n} x {args.p})")
    print(
        f"scalar additions: {additions} "
        f"({args.m} x {args.p} x max({args.n} - 1, 0))"
    )


if __name__ == "__main__":
    main()
