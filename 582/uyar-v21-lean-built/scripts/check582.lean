import Folkman
-- Seat U, 2026-12-07: read the endpoint and restate it in our own words, core Lean only.
#check @Folkman.Solution.fe334_record
#print Folkman.FolkmanUpper
#print Folkman.SimpleGraph
#print Folkman.K4Free
#print Folkman.ArrowsTriangles
#print Folkman.HasMonoTriangle
#print axioms Folkman.Solution.fe334_record

/-- Ours: a loopless symmetric graph on exactly 652 vertices, no four pairwise adjacent vertices,
and every 2-colouring of its EDGES (values off edges ignored; symmetric on edges only) has a
triangle whose three edges have one colour. -/
theorem seatU_statement : ∃ adj : Fin 652 → Fin 652 → Prop,
    (∀ u v, adj u v → adj v u) ∧ (∀ v, ¬ adj v v) ∧
    (∀ a b c d, adj a b → adj a c → adj a d → adj b c → adj b d → adj c d → False) ∧
    (∀ c : Fin 652 → Fin 652 → Bool, (∀ u v, adj u v → c u v = c v u) →
      ∃ a b d, adj a b ∧ adj b d ∧ adj a d ∧ c a b = c b d ∧ c b d = c a d) := by
  obtain ⟨G, hK, hA⟩ := Folkman.Solution.fe334_record
  refine ⟨G.adj, G.symm, G.loopless, fun a b c d h1 h2 h3 h4 h5 h6 => hK a b c d h1 h2 h3 h4 h5 h6, ?_⟩
  intro c hc
  classical
  let col : Fin 652 → Fin 652 → Bool := fun u v => if G.adj u v then c u v else false
  have hcol : ∀ u v, col u v = if G.adj u v then c u v else false := fun _ _ => rfl
  have hs : ∀ u v, col u v = col v u := by
    intro u v
    rw [hcol, hcol]
    by_cases h : G.adj u v
    · rw [if_pos h, if_pos (G.symm u v h)]; exact hc u v h
    · have h' : ¬ G.adj v u := fun h'' => h (G.symm v u h'')
      rw [if_neg h, if_neg h']
  obtain ⟨a, b, d, k, h1, h2, h3, e1, e2, e3⟩ := hA col hs
  rw [hcol, if_pos h1] at e1; rw [hcol, if_pos h2] at e2; rw [hcol, if_pos h3] at e3
  exact ⟨a, b, d, h1, h2, h3, e1.trans e2.symm, e2.trans e3.symm⟩

#print axioms seatU_statement

-- negative control: the same proof must NOT give 651 vertices
example : Folkman.FolkmanUpper 651 := Folkman.Solution.fe334_record
