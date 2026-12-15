import Erdos595
-- fully qualified restatement: every name forced to the Init core declaration
example : ∃ (V : Type) (G : V → V → Prop),
      (¬ ∃ f : V → _root_.Nat, _root_.Function.Injective f) ∧
      (∀ x y, G x y → G y x) ∧ (∀ x, ¬ G x x) ∧
      (∀ v : _root_.Fin 4 → V, (∀ i j, i ≠ j → G (v i) (v j)) → _root_.False) ∧
      ¬ ∃ R : _root_.Nat → V → V → Prop,
        (∀ n x y z, R n x y → R n y z → R n x z → _root_.False) ∧
        (∀ x y, G x y → ∃ n, R n x y) := _root_.erdos_595
set_option pp.fullNames true in
#check @_root_.erdos_595
