import TwinPrimes.MaynardS2Lemma53

/-!
# Removing the coprimality restriction `Σ'` in Maynard's `S₂` main term (exact part)

Maynard, *Small gaps between primes* (arXiv:1311.4600v3), proof of Lemma 5.2, (5.18)–(5.26).
The main term of (5.18) is a restricted sum `Σ'` over pairs `d, e` with `W, [d_1,e_1], …,
[d_k,e_k]` pairwise coprime. Maynard keeps only the conditions `(dᵢ, eⱼ) = 1`, `i ≠ j` (the
others follow from the support of `λ`), detects them by `∑_{s_{i,j} ∣ (dᵢ,eⱼ)} μ(s_{i,j})`,
obtains (5.22) and, after (5.23), (5.24); the `s = 1` term is the diagonal form and the `s ≠ 1`
terms are bounded in (5.25). This file proves, on the box `{1..R}^k`, for general `k`, over `ℚ`:

* `sigmaPrime_eq_s2Restr`: on Maynard's support (`(dᵢ, W) = 1`, `(dᵢ, dⱼ) = 1`) the literal `Σ'`
  equals the form `s2Restr` restricted only by `(dᵢ, eⱼ) = 1`, `i ≠ j`.
* `maynard_S2_coprime_mobius`: `s2Restr = ∑_{s ∈ {1..R}^{k(k-1)}} sTerm s` (Möbius detection;
  no hypothesis on `λ`).
* `sTerm_eq_g` / `sTerm_eq_upSum`: (5.22) for each `s` (with (5.21) for all `d, e`).
* `sTerm_eq_sTermY` / `maynard_S2_coprime_y`: (5.24) in terms of `y^{(m)}` at
  `aᵢ = lcm(uᵢ, s_{i,j} : j ≠ i)`, `bⱼ = lcm(uⱼ, s_{i,j} : i ≠ j)` (odd squarefree support).
* `sTerm_one_eq_diag`, `maynard_S2_coprime_decomp(_y)`: the `s = 1` term is exactly
  `∑_u (y^{(m)}_u)² / ∏ g(uᵢ)` (`maynard_S2_diag_lcm_all`), so
  `Σ' = (diagonal form) + (sum over s ≠ 1)`.

NOT done: Maynard's `Σ*` simplification (restricting `s_{i,j}` coprime to `uᵢ, uⱼ, …` and
rewriting `μ(aⱼ) = μ(uⱼ) ∏ μ(s_{j,i})`, giving the weights `μ(u)²/g(u)`, `μ(s)/g(s)²`), and the
bound (5.25). See `notes/lean-s2-coprime.md`.
-/

namespace TwinPrimes
namespace MaynardS2Coprime

open Gauss SelbergOpt MaynardInv MuMult MaynardDiag MaynardS2Y MaynardS2Mult

/-! ## Off-diagonal index pairs and the cross-coprimality condition -/

/-- The off-diagonal index pairs `(i, j)`, `i ≠ j`, `i, j < k`, in lexicographic order.
These index Maynard's variables `s_{i,j}`. -/
def offd (k : Nat) : List (Nat × Nat) :=
  (List.range k).flatMap fun i => ((List.range k).filter fun j => j != i).map fun j => (i, j)

theorem mem_offd {k : Nat} {p : Nat × Nat} : p ∈ offd k ↔ p.1 < k ∧ p.2 < k ∧ p.1 ≠ p.2 := by
  obtain ⟨i, j⟩ := p
  simp only [offd, List.mem_flatMap, List.mem_range, List.mem_map, List.mem_filter,
    bne_iff_ne, ne_eq, Prod.mk.injEq]
  constructor
  · rintro ⟨i', hi', j', ⟨hj', hne⟩, rfl, rfl⟩
    exact ⟨hi', hj', fun h => hne h.symm⟩
  · rintro ⟨hi, hj, hne⟩
    exact ⟨i, hi, j, ⟨hj, fun h => hne h.symm⟩, rfl, rfl⟩

/-- `∀ (i,j) ∈ P, gcd(d_i, e_j) = 1` (as a `Bool`). -/
def crossOK : List (Nat × Nat) → List Nat → List Nat → Bool
  | [], _, _ => true
  | p :: P, d, e => (Nat.gcd (d.getD p.1 1) (e.getD p.2 1) == 1) && crossOK P d e

theorem crossOK_iff (d e : List Nat) : ∀ P : List (Nat × Nat),
    crossOK P d e = true ↔ ∀ p ∈ P, Nat.gcd (d.getD p.1 1) (e.getD p.2 1) = 1
  | [] => by simp [crossOK]
  | p :: P => by
    simp only [crossOK, Bool.and_eq_true, beq_iff_eq, crossOK_iff d e P, List.mem_cons,
      forall_eq_or_imp]

/-- **Meaning of the restriction.** `crossOK (offd k) d e` holds iff `(d_i, e_j) = 1` for all
`i ≠ j`. -/
theorem crossOK_offd_iff (k : Nat) (d e : List Nat) :
    crossOK (offd k) d e = true ↔
      ∀ i j, i < k → j < k → i ≠ j → Nat.gcd (d.getD i 1) (e.getD j 1) = 1 := by
  rw [crossOK_iff]
  constructor
  · intro h i j hi hj hne; exact h (i, j) (mem_offd.mpr ⟨hi, hj, hne⟩)
  · intro h p hp
    obtain ⟨h1, h2, h3⟩ := mem_offd.mp hp
    exact h p.1 p.2 h1 h2 h3

/-- `s_p ∣ d_{p.1}` and `s_p ∣ e_{p.2}` for every pair `p` (pairs and `s` read in parallel). -/
def sDvd : List (Nat × Nat) → List Nat → List Nat → List Nat → Bool
  | p :: P, x :: s, d, e =>
      (d.getD p.1 1 % x == 0 && e.getD p.2 1 % x == 0) && sDvd P s d e
  | _, _, _, _ => true

/-! ## One-dimensional Möbius detection of `gcd = 1` -/

/-- `∑_{x ≤ R, x ∣ a, x ∣ b} μ(x) = [gcd(a,b) = 1]` for `1 ≤ a ≤ R`. -/
theorem mob_gcd_rat (R a b : Nat) (ha : a ∈ rng R) :
    ((rng R).map fun x => if (a % x == 0 && b % x == 0) = true then (mu x : Rat) else 0).sum
      = if Nat.gcd a b = 1 then 1 else 0 := by
  obtain ⟨h1, h2⟩ := mem_rng.mp ha
  have hg1 : 0 < Nat.gcd a b := Nat.gcd_pos_of_pos_left _ (by omega)
  have hgR : Nat.gcd a b ≤ R := Nat.le_trans (Nat.gcd_le_left _ (by omega)) h2
  have key : ∀ x, ((a % x == 0 && b % x == 0) = true) ↔ (Nat.gcd a b % x = 0) := by
    intro x
    simp only [Bool.and_eq_true, beq_iff_eq, ← Nat.dvd_iff_mod_eq_zero]
    exact Nat.dvd_gcd_iff.symm
  rw [rsum_congr (g := fun x => if x ≠ 0 ∧ Nat.gcd a b % x = 0 then (mu x : Rat) else 0)]
  · rw [rsum_rng R _ (by simp), ← mu_sum_rat (Nat.gcd a b) hg1]
    apply rsum_range_extend _ _ _ (by omega)
    intro v hv _
    rw [ite_eq_right]
    rintro ⟨_, hv'⟩
    rw [Nat.mod_eq_of_lt (by omega)] at hv'; omega
  · intro x hx
    have hx1 := (mem_rng.mp hx).1
    by_cases h : Nat.gcd a b % x = 0
    · rw [ite_eq_left ((key x).mpr h), ite_eq_left ⟨by omega, h⟩]
    · rw [ite_eq_right (fun e => h ((key x).mp e)), ite_eq_right (fun e => h e.2)]

/-! ## Tensorised detection over the pairs -/

/-- **Möbius detection of the cross-coprimality conditions.** For every list of index pairs `P`
and tuples `d, e` whose relevant entries lie in `{1,…,R}`:
`[∀ (i,j) ∈ P, (d_i, e_j) = 1] = ∑_{s ∈ {1..R}^{|P|}, s_p ∣ d_{p.1}, s_p ∣ e_{p.2}} ∏_p μ(s_p)`. -/
theorem mob_pairs (R : Nat) (d e : List Nat) : ∀ P : List (Nat × Nat),
    (∀ p ∈ P, d.getD p.1 1 ∈ rng R) →
    (if crossOK P d e = true then (1 : Rat) else 0)
      = ((box R P.length).map fun s => if sDvd P s d e = true then tmu s else 0).sum
  | [], _ => by simp [crossOK, box_zero, sDvd, tmu, Rat.add_zero]
  | p :: P, hP => by
    have ih := mob_pairs R d e P (fun q hq => hP q (List.mem_cons_of_mem _ hq))
    have h1 := mob_gcd_rat R (d.getD p.1 1) (e.getD p.2 1) (hP p List.mem_cons_self)
    rw [List.length_cons, rsum_box_succ]
    rw [rsum_congr (g := fun x =>
      (if (d.getD p.1 1 % x == 0 && e.getD p.2 1 % x == 0) = true then (mu x : Rat) else 0) *
        (if crossOK P d e = true then (1 : Rat) else 0))]
    · rw [rsum_mul_right, h1]
      simp only [crossOK, Bool.and_eq_true, beq_iff_eq]
      by_cases a : Nat.gcd (d.getD p.1 1) (e.getD p.2 1) = 1 <;>
        by_cases b : crossOK P d e = true <;> simp [b]
    · intro x _
      rw [ih, ← rsum_mul_left]
      apply rsum_congr; intro t _
      simp only [sDvd, tmu, List.map_cons, List.prod_cons]
      cases (d.getD p.1 1 % x == 0 && e.getD p.2 1 % x == 0) <;> cases sDvd P t d e <;>
        simp [Rat.mul_zero, Rat.zero_mul]

theorem getD_mem_rng {R : Nat} : ∀ {k : Nat} {d : List Nat} {i : Nat}, d ∈ box R k → i < k →
    d.getD i 1 ∈ rng R
  | 0, _, _, _, hi => absurd hi (Nat.not_lt_zero _)
  | k + 1, d, i, hd, hi => by
    obtain ⟨x, t, rfl, hx, ht⟩ := mem_box_succ hd
    cases i with
    | zero => simpa using hx
    | succ i => simpa using getD_mem_rng ht (by omega)

/-! ## The restricted form, the detected form, and the `s`-terms -/

/-- **Maynard's restricted main term (5.18), cross-coprimality form.**
`∑'_{d_m = e_m = 1} λ_d λ_e / ∏ᵢ φ([dᵢ,eᵢ])`, the sum restricted to `(d_i, e_j) = 1` for all
`i ≠ j`. (See `sigmaPrime_eq_s2Restr` for the relation with the full condition that `W`,
`[d_1,e_1], …, [d_k,e_k]` are pairwise coprime.) -/
def s2Restr (R k m : Nat) (lam : List Nat → Rat) : Rat :=
  (((box R k).filter fun d => d.getD m 1 == 1).map fun d =>
    (((box R k).filter fun e => e.getD m 1 == 1).map fun e =>
      if crossOK (offd k) d e = true then lam d * lam e / tphiLcm d e else 0).sum).sum

/-- The unrestricted form (left side of `maynard_S2_diag_lcm_all`). -/
def s2Unr (R k m : Nat) (lam : List Nat → Rat) : Rat :=
  (((box R k).filter fun d => d.getD m 1 == 1).map fun d =>
    (((box R k).filter fun e => e.getD m 1 == 1).map fun e =>
      lam d * lam e / tphiLcm d e).sum).sum

/-- The term of (5.22) belonging to one choice of `s = (s_{i,j})_{i ≠ j}` (before (5.21) is
applied): `∏ μ(s_{i,j}) ∑_{d_m=e_m=1, s_{i,j} ∣ d_i, e_j} λ_d λ_e / ∏ᵢ φ([dᵢ,eᵢ])`. -/
def sTerm (R k m : Nat) (lam : List Nat → Rat) (s : List Nat) : Rat :=
  tmu s * (((box R k).filter fun d => d.getD m 1 == 1).map fun d =>
    (((box R k).filter fun e => e.getD m 1 == 1).map fun e =>
      if sDvd (offd k) s d e = true then lam d * lam e / tphiLcm d e else 0).sum).sum

/-- `s = (1, …, 1)`, i.e. every `s_{i,j} = 1`. -/
def sOne (k : Nat) : List Nat := List.replicate (offd k).length 1

/-- The sum of the `s`-terms over `s ∈ {1..R}^{k(k-1)}`. -/
def s2Detect (R k m : Nat) (lam : List Nat → Rat) : Rat :=
  ((box R (offd k).length).map fun s => sTerm R k m lam s).sum

/-- The `s ≠ 1` part (the terms Maynard bounds in (5.25)). -/
def s2Rest (R k m : Nat) (lam : List Nat → Rat) : Rat :=
  ((box R (offd k).length).map fun s => if s = sOne k then 0 else sTerm R k m lam s).sum

/-- **Removal of the coprimality restriction (5.22), exact.** For every `λ` on the box:
the restricted form equals the sum over `s` of the Möbius-weighted unrestricted forms. -/
theorem maynard_S2_coprime_mobius (R k m : Nat) (lam : List Nat → Rat) :
    s2Restr R k m lam = s2Detect R k m lam := by
  unfold s2Restr s2Detect sTerm
  generalize hD : (box R k).filter (fun d => d.getD m 1 == 1) = D
  have hDB : ∀ d ∈ D, d ∈ box R k := by
    intro d hd; rw [← hD] at hd; exact (List.mem_filter.mp hd).1
  let K : List Nat → List Nat → Rat := fun d e => lam d * lam e / tphiLcm d e
  change (D.map fun d => (D.map fun e => if crossOK (offd k) d e = true then K d e else 0).sum).sum
    = ((box R (offd k).length).map fun s =>
        tmu s * (D.map fun d => (D.map fun e => if sDvd (offd k) s d e = true then K d e else 0).sum).sum).sum
  symm
  calc ((box R (offd k).length).map fun s =>
        tmu s * (D.map fun d => (D.map fun e => if sDvd (offd k) s d e = true then K d e else 0).sum).sum).sum
      = ((box R (offd k).length).map fun s => (D.map fun d => (D.map fun e =>
          K d e * (if sDvd (offd k) s d e = true then tmu s else 0)).sum).sum).sum := by
        apply rsum_congr; intro s _
        rw [← rsum_mul_left]; apply rsum_congr; intro d _
        rw [← rsum_mul_left]; apply rsum_congr; intro e _
        cases sDvd (offd k) s d e <;> simp [Rat.mul_comm]
    _ = (D.map fun d => ((box R (offd k).length).map fun s => (D.map fun e =>
          K d e * (if sDvd (offd k) s d e = true then tmu s else 0)).sum).sum).sum := rsum_comm _ _ _
    _ = (D.map fun d => (D.map fun e => ((box R (offd k).length).map fun s =>
          K d e * (if sDvd (offd k) s d e = true then tmu s else 0)).sum).sum).sum := by
        apply rsum_congr; intro d _; exact rsum_comm _ _ _
    _ = (D.map fun d => (D.map fun e => if crossOK (offd k) d e = true then K d e else 0).sum).sum := by
        apply rsum_congr; intro d hd; apply rsum_congr; intro e _
        rw [rsum_mul_left, ← mob_pairs R d e (offd k)
          (fun p hp => getD_mem_rng (hDB d hd) (mem_offd.mp hp).1)]
        cases crossOK (offd k) d e <;> simp [Rat.mul_zero, Rat.mul_one]

/-! ## The `s = 1` term and the decomposition -/

theorem sDvd_one (d e : List Nat) : ∀ P : List (Nat × Nat),
    sDvd P (List.replicate P.length 1) d e = true
  | [] => rfl
  | _ :: P => by
    simp only [List.length_cons, List.replicate_succ, sDvd, Nat.mod_one, beq_self_eq_true,
      Bool.and_self, sDvd_one d e P]

theorem tmu_replicate_one : ∀ n : Nat, tmu (List.replicate n 1) = 1
  | 0 => rfl
  | n + 1 => by
    have := tmu_replicate_one n
    unfold tmu at this ⊢
    simp only [List.replicate_succ, List.map_cons, List.prod_cons, this, mu_one, Rat.mul_one]; rfl

theorem replicate_one_mem_box (R : Nat) (hR : 1 ≤ R) : ∀ n : Nat, List.replicate n 1 ∈ box R n
  | 0 => by simp [box_zero]
  | n + 1 => by
    simp only [box, List.replicate_succ, List.mem_flatMap, List.mem_map]
    exact ⟨1, mem_rng.mpr ⟨Nat.le_refl 1, hR⟩, _, replicate_one_mem_box R hR n, rfl⟩

/-- **The `s = 1` term is the unrestricted form.** -/
theorem sTerm_one (R k m : Nat) (lam : List Nat → Rat) :
    sTerm R k m lam (sOne k) = s2Unr R k m lam := by
  unfold sTerm s2Unr sOne
  rw [tmu_replicate_one, Rat.one_mul]
  apply rsum_congr; intro d _; apply rsum_congr; intro e _
  rw [sDvd_one]; rfl

/-- **The `s = 1` term is the diagonal form already proved** (`maynard_S2_diag_lcm_all`): for
`λ` supported on tuples with squarefree entries it equals `∑_u (y^{(m)}_u)² / ∏ᵢ g(uᵢ)`. -/
theorem sTerm_one_eq_diag (R k m : Nat) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0) :
    sTerm R k m lam (sOne k)
      = ((box R k).map fun u => yS2 R k m lam u * yS2 R k m lam u / tg u).sum := by
  rw [sTerm_one]; exact maynard_S2_diag_lcm_all R k m lam hsq

/-- The detected sum splits as (the `s = 1` term) + (the `s ≠ 1` terms). -/
theorem s2Detect_split (R k m : Nat) (hR : 1 ≤ R) (lam : List Nat → Rat) :
    s2Detect R k m lam = sTerm R k m lam (sOne k) + s2Rest R k m lam := by
  unfold s2Detect s2Rest
  rw [← rsum_delta_box R (offd k).length (sTerm R k m lam) (sOne k)
    (replicate_one_mem_box R hR _), ← rsum_add]
  apply rsum_congr; intro s _
  by_cases h : s = sOne k
  · subst h; simp [Rat.add_zero]
  · rw [ite_eq_right (fun e => h e.symm), ite_eq_right h, Rat.zero_add]

/-- **Exact decomposition of the restricted form.** For `R ≥ 1` and `λ` supported on tuples with
squarefree entries:
`∑'_{d_m=e_m=1} λ_d λ_e / ∏ φ([dᵢ,eᵢ]) = ∑_u (y^{(m)}_u)² / ∏ g(uᵢ) + (∑ over s ≠ 1)`. -/
theorem maynard_S2_coprime_decomp (R k m : Nat) (hR : 1 ≤ R) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0) :
    s2Restr R k m lam
      = ((box R k).map fun u => yS2 R k m lam u * yS2 R k m lam u / tg u).sum
        + s2Rest R k m lam := by
  rw [maynard_S2_coprime_mobius, s2Detect_split R k m hR, sTerm_one_eq_diag R k m lam hsq]

/-- Equivalently: restricted − unrestricted = the `s ≠ 1` terms (no hypothesis on `λ`). -/
theorem s2Restr_sub_s2Unr (R k m : Nat) (hR : 1 ≤ R) (lam : List Nat → Rat) :
    s2Restr R k m lam = s2Unr R k m lam + s2Rest R k m lam := by
  rw [maynard_S2_coprime_mobius, s2Detect_split R k m hR, sTerm_one]

/-! ## (5.21) for every pair of tuples, and (5.22) -/

/-- `∏ φ([dᵢ,eᵢ]) · ∏ φ((dᵢ,eᵢ)) = ∏ φ(dᵢ) · ∏ φ(eᵢ)` for all tuples of equal length
(from `totient_lcm_mul_gcd`; no squarefreeness needed). -/
theorem natprod_lcm_gcd : ∀ d e : List Nat, d.length = e.length →
    ((List.zipWith Nat.lcm d e).map totient).prod * ((List.zipWith Nat.gcd d e).map totient).prod
      = (d.map totient).prod * (e.map totient).prod
  | [], [], _ => rfl
  | a :: d, b :: e, hl => by
    simp only [List.zipWith_cons_cons, List.map_cons, List.prod_cons]
    have ih := natprod_lcm_gcd d e (by simpa using hl)
    have h1 := totient_lcm_mul_gcd a b
    calc totient (Nat.lcm a b) * ((List.zipWith Nat.lcm d e).map totient).prod *
          (totient (Nat.gcd a b) * ((List.zipWith Nat.gcd d e).map totient).prod)
        = (totient (Nat.lcm a b) * totient (Nat.gcd a b)) *
            (((List.zipWith Nat.lcm d e).map totient).prod *
              ((List.zipWith Nat.gcd d e).map totient).prod) := by ac_rfl
      _ = (totient a * totient b) * ((d.map totient).prod * (e.map totient).prod) := by rw [h1, ih]
      _ = totient a * (d.map totient).prod * (totient b * (e.map totient).prod) := by ac_rfl
  | [], _ :: _, hl => by simp at hl
  | _ :: _, [], hl => by simp at hl

/-- **(5.21), tuple form, for all `d, e` in the box:**
`1 / ∏ φ([dᵢ,eᵢ]) = ∏ φ((dᵢ,eᵢ)) / (∏ φ(dᵢ) ∏ φ(eᵢ))`. -/
theorem inv_tphiLcm {R k : Nat} {d e : List Nat} (hd : d ∈ box R k) (he : e ∈ box R k) (c : Rat) :
    c / tphiLcm d e = c * tphiGcd d e / (tphi d * tphi e) := by
  have hN := natprod_lcm_gcd d e (by rw [(mem_box_entries hd).1, (mem_box_entries he).1])
  have hQ : tphiLcm d e * tphiGcd d e = tphi d * tphi e := by
    unfold tphiLcm tphiGcd tphi
    rw [← Rat.natCast_mul, ← Rat.natCast_mul, hN]
  have hpd := tphi_ne_zero hd
  have hpe := tphi_ne_zero he
  have hL : tphiLcm d e ≠ 0 := by
    intro h; rw [h, Rat.zero_mul] at hQ
    rcases Rat.mul_eq_zero.mp hQ.symm with h' | h' <;> contradiction
  have hG : tphiGcd d e ≠ 0 := by
    intro h; rw [h, Rat.mul_zero] at hQ
    rcases Rat.mul_eq_zero.mp hQ.symm with h' | h' <;> contradiction
  rw [← hQ]
  grind

/-- **(5.22), exact, for one `s`.** For every `λ` and every `s`:
`sTerm s = ∏ μ(s_{i,j}) ∑_u ∏ g(uᵢ) ∑_{d,e} [u ∣ d, u ∣ e, s_{i,j} ∣ dᵢ, eⱼ] [d_m=e_m=1]
  λ_d λ_e / (∏ φ(dᵢ) ∏ φ(eᵢ))`, all sums over the box. -/
theorem sTerm_eq_g (R k m : Nat) (lam : List Nat → Rat) (s : List Nat) :
    sTerm R k m lam s
      = tmu s * ((box R k).map fun u => tg u *
          ((box R k).map fun d => ((box R k).map fun e =>
            if (sDvd (offd k) s d e && (tdvd u d && tdvd u e)) = true
            then fS2 m lam d * fS2 m lam e else 0).sum).sum).sum := by
  unfold sTerm
  congr 1
  let F := fS2 m lam
  let B := box R k
  let P := offd k
  have step1 : (((box R k).filter fun d => d.getD m 1 == 1).map fun d =>
      (((box R k).filter fun e => e.getD m 1 == 1).map fun e =>
        if sDvd P s d e = true then lam d * lam e / tphiLcm d e else 0).sum).sum
      = (B.map fun d => (B.map fun e =>
          if sDvd P s d e = true then F d * F e * tphiGcd d e else 0).sum).sum := by
    rw [← MaynardS1Diag.rsum_filter_of_zero (fun d => d.getD m 1 == 1) _ B]
    · apply rsum_congr; intro d hd
      have hdB := (List.mem_filter.mp hd).1
      have hd1 : d.getD m 1 = 1 := by simpa using (List.mem_filter.mp hd).2
      rw [← MaynardS1Diag.rsum_filter_of_zero (fun e => e.getD m 1 == 1) _ B]
      · apply rsum_congr; intro e he
        have heB := (List.mem_filter.mp he).1
        have he1 : e.getD m 1 = 1 := by simpa using (List.mem_filter.mp he).2
        by_cases hs : sDvd P s d e = true
        · rw [ite_eq_left hs, ite_eq_left hs, inv_tphiLcm hdB heB]
          simp only [F, fS2, ite_eq_left hd1, ite_eq_left he1]
          grind
        · rw [ite_eq_right hs, ite_eq_right hs]
      · intro e _ hP
        have : F e = 0 := by
          simp only [F, fS2]; rw [ite_eq_right]; intro h; rw [h] at hP; simp at hP
        rw [this]; simp [Rat.mul_zero, Rat.zero_mul]
    · intro d _ hP
      have : F d = 0 := by
        simp only [F, fS2]; rw [ite_eq_right]; intro h; rw [h] at hP; simp at hP
      rw [rsum_congr (g := fun _ => 0), rsum_zero]
      intro e _; rw [this]; simp [Rat.zero_mul]
  rw [step1]
  calc (B.map fun d => (B.map fun e =>
          if sDvd P s d e = true then F d * F e * tphiGcd d e else 0).sum).sum
      = (B.map fun d => (B.map fun e => (B.map fun u =>
          if (sDvd P s d e && (tdvd u d && tdvd u e)) = true then tg u * (F d * F e) else 0).sum).sum).sum := by
        apply rsum_congr; intro d hd; apply rsum_congr; intro e he
        rw [tphiGcd_eq_sum R k d e hd he, ← rsum_mul_left]
        by_cases hs : sDvd P s d e = true
        · rw [ite_eq_left hs]; apply rsum_congr; intro u _
          cases (tdvd u d && tdvd u e) <;> simp [hs, Rat.mul_comm]
        · rw [ite_eq_right hs, rsum_congr (g := fun _ => 0), rsum_zero]
          intro u _; simp [hs]
    _ = (B.map fun d => (B.map fun u => (B.map fun e =>
          if (sDvd P s d e && (tdvd u d && tdvd u e)) = true then tg u * (F d * F e) else 0).sum).sum).sum := by
        apply rsum_congr; intro d _; exact rsum_comm _ _ _
    _ = (B.map fun u => (B.map fun d => (B.map fun e =>
          if (sDvd P s d e && (tdvd u d && tdvd u e)) = true then tg u * (F d * F e) else 0).sum).sum).sum :=
        rsum_comm _ _ _
    _ = _ := by
        apply rsum_congr; intro u _
        rw [← rsum_mul_left]; apply rsum_congr; intro d _
        rw [← rsum_mul_left]; apply rsum_congr; intro e _
        cases (sDvd P s d e && (tdvd u d && tdvd u e)) <;> simp [F]

/-! ## (5.24): the inner sums are `y^{(m)}` at the combined moduli -/

/-- `s_p ∣ d_{p.1}` for all pairs `p` (the `d`-half of `sDvd`). -/
def sDvdL : List (Nat × Nat) → List Nat → List Nat → Bool
  | p :: P, x :: s, d => (d.getD p.1 1 % x == 0) && sDvdL P s d
  | _, _, _ => true

/-- `s_p ∣ e_{p.2}` for all pairs `p` (the `e`-half of `sDvd`). -/
def sDvdR : List (Nat × Nat) → List Nat → List Nat → Bool
  | p :: P, x :: s, e => (e.getD p.2 1 % x == 0) && sDvdR P s e
  | _, _, _ => true

theorem sDvd_split (d e : List Nat) : ∀ (P : List (Nat × Nat)) (s : List Nat),
    sDvd P s d e = (sDvdL P s d && sDvdR P s e)
  | [], _ => rfl
  | _ :: _, [] => rfl
  | p :: P, x :: s => by
    simp only [sDvd, sDvdL, sDvdR, sDvd_split d e P s]
    cases (d.getD p.1 1 % x == 0) <;> cases (e.getD p.2 1 % x == 0) <;>
      cases sDvdL P s d <;> cases sDvdR P s e <;> rfl

/-- `lcm {s_p : p.1 = i}` (row `i` of the `s`-matrix). -/
def rowL : List (Nat × Nat) → List Nat → Nat → Nat
  | p :: P, x :: s, i => if p.1 = i then Nat.lcm x (rowL P s i) else rowL P s i
  | _, _, _ => 1

/-- `lcm {s_p : p.2 = j}` (column `j` of the `s`-matrix). -/
def colL : List (Nat × Nat) → List Nat → Nat → Nat
  | p :: P, x :: s, j => if p.2 = j then Nat.lcm x (colL P s j) else colL P s j
  | _, _, _ => 1

theorem sDvdL_iff (d : List Nat) : ∀ (P : List (Nat × Nat)) (s : List Nat),
    sDvdL P s d = true ↔ ∀ i, rowL P s i ∣ d.getD i 1
  | [], _ => by simp [sDvdL, rowL]
  | _ :: _, [] => by simp [sDvdL, rowL]
  | p :: P, x :: s => by
    simp only [sDvdL, rowL, Bool.and_eq_true, beq_iff_eq, ← Nat.dvd_iff_mod_eq_zero,
      sDvdL_iff d P s]
    constructor
    · rintro ⟨hx, h⟩ i
      by_cases hi : p.1 = i
      · subst hi; rw [ite_eq_left rfl]; exact Nat.lcm_dvd_iff.mpr ⟨hx, h _⟩
      · rw [ite_eq_right hi]; exact h i
    · intro h
      refine ⟨?_, fun i => ?_⟩
      · have := h p.1; rw [ite_eq_left rfl] at this; exact (Nat.lcm_dvd_iff.mp this).1
      · have := h i
        by_cases hi : p.1 = i
        · rw [ite_eq_left hi] at this; exact (Nat.lcm_dvd_iff.mp this).2
        · rw [ite_eq_right hi] at this; exact this

theorem sDvdR_iff (e : List Nat) : ∀ (P : List (Nat × Nat)) (s : List Nat),
    sDvdR P s e = true ↔ ∀ j, colL P s j ∣ e.getD j 1
  | [], _ => by simp [sDvdR, colL]
  | _ :: _, [] => by simp [sDvdR, colL]
  | p :: P, x :: s => by
    simp only [sDvdR, colL, Bool.and_eq_true, beq_iff_eq, ← Nat.dvd_iff_mod_eq_zero,
      sDvdR_iff e P s]
    constructor
    · rintro ⟨hx, h⟩ i
      by_cases hi : p.2 = i
      · subst hi; rw [ite_eq_left rfl]; exact Nat.lcm_dvd_iff.mpr ⟨hx, h _⟩
      · rw [ite_eq_right hi]; exact h i
    · intro h
      refine ⟨?_, fun i => ?_⟩
      · have := h p.2; rw [ite_eq_left rfl] at this; exact (Nat.lcm_dvd_iff.mp this).1
      · have := h i
        by_cases hi : p.2 = i
        · rw [ite_eq_left hi] at this; exact (Nat.lcm_dvd_iff.mp this).2
        · rw [ite_eq_right hi] at this; exact this

theorem rowL_eq_one (i : Nat) : ∀ (P : List (Nat × Nat)) (s : List Nat),
    (∀ p ∈ P, p.1 ≠ i) → rowL P s i = 1
  | [], _, _ => by simp [rowL]
  | _ :: _, [], _ => by simp [rowL]
  | p :: P, x :: s, h => by
    simp only [rowL]
    rw [ite_eq_right (h p List.mem_cons_self)]
    exact rowL_eq_one i P s (fun q hq => h q (List.mem_cons_of_mem _ hq))

theorem colL_eq_one (j : Nat) : ∀ (P : List (Nat × Nat)) (s : List Nat),
    (∀ p ∈ P, p.2 ≠ j) → colL P s j = 1
  | [], _, _ => by simp [colL]
  | _ :: _, [], _ => by simp [colL]
  | p :: P, x :: s, h => by
    simp only [colL]
    rw [ite_eq_right (h p List.mem_cons_self)]
    exact colL_eq_one j P s (fun q hq => h q (List.mem_cons_of_mem _ hq))

/-- Maynard's `a_i = u_i ∏_{j ≠ i} s_{i,j}`, here as `lcm(u_i, lcm_{j ≠ i} s_{i,j})`. -/
def aV (k : Nat) (u s : List Nat) : List Nat :=
  (List.range k).map fun i => Nat.lcm (u.getD i 1) (rowL (offd k) s i)

/-- Maynard's `b_j = u_j ∏_{i ≠ j} s_{i,j}`, here as `lcm(u_j, lcm_{i ≠ j} s_{i,j})`. -/
def bV (k : Nat) (u s : List Nat) : List Nat :=
  (List.range k).map fun j => Nat.lcm (u.getD j 1) (colL (offd k) s j)

theorem tdvd_iff : ∀ r d : List Nat,
    tdvd r d = true ↔ r.length = d.length ∧ ∀ i, i < d.length → r.getD i 1 ∣ d.getD i 1
  | [], [] => by simp [tdvd]
  | a :: r, b :: d => by
    simp only [tdvd, Bool.and_eq_true, beq_iff_eq, ← Nat.dvd_iff_mod_eq_zero, tdvd_iff r d,
      List.length_cons, Nat.add_right_cancel_iff]
    constructor
    · rintro ⟨hab, hl, h⟩
      refine ⟨hl, fun i hi => ?_⟩
      cases i with
      | zero => simpa using hab
      | succ i => simpa using h i (by omega)
    · rintro ⟨hl, h⟩
      exact ⟨by simpa using h 0 (by omega), hl, fun i hi => by simpa using h (i + 1) (by omega)⟩
  | [], _ :: _ => by simp [tdvd]
  | _ :: _, [] => by simp [tdvd]

theorem tdvd_aV {R k : Nat} {u d : List Nat} (hu : u ∈ box R k) (hd : d ∈ box R k)
    (s : List Nat) : tdvd (aV k u s) d = (tdvd u d && sDvdL (offd k) s d) := by
  have hul := (mem_box_entries hu).1
  have hdl := (mem_box_entries hd).1
  apply Bool.eq_iff_iff.mpr
  rw [Bool.and_eq_true, tdvd_iff, tdvd_iff, sDvdL_iff]
  simp only [aV, List.length_map, List.length_range, hul, hdl, true_and]
  constructor
  · intro h
    refine ⟨fun i hi => ?_, fun i => ?_⟩
    · have := h i hi
      simp only [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hi,
        Option.map_some, Option.getD_some] at this
      exact Nat.dvd_trans (Nat.dvd_lcm_left _ _) (by simpa [List.getD_eq_getElem?_getD] using this)
    · by_cases hi : i < k
      · have := h i hi
        simp only [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hi,
          Option.map_some, Option.getD_some] at this
        exact Nat.dvd_trans (Nat.dvd_lcm_right _ _) (by simpa [List.getD_eq_getElem?_getD] using this)
      · rw [rowL_eq_one i (offd k) s (fun p hp h' => hi (h' ▸ (mem_offd.mp hp).1))]
        exact Nat.one_dvd _
  · rintro ⟨h1, h2⟩ i hi
    simp only [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hi,
      Option.map_some, Option.getD_some]
    have := Nat.lcm_dvd_iff.mpr ⟨h1 i hi, h2 i⟩
    simpa [List.getD_eq_getElem?_getD] using this

theorem tdvd_bV {R k : Nat} {u e : List Nat} (hu : u ∈ box R k) (he : e ∈ box R k)
    (s : List Nat) : tdvd (bV k u s) e = (tdvd u e && sDvdR (offd k) s e) := by
  have hul := (mem_box_entries hu).1
  have hel := (mem_box_entries he).1
  apply Bool.eq_iff_iff.mpr
  rw [Bool.and_eq_true, tdvd_iff, tdvd_iff, sDvdR_iff]
  simp only [bV, List.length_map, List.length_range, hul, hel, true_and]
  constructor
  · intro h
    refine ⟨fun i hi => ?_, fun i => ?_⟩
    · have := h i hi
      simp only [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hi,
        Option.map_some, Option.getD_some] at this
      exact Nat.dvd_trans (Nat.dvd_lcm_left _ _) (by simpa [List.getD_eq_getElem?_getD] using this)
    · by_cases hi : i < k
      · have := h i hi
        simp only [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hi,
          Option.map_some, Option.getD_some] at this
        exact Nat.dvd_trans (Nat.dvd_lcm_right _ _) (by simpa [List.getD_eq_getElem?_getD] using this)
      · rw [colL_eq_one i (offd k) s (fun p hp h' => hi (h' ▸ (mem_offd.mp hp).2.1))]
        exact Nat.one_dvd _
  · rintro ⟨h1, h2⟩ i hi
    simp only [List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_range hi,
      Option.map_some, Option.getD_some]
    have := Nat.lcm_dvd_iff.mpr ⟨h1 i hi, h2 i⟩
    simpa [List.getD_eq_getElem?_getD] using this

/-- **(5.22) with the `d`- and `e`-sums separated.** For every `λ` and `s`:
`sTerm s = ∏ μ(s_{i,j}) ∑_u ∏ g(uᵢ) · U(a) · U(b)`, where `U(r) = ∑_{r ∣ d, d_m = 1} λ_d / φ(d)`
and `a = aV k u s`, `b = bV k u s`. -/
theorem sTerm_eq_upSum (R k m : Nat) (lam : List Nat → Rat) (s : List Nat) :
    sTerm R k m lam s
      = tmu s * ((box R k).map fun u => tg u *
          (upSum R k (fS2 m lam) (aV k u s) * upSum R k (fS2 m lam) (bV k u s))).sum := by
  rw [sTerm_eq_g]
  congr 1
  apply rsum_congr; intro u hu
  congr 1
  unfold upSum
  rw [← rsum_mul_right]
  apply rsum_congr; intro d hd
  rw [← rsum_mul_left]
  apply rsum_congr; intro e he
  rw [sDvd_split, tdvd_aV hu hd, tdvd_bV hu he]
  cases tdvd u d <;> cases tdvd u e <;> cases sDvdL (offd k) s d <;> cases sDvdR (offd k) s e <;>
    simp [Rat.mul_zero, Rat.zero_mul]

/-- `U(r) = y^{(m)}_r μ(r) / g(r)` for every tuple `r`, when `λ` is supported on tuples with odd
squarefree entries (Maynard: `(dᵢ, W) = 1`, `2 ∣ W`). -/
theorem upSum_eq_yS2 (R k m : Nat) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0)
    (hodd : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, x % 2 = 1) (r : List Nat) :
    upSum R k (fS2 m lam) r = yS2 R k m lam r * tmu r / tg r := by
  unfold yS2
  apply Classical.byCases (p := ∃ d ∈ box R k, tdvd r d = true ∧ fS2 m lam d ≠ 0)
  · rintro ⟨d, hd, hrd, hl⟩
    have hl' : lam d ≠ 0 := by
      intro h0; apply hl; unfold fS2; simp [h0, rat_div_zero]
    have hent : ∀ y ∈ d, 1 ≤ y ∧ Sqf y ∧ y % 2 = 1 := by
      intro y hy
      have hy1 := (mem_rng.mp ((mem_box_entries hd).2 y hy)).1
      exact ⟨hy1, sqf_of_mu y hy1 (hsq d hd hl' y hy), hodd d hd hl' y hy⟩
    have h2 := tmu_sq_of_tdvd r d hrd (fun y hy => ⟨(hent y hy).1, (hent y hy).2.1⟩)
    have hg := tg_pos_of_tdvd r d hrd hent
    have hg0 : tg r ≠ 0 := fun h => by rw [h] at hg; exact Rat.lt_irrefl hg
    generalize upSum R k (fS2 m lam) r = U
    have : tmu r * tg r * U * tmu r / tg r = (tmu r * tmu r) * U := by grind
    rw [this, h2, Rat.one_mul]
  · intro hn
    have : upSum R k (fS2 m lam) r = 0 := by
      unfold upSum
      rw [rsum_congr (g := fun _ => 0), rsum_zero]
      intro d hd
      by_cases hrd : tdvd r d = true
      · have : fS2 m lam d = 0 := Classical.byContradiction fun hl => hn ⟨d, hd, hrd, hl⟩
        simp [hrd, this]
      · simp [hrd]
    rw [this]; simp [Rat.mul_zero, Rat.zero_mul, rat_div_zero]

/-- The `s`-term in Maynard's (5.24) shape:
`∏ μ(s_{i,j}) ∑_u ∏ g(uᵢ) · (y^{(m)}_a μ(a)/g(a)) · (y^{(m)}_b μ(b)/g(b))`. -/
def sTermY (R k m : Nat) (lam : List Nat → Rat) (s : List Nat) : Rat :=
  tmu s * ((box R k).map fun u => tg u *
    ((yS2 R k m lam (aV k u s) * tmu (aV k u s) / tg (aV k u s)) *
     (yS2 R k m lam (bV k u s) * tmu (bV k u s) / tg (bV k u s)))).sum

theorem sTerm_eq_sTermY (R k m : Nat) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0)
    (hodd : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, x % 2 = 1) (s : List Nat) :
    sTerm R k m lam s = sTermY R k m lam s := by
  rw [sTerm_eq_upSum]; unfold sTermY
  congr 1; apply rsum_congr; intro u _
  rw [upSum_eq_yS2 R k m lam hsq hodd, upSum_eq_yS2 R k m lam hsq hodd]

/-- **(5.24), exact (lcm form, before Maynard's `Σ*` simplification).** For `λ` supported on
tuples with odd squarefree entries:
`∑' λ_d λ_e / ∏ φ([dᵢ,eᵢ]) = ∑_s ∏ μ(s_{i,j}) ∑_u ∏ g(uᵢ) · y^{(m)}_a μ(a)/g(a) · y^{(m)}_b μ(b)/g(b)`
with `a_i = lcm(u_i, s_{i,j} : j ≠ i)`, `b_j = lcm(u_j, s_{i,j} : i ≠ j)`. -/
theorem maynard_S2_coprime_y (R k m : Nat) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0)
    (hodd : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, x % 2 = 1) :
    s2Restr R k m lam = ((box R (offd k).length).map fun s => sTermY R k m lam s).sum := by
  rw [maynard_S2_coprime_mobius]; unfold s2Detect
  apply rsum_congr; intro s _; exact sTerm_eq_sTermY R k m lam hsq hodd s

/-- **The decomposition in (5.24)/(5.26) shape.** For `R ≥ 1` and `λ` supported on tuples with
odd squarefree entries:
`∑' = ∑_u (y^{(m)}_u)² / ∏ g(uᵢ) + ∑_{s ≠ 1} ∏ μ(s_{i,j}) ∑_u ∏ g(uᵢ) · y_a μ(a)/g(a) · y_b μ(b)/g(b)`.
The second sum is the one Maynard bounds in (5.25) (not done here). -/
theorem maynard_S2_coprime_decomp_y (R k m : Nat) (hR : 1 ≤ R) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0)
    (hodd : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, x % 2 = 1) :
    s2Restr R k m lam
      = ((box R k).map fun u => yS2 R k m lam u * yS2 R k m lam u / tg u).sum
        + ((box R (offd k).length).map fun s =>
            if s = sOne k then 0 else sTermY R k m lam s).sum := by
  rw [maynard_S2_coprime_decomp R k m hR lam hsq]
  congr 1; unfold s2Rest
  apply rsum_congr; intro s _
  by_cases h : s = sOne k
  · simp [h]
  · rw [ite_eq_right h, ite_eq_right h, sTerm_eq_sTermY R k m lam hsq hodd]

/-! ## Maynard's full `Σ'` condition versus the cross condition -/

/-- Maynard's condition in (5.18): `W, [d_1,e_1], …, [d_k,e_k]` pairwise coprime. -/
def pwCop (W k : Nat) (d e : List Nat) : Bool :=
  ((List.range k).all fun i => Nat.gcd W (Nat.lcm (d.getD i 1) (e.getD i 1)) == 1) &&
  ((offd k).all fun p => Nat.gcd (Nat.lcm (d.getD p.1 1) (e.getD p.1 1))
    (Nat.lcm (d.getD p.2 1) (e.getD p.2 1)) == 1)

/-- Maynard's `Σ'` of (5.18), literally: `∑_{d_m=e_m=1}` over pairs with `W, [d_1,e_1], …,
[d_k,e_k]` pairwise coprime, of `λ_d λ_e / ∏ φ([dᵢ,eᵢ])`. -/
def sigmaPrime (R k m W : Nat) (lam : List Nat → Rat) : Rat :=
  (((box R k).filter fun d => d.getD m 1 == 1).map fun d =>
    (((box R k).filter fun e => e.getD m 1 == 1).map fun e =>
      if pwCop W k d e = true then lam d * lam e / tphiLcm d e else 0).sum).sum

theorem coprime_lcm_left (a b c : Nat) :
    Nat.Coprime (Nat.lcm a b) c ↔ Nat.Coprime a c ∧ Nat.Coprime b c := by
  constructor
  · intro h
    exact ⟨Nat.Coprime.coprime_dvd_left (Nat.dvd_lcm_left a b) h,
      Nat.Coprime.coprime_dvd_left (Nat.dvd_lcm_right a b) h⟩
  · rintro ⟨h1, h2⟩
    exact Nat.Coprime.coprime_dvd_left
      (Nat.lcm_dvd (Nat.dvd_mul_right a b) (Nat.dvd_mul_left b a))
      (Nat.coprime_mul_iff_left.mpr ⟨h1, h2⟩)

theorem coprime_lcm_right (a b c : Nat) :
    Nat.Coprime c (Nat.lcm a b) ↔ Nat.Coprime c a ∧ Nat.Coprime c b := by
  rw [Nat.coprime_comm, coprime_lcm_left, Nat.coprime_comm (n := a), Nat.coprime_comm (n := b)]

/-- **`Σ'` equals the cross-coprimality form on Maynard's support.** If `λ` is supported on
tuples with `(dᵢ, W) = 1` for all `i` and `(dᵢ, dⱼ) = 1` for all `i ≠ j` (Maynard's support of
`λ`), then the literal `Σ'` of (5.18) equals `s2Restr` (only `(dᵢ, eⱼ) = 1`, `i ≠ j`, kept). -/
theorem sigmaPrime_eq_s2Restr (R k m W : Nat) (lam : List Nat → Rat)
    (hW : ∀ d ∈ box R k, lam d ≠ 0 → ∀ i, i < k → Nat.Coprime (d.getD i 1) W)
    (hpw : ∀ d ∈ box R k, lam d ≠ 0 → ∀ i j, i < k → j < k → i ≠ j →
      Nat.Coprime (d.getD i 1) (d.getD j 1)) :
    sigmaPrime R k m W lam = s2Restr R k m lam := by
  unfold sigmaPrime s2Restr
  apply rsum_congr; intro d hd; apply rsum_congr; intro e he
  have hdB := (List.mem_filter.mp hd).1
  have heB := (List.mem_filter.mp he).1
  by_cases h0 : lam d * lam e = 0
  · rw [h0]; simp [rat_div_zero]
  · have hld : lam d ≠ 0 := fun h => h0 (by rw [h, Rat.zero_mul])
    have hle : lam e ≠ 0 := fun h => h0 (by rw [h, Rat.mul_zero])
    have key : pwCop W k d e = crossOK (offd k) d e := by
      apply Bool.eq_iff_iff.mpr
      rw [crossOK_offd_iff]
      simp only [pwCop, Bool.and_eq_true, List.all_eq_true, List.mem_range, beq_iff_eq]
      constructor
      · rintro ⟨_, h⟩ i j hi hj hne
        have := h (i, j) (mem_offd.mpr ⟨hi, hj, hne⟩)
        have h' : Nat.Coprime _ _ := this
        rw [coprime_lcm_left, coprime_lcm_right, coprime_lcm_right] at h'
        exact h'.1.2
      · intro h
        refine ⟨fun i hi => ?_, fun p hp => ?_⟩
        · show Nat.Coprime _ _
          rw [coprime_lcm_right]
          exact ⟨Nat.coprime_comm.mp (hW d hdB hld i hi), Nat.coprime_comm.mp (hW e heB hle i hi)⟩
        · obtain ⟨h1, h2, h3⟩ := mem_offd.mp hp
          show Nat.Coprime _ _
          rw [coprime_lcm_left, coprime_lcm_right, coprime_lcm_right]
          exact ⟨⟨hpw d hdB hld _ _ h1 h2 h3, h _ _ h1 h2 h3⟩,
            ⟨Nat.coprime_comm.mp (h _ _ h2 h1 (fun e => h3 e.symm)), hpw e heB hle _ _ h1 h2 h3⟩⟩
    rw [key]

/-! ## Non-vacuity: a box where the restriction matters -/

/-- On `{1,2,3}^3` with `m = 0`: `λ(1,3,1) = λ(1,1,3) = 1`, `λ = 0` elsewhere. The pair
`d = (1,3,1)`, `e = (1,1,3)` has `(d_2, e_3) = 3`, so it is excluded from `∑'`. -/
def lamC (d : List Nat) : Rat := if d = [1, 3, 1] then 1 else if d = [1, 1, 3] then 1 else 0

theorem lamC_hsq : ∀ d ∈ box 3 3, lamC d ≠ 0 → ∀ x ∈ d, mu x ≠ 0 := by decide +kernel

theorem lamC_offd : offd 3 = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)] := by decide

/-- `∑' = 1`, the unrestricted form `= 3/2`. -/
theorem lamC_values : s2Restr 3 3 0 lamC = 1 ∧ s2Unr 3 3 0 lamC = 3 / 2 := by decide +kernel

/-- Hence the `s ≠ 1` terms sum to `−1/2 ≠ 0`. -/
theorem lamC_rest : s2Rest 3 3 0 lamC = -1 / 2 := by
  have h := s2Restr_sub_s2Unr 3 3 0 (by decide) lamC
  rw [lamC_values.1, lamC_values.2] at h
  grind

/-- The decomposition theorem with every hypothesis discharged on this example. -/
theorem lamC_decomp :
    s2Restr 3 3 0 lamC
      = ((box 3 3).map fun u => yS2 3 3 0 lamC u * yS2 3 3 0 lamC u / tg u).sum
        + s2Rest 3 3 0 lamC :=
  maynard_S2_coprime_decomp 3 3 0 (by decide) lamC lamC_hsq

theorem lamC_hodd : ∀ d ∈ box 3 3, lamC d ≠ 0 → ∀ x ∈ d, x % 2 = 1 := by decide +kernel

theorem lamC_hW : ∀ d ∈ box 3 3, lamC d ≠ 0 → ∀ i, i < 3 → Nat.Coprime (d.getD i 1) 2 := by
  decide +kernel

theorem lamC_hpw' : ∀ d ∈ box 3 3, lamC d ≠ 0 → ∀ i, i < 3 → ∀ j, j < 3 → i ≠ j →
    Nat.Coprime (d.getD i 1) (d.getD j 1) := by
  decide +kernel

theorem lamC_hpw : ∀ d ∈ box 3 3, lamC d ≠ 0 → ∀ i j, i < 3 → j < 3 → i ≠ j →
    Nat.Coprime (d.getD i 1) (d.getD j 1) :=
  fun d hd hl i j hi hj hne => lamC_hpw' d hd hl i hi j hj hne

/-- Maynard's literal `Σ'` (with `W = 2`) also equals `1` here, and agrees with `s2Restr`. -/
theorem lamC_sigmaPrime : sigmaPrime 3 3 0 2 lamC = 1 ∧
    sigmaPrime 3 3 0 2 lamC = s2Restr 3 3 0 lamC :=
  ⟨by decide +kernel, sigmaPrime_eq_s2Restr 3 3 0 2 lamC lamC_hW lamC_hpw⟩

/-- Two individual `s ≠ 1` terms, `s_{2,3} = 3` resp. `s_{3,2} = 3` (1-based indices), others `1`:
each contributes `μ(3) · 1/(φ(3)φ(3)) = −1/4`, in both the `sTerm` and the (5.24) `sTermY` form. -/
theorem lamC_sterms :
    sTerm 3 3 0 lamC [1, 1, 1, 3, 1, 1] = -1 / 4 ∧ sTerm 3 3 0 lamC [1, 1, 1, 1, 1, 3] = -1 / 4 ∧
    sTermY 3 3 0 lamC [1, 1, 1, 3, 1, 1] = -1 / 4 := by
  decide +kernel

/-- Independent kernel check: the `s ≠ 1` sum computed directly over all `3^6` choices of `s`. -/
theorem lamC_rest_direct : s2Rest 3 3 0 lamC = -1 / 2 := by decide +kernel

end MaynardS2Coprime
end TwinPrimes
