import Erdos778.CliqueGameLargeCliqueNumber.Main
/-!
Bridge for reader submission bx9bt3 (Erdős #778, related question), erdos tick 26 December 2026.

1. The five definitions below are Formal Conjectures' (FormalConjectures/ErdosProblems/778.lean,
   repository commit 685248b of 25 December 2026; the file last changed at 8ff7488), copied with their
   doc comments removed. `check_defs.py` compares them with that file.
2. `aliceWinsClique_top_iff`: the submitter's game on a general finite board H, specialised to the
   complete graph on `Fin n`, is exactly Formal Conjectures' `AliceWinsClique n`.
3. `every_clique_number_from_five`: for every r ≥ 5 there is a finite board with clique number exactly r
   on which Alice wins (the submission's Corollary 2, which the submitter's Lean does not state).
-/
namespace FC778

abbrev boardEdges (n : ℕ) : Finset (Sym2 (Fin n)) := (⊤ : SimpleGraph (Fin n)).edgeFinset

def FirstWins (n p q : ℕ) (win : Finset (Sym2 (Fin n)) → Finset (Sym2 (Fin n)) → Prop) :
    ℕ → Bool → Finset (Sym2 (Fin n)) → Finset (Sym2 (Fin n)) → Prop
  | 0, _, red, blue => win red blue
  | fuel + 1, firstToMove, red, blue =>
    let free := boardEdges n \ (red ∪ blue)
    if free = ∅ then win red blue
    else if firstToMove then
      ∃ S ⊆ free, S.card = min p free.card ∧ FirstWins n p q win fuel false (red ∪ S) blue
    else
      ∀ S ⊆ free, S.card = min q free.card → FirstWins n p q win fuel true red (blue ∪ S)

def BiasedFirstWins (n p q : ℕ)
    (win : Finset (Sym2 (Fin n)) → Finset (Sym2 (Fin n)) → Prop) : Prop :=
  FirstWins n p q win (boardEdges n).card true ∅ ∅

abbrev graphOf {n : ℕ} (s : Finset (Sym2 (Fin n))) : SimpleGraph (Fin n) :=
  SimpleGraph.fromEdgeSet (s : Set (Sym2 (Fin n)))

def AliceWinsClique (n : ℕ) : Prop :=
  BiasedFirstWins n 1 1 fun red blue ↦ (graphOf blue).cliqueNum < (graphOf red).cliqueNum

open Erdos778.CliqueGameLargeCliqueNumber in
theorem board_eq (n : ℕ) :
    Erdos778.CliqueGameLargeCliqueNumber.boardEdges (⊤ : SimpleGraph (Fin n)) = boardEdges n := by
  ext e; simp [Erdos778.CliqueGameLargeCliqueNumber.boardEdges, boardEdges]

/-- The two step functions agree on K_n (the submitter's uses classical decidability instances,
which `congr!` identifies with the computable ones). -/
theorem firstWins_iff (n p q : ℕ) (win : Finset (Sym2 (Fin n)) → Finset (Sym2 (Fin n)) → Prop) :
    ∀ fuel f red blue,
      Erdos778.CliqueGameLargeCliqueNumber.FirstWins (⊤ : SimpleGraph (Fin n)) p q win fuel f red blue
        ↔ FirstWins n p q win fuel f red blue := by
  intro fuel
  induction fuel with
  | zero => intro f red blue; simp [Erdos778.CliqueGameLargeCliqueNumber.FirstWins, FirstWins]
  | succ k ih =>
    intro f red blue
    simp only [Erdos778.CliqueGameLargeCliqueNumber.FirstWins, FirstWins, board_eq, ih]
    congr!

/-- On the board K_n the submitter's game is Formal Conjectures' game. -/
theorem aliceWinsClique_top_iff (n : ℕ) :
    Erdos778.CliqueGameLargeCliqueNumber.AliceWinsClique (⊤ : SimpleGraph (Fin n)) ↔ AliceWinsClique n := by
  unfold Erdos778.CliqueGameLargeCliqueNumber.AliceWinsClique AliceWinsClique Erdos778.CliqueGameLargeCliqueNumber.BiasedFirstWins BiasedFirstWins
  rw [board_eq]
  exact firstWins_iff n 1 1 _ _ true ∅ ∅

/-- Corollary 2 of the submission: every clique number r ≥ 5 is realised by a finite board on which
Alice, moving first, wins the clique game (take G = K_(r-3) in the submitter's theorem). -/
theorem every_clique_number_from_five (r : ℕ) (hr : 5 ≤ r) :
    ∃ (W : Type) (_ : Fintype W) (H : SimpleGraph W),
      H.cliqueNum = r ∧ Erdos778.CliqueGameLargeCliqueNumber.AliceWinsClique H := by
  obtain ⟨W, i, H, _, h1, h2⟩ :=
    Erdos778.CliqueGameLargeCliqueNumber.exists_aliceWinsClique (⊤ : SimpleGraph (Fin (r - 3))) (by simp; omega)
  exact ⟨W, i, H, by rw [h1]; simp; omega, h2⟩

#print axioms aliceWinsClique_top_iff
#print axioms every_clique_number_from_five

namespace Controls
/-! Each control must FAIL to compile (errors expected below this line only). -/

/-- (a) Tampered win condition (ties go to Alice): the same proof must not go through. -/
def AliceWinsCliqueTies (n : ℕ) : Prop :=
  BiasedFirstWins n 1 1 fun red blue ↦ (graphOf blue).cliqueNum ≤ (graphOf red).cliqueNum
theorem bad_bridge (n : ℕ) :
    Erdos778.CliqueGameLargeCliqueNumber.AliceWinsClique (⊤ : SimpleGraph (Fin n)) ↔ AliceWinsCliqueTies n := by
  unfold Erdos778.CliqueGameLargeCliqueNumber.AliceWinsClique AliceWinsCliqueTies Erdos778.CliqueGameLargeCliqueNumber.BiasedFirstWins BiasedFirstWins
  rw [board_eq]
  exact firstWins_iff n 1 1 _ _ true ∅ ∅

/-- (b) The same derivation at r = 4 must fail (it needs a clique number ≥ 2 for G = K_(r-3)). -/
theorem bad_four : ∃ (W : Type) (_ : Fintype W) (H : SimpleGraph W),
    H.cliqueNum = 4 ∧ Erdos778.CliqueGameLargeCliqueNumber.AliceWinsClique H := by
  obtain ⟨W, i, H, _, h1, h2⟩ :=
    Erdos778.CliqueGameLargeCliqueNumber.exists_aliceWinsClique (⊤ : SimpleGraph (Fin (4 - 3))) (by simp; omega)
  exact ⟨W, i, H, by rw [h1]; simp; omega, h2⟩

/-- (c) Clique number off by one: r + 1 instead of r must fail. -/
theorem bad_shift (r : ℕ) (hr : 5 ≤ r) :
    ∃ (W : Type) (_ : Fintype W) (H : SimpleGraph W),
      H.cliqueNum = r + 1 ∧ Erdos778.CliqueGameLargeCliqueNumber.AliceWinsClique H := by
  obtain ⟨W, i, H, _, h1, h2⟩ :=
    Erdos778.CliqueGameLargeCliqueNumber.exists_aliceWinsClique (⊤ : SimpleGraph (Fin (r - 3))) (by simp; omega)
  exact ⟨W, i, H, by rw [h1]; simp; omega, h2⟩
end Controls
end FC778
