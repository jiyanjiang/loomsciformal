import Mathlib.Data.Complex.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Matrix.Notation
import Mathlib.Tactic

/-!
# Two-mode Fock space and CAR

A minimal finite-dimensional Fock space for two spinless fermionic modes.

Basis order:

`|00>, |10>, |01>, |11>`.

The file defines creation and annihilation matrices and checks the canonical
anticommutation relations (CAR) by explicit matrix computation.  This is a
finite-dimensional infrastructure layer, not a thermodynamic-limit or
field-theoretic construction.
-/

open Matrix

noncomputable section

namespace LoomSciPhys

set_option maxHeartbeats 800000
set_option linter.unnecessarySeqFocus false
set_option linter.unusedTactic false
set_option linter.unreachableTactic false

/-- Four-dimensional two-mode Fock space. -/
abbrev FockState := Fin 4 → ℂ

/-- Annihilation operator for mode 0. -/
def annihilate0 : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.of fun i j =>
    if i = 0 ∧ j = 1 then 1 else if i = 2 ∧ j = 3 then 1 else 0

/-- Annihilation operator for mode 1. -/
def annihilate1 : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.of fun i j =>
    if i = 0 ∧ j = 2 then 1 else if i = 1 ∧ j = 3 then -1 else 0

/-- Creation operator for mode 0. -/
def create0 : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.of fun i j =>
    if i = 1 ∧ j = 0 then 1 else if i = 3 ∧ j = 2 then 1 else 0

/-- Creation operator for mode 1. -/
def create1 : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.of fun i j =>
    if i = 2 ∧ j = 0 then 1 else if i = 3 ∧ j = 1 then -1 else 0

/-- Number operator for mode 0. -/
def number0 : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.of fun i j =>
    if i = j then if i = 1 ∨ i = 3 then 1 else 0 else 0

/-- Number operator for mode 1. -/
def number1 : Matrix (Fin 4) (Fin 4) ℂ :=
  Matrix.of fun i j =>
    if i = j then if i = 2 ∨ i = 3 then 1 else 0 else 0

/-- Fock vacuum `|00>`. -/
def fockVacuum : FockState := Pi.single 0 1

/-- `thm-fock-car-creation-annihilation`: the canonical creation–annihilation
anticommutators. -/
theorem car_creation_annihilation :
    annihilate0 * create0 + create0 * annihilate0 = 1 ∧
    annihilate1 * create1 + create1 * annihilate1 = 1 ∧
    annihilate0 * create1 + create1 * annihilate0 = 0 ∧
    annihilate1 * create0 + create0 * annihilate1 = 0 := by
  constructor
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [annihilate0, create0, Matrix.mul_apply, Fin.sum_univ_four,
        Matrix.of_apply]
  constructor
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [annihilate1, create1, Matrix.mul_apply, Fin.sum_univ_four,
        Matrix.of_apply]
  constructor
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [annihilate0, create1, Matrix.mul_apply, Fin.sum_univ_four,
        Matrix.of_apply]
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [annihilate1, create0, Matrix.mul_apply, Fin.sum_univ_four,
        Matrix.of_apply]

/-- `thm-fock-car-creation-creation`: creation operators anticommute. -/
theorem car_creation_creation :
    create0 * create1 + create1 * create0 = 0 ∧
    create0 * create0 + create0 * create0 = 0 ∧
    create1 * create1 + create1 * create1 = 0 := by
  constructor
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [create0, create1, Matrix.mul_apply, Fin.sum_univ_four,
        Matrix.of_apply]
  constructor
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [create0, Matrix.mul_apply, Fin.sum_univ_four, Matrix.of_apply]
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [create1, Matrix.mul_apply, Fin.sum_univ_four, Matrix.of_apply]

/-- `thm-fock-car-annihilation-annihilation`: annihilation operators
anticommute. -/
theorem car_annihilation_annihilation :
    annihilate0 * annihilate1 + annihilate1 * annihilate0 = 0 ∧
    annihilate0 * annihilate0 + annihilate0 * annihilate0 = 0 ∧
    annihilate1 * annihilate1 + annihilate1 * annihilate1 = 0 := by
  constructor
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [annihilate0, annihilate1, Matrix.mul_apply, Fin.sum_univ_four,
        Matrix.of_apply]
  constructor
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [annihilate0, Matrix.mul_apply, Fin.sum_univ_four, Matrix.of_apply]
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [annihilate1, Matrix.mul_apply, Fin.sum_univ_four, Matrix.of_apply]

/-- `thm-fock-vacuum`: the vacuum is annihilated by both modes. -/
theorem vacuum_annihilated :
    annihilate0 *ᵥ fockVacuum = 0 ∧ annihilate1 *ᵥ fockVacuum = 0 := by
  constructor
  · ext i <;> fin_cases i <;>
      simp [annihilate0, fockVacuum, Matrix.mulVec, Matrix.dotProduct,
        Fin.sum_univ_four, Matrix.of_apply]
  · ext i <;> fin_cases i <;>
      simp [annihilate1, fockVacuum, Matrix.mulVec, Matrix.dotProduct,
        Fin.sum_univ_four, Matrix.of_apply]

/-- `thm-fock-number`: the number operators are diagonal in the occupation
basis. -/
theorem number_operators :
    create0 * annihilate0 = number0 ∧
    create1 * annihilate1 = number1 := by
  constructor
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [create0, annihilate0, number0, Matrix.mul_apply, Fin.sum_univ_four,
        Matrix.of_apply]
  · ext i j <;> fin_cases i <;> fin_cases j <;>
      simp [create1, annihilate1, number1, Matrix.mul_apply, Fin.sum_univ_four,
        Matrix.of_apply]

end LoomSciPhys
