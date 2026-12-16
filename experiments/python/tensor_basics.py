#!/usr/bin/env python3
"""Minimal, dependency-free experiments for Volume 1, Chapter 1.

The script illustrates:
* the product-dimension formula for tensor products;
* that a 2 x 2 identity matrix has rank two and is not a simple tensor;
* the difference between an all-ones matrix (rank one) and the identity.

Run:
    python experiments/python/tensor_basics.py
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import prod

Matrix = list[list[Fraction]]


def tensor_basis(dims: tuple[int, ...]) -> list[tuple[int, ...]]:
    """Return all multi-indices of the standard product basis, in lexicographic order."""
    if not dims or any(d <= 0 for d in dims):
        raise ValueError("dims must be a nonempty tuple of positive integers")
    return list(product(*(range(d) for d in dims)))


def rank_over_q(matrix: list[list[int]] | Matrix) -> int:
    """Compute the exact rank of a matrix over Q by fraction Gaussian elimination."""
    if not matrix:
        return 0
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("matrix must be rectangular")
    rows: Matrix = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    for col in range(width):
        pivot = next((r for r in range(rank, len(rows)) if rows[r][col] != 0), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pivot_value = rows[rank][col]
        rows[rank] = [value / pivot_value for value in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def is_simple_matrix(matrix: list[list[int]] | Matrix) -> bool:
    """A nonzero matrix is simple (a pure tensor of two vectors) iff its rank is one."""
    return bool(matrix) and bool(matrix[0]) and rank_over_q(matrix) == 1


def main() -> None:
    print("== Tensor product dimensions ==")
    for dims in [(2,), (2, 2), (2, 3), (2, 2, 2)]:
        indices = tensor_basis(dims)
        print(f"dims={dims}: dimension={prod(dims)}, product basis size={len(indices)}")
        if len(indices) <= 6:
            print("  basis:", ", ".join(str(index) for index in indices))

    print("\n== Rank-one or not? ==")
    identity = [[1, 0], [0, 1]]
    ones = [[1, 1], [1, 1]]
    diagonal_3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    for name, matrix in [("I_2", identity), ("all-ones 2x2", ones), ("I_3", diagonal_3)]:
        print(
            f"{name}: rank={rank_over_q(matrix)}, "
            f"simple tensor={is_simple_matrix(matrix)}"
        )

    print("\n== 2x2x2 agreement tensor ==")
    # Coordinates are indexed by (i, j, k) with i = j = k.
    slices = []
    for k in range(2):
        slices.append([[int(i == j == k) for j in range(2)] for i in range(2)])
    for k, slice_matrix in enumerate(slices):
        print(f"k={k + 1}: {slice_matrix}")
    print("nonzero coordinates:", [(i, i, i) for i in range(2)])


if __name__ == "__main__":
    main()
