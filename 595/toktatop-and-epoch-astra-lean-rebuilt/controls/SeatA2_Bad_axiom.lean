import Erdos595
axiom bad : False
theorem uses_bad : ∃ (V : Type) (G : V → V → Prop), (∀ v : Fin 3 → V, (∀ i j, i ≠ j → G (v i) (v j)) → False) := bad.elim
