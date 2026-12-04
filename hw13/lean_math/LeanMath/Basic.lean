import Mathlib.Tactic

set_option linter.style.header false
set_option linter.style.whitespace false

theorem even_add_even (a b : ℤ) (ha : Even a) (hb : Even b) : Even (a + b) := by
  rcases ha with ⟨k, hk⟩
  rcases hb with ⟨l, hl⟩
  use k + l
  rw [hk, hl]
  ring