from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON_EXPERIMENTS = ROOT / "experiments" / "python"
sys.path.insert(0, str(PYTHON_EXPERIMENTS))

import tensor_basics  # noqa: E402
import tensor_contraction  # noqa: E402


class TensorBasicsTests(unittest.TestCase):
    def test_product_basis_dimension(self) -> None:
        self.assertEqual(len(tensor_basics.tensor_basis((2, 3))), 6)
        self.assertEqual(len(tensor_basics.tensor_basis((2, 2, 2))), 8)
        self.assertEqual(tensor_basics.tensor_basis((2, 3))[0], (0, 0))
        self.assertEqual(tensor_basics.tensor_basis((2, 3))[-1], (1, 2))

    def test_rejects_bad_dimensions(self) -> None:
        with self.assertRaises(ValueError):
            tensor_basics.tensor_basis(())
        with self.assertRaises(ValueError):
            tensor_basics.tensor_basis((2, 0))

    def test_identity_and_rank_one(self) -> None:
        self.assertEqual(tensor_basics.rank_over_q([[1, 0], [0, 1]]), 2)
        self.assertFalse(tensor_basics.is_simple_matrix([[1, 0], [0, 1]]))
        self.assertTrue(tensor_basics.is_simple_matrix([[1, 2], [2, 4]]))
        self.assertEqual(tensor_basics.rank_over_q([[1, 2], [2, 4]]), 1)

    def test_zero_matrix_is_not_simple(self) -> None:
        self.assertFalse(tensor_basics.is_simple_matrix([[0, 0], [0, 0]]))

    def test_agreement_tensor_slices(self) -> None:
        slices = [
            [[int(i == j == k) for j in range(2)] for i in range(2)]
            for k in range(2)
        ]
        self.assertEqual(slices[0], [[1, 0], [0, 0]])
        self.assertEqual(slices[1], [[0, 0], [0, 1]])


class TensorContractionTests(unittest.TestCase):
    def test_default_generator_matches_ts_lab(self) -> None:
        A = tensor_contraction.generate_matrix(2, 3, 7)
        B = tensor_contraction.generate_matrix(3, 2, 108)
        self.assertEqual(A, [[-1, -1, 0], [0, -4, -4]])
        self.assertEqual(B, [[3, 0], [-2, 0], [3, -1]])

    def test_default_contraction(self) -> None:
        A = tensor_contraction.generate_matrix(2, 3, 7)
        B = tensor_contraction.generate_matrix(3, 2, 108)
        C = tensor_contraction.contract(A, B)
        self.assertEqual(C, [[-1, 0], [-4, 4]])

    def test_counts_default(self) -> None:
        self.assertEqual(tensor_contraction.contraction_counts(2, 3, 2), (12, 8))

    def test_counts_n_equals_one(self) -> None:
        self.assertEqual(tensor_contraction.contraction_counts(2, 1, 3), (6, 0))

    def test_manual_2x2_contraction(self) -> None:
        C = tensor_contraction.contract([[1, 2], [3, 4]], [[5, 6], [7, 8]])
        self.assertEqual(C, [[19, 22], [43, 50]])

    def test_incompatible_shapes(self) -> None:
        with self.assertRaises(ValueError):
            tensor_contraction.contract([[1, 2]], [[1, 2]])
        with self.assertRaises(ValueError):
            tensor_contraction.contract([], [])

    def test_rectangular_contraction_counts(self) -> None:
        A = tensor_contraction.generate_matrix(2, 4, 1)
        B = tensor_contraction.generate_matrix(4, 3, 2)
        C = tensor_contraction.contract(A, B)
        self.assertEqual((len(C), len(C[0])), (2, 3))
        self.assertEqual(tensor_contraction.contraction_counts(2, 4, 3), (24, 18))


if __name__ == "__main__":
    unittest.main()
