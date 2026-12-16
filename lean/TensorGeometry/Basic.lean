namespace TensorGeometry

/-- A 3-way tensor of format `d × d × d` with natural-number entries. -/
abbrev Tensor3 (d : Nat) := Fin d → Fin d → Fin d → Nat

/-- The shared-label tensor: 1 on the diagonal and 0 elsewhere. -/
def sharedLabel (d : Nat) : Tensor3 d :=
  fun i j k => if i = j ∧ j = k then 1 else 0

@[simp] theorem sharedLabel_on_diagonal (d : Nat) (i : Fin d) :
    sharedLabel d i i i = 1 := by
  simp [sharedLabel]

theorem sharedLabel_off_diagonal (d : Nat) {i j k : Fin d}
    (h : ¬ (i = j ∧ j = k)) : sharedLabel d i j k = 0 := by
  simp [sharedLabel, h]

end TensorGeometry
