# Lean: removing the coprimality restriction Σ′ in the S2 main term (Maynard (5.18), (5.21)–(5.24), exact part only)

File: `lean/TwinPrimes/MaynardS2Coprime.lean` (768 lines, namespace `TwinPrimes.MaynardS2Coprime`,
imports `MaynardS2Lemma53`). It is added to `lean/TwinPrimes.lean`, and its 65 declarations are added to
`lean/Audit.lean`. Core Lean 4.35.0, no Mathlib, no `sorry`, no `native_decide`, no new axioms. Finite
checks use `decide` / `decide +kernel`. **General k**: every theorem is stated for all R, k, m.

The conventions are those of `MaynardS2Y.lean` (see `notes/lean-s2-y.md`):
- the box `{1..R}^k` and `tdvd`/`upSum`;
- `tmu`, `tphi`, `tg = ∏ g(u_i)` with `g = gM = μ ∗ φ`;
- `tphiLcm d e = ∏ φ([d_i,e_i])`;
- `fS2`, and `yS2` (Maynard's y^(m), (5.23));
- coordinate i is `d.getD i 1`.

Source read: arXiv:1311.4600v3 (SHA-256 dce1a7a0…d63cda9, freshly downloaded and checked, `pdftotext -layout`).
- pp. 8–9: (5.4)–(5.6), the S1 version of the argument;
- pp. 10–12: (5.14)–(5.27).

## Objects

- **The s-variables.** `offd k` is the list of off-diagonal pairs (i, j), i ≠ j, i, j < k, in
  lexicographic order (`mem_offd`). A choice of all the s_{i,j} is a list `s ∈ box R (offd k).length`,
  read in parallel with `offd k`. Since s_{i,j} | d_i ≤ R, the range {1..R} for each s_{i,j} loses
  nothing. The length k(k−1) is not proved as a lemma; for k = 3 the list is computed (`lamC_offd`).
- **Σ′ literally.** `sigmaPrime R k m W λ` sums λ_d λ_e / ∏ φ([d_i,e_i]) over d, e in the box with
  d_m = e_m = 1 and W, [d_1,e_1], …, [d_k,e_k] pairwise coprime (`pwCop`).
- **Cross form.** `s2Restr R k m λ` is the same sum with only the conditions (d_i, e_j) = 1 for i ≠ j
  (`crossOK`, whose meaning is `crossOK_offd_iff`).
- **Unrestricted form.** `s2Unr R k m λ` has no restriction. It is the left side of
  `maynard_S2_diag_lcm_all`.
- **One s-term.** `sTerm R k m λ s = ∏ μ(s_{i,j}) · ∑_{d_m=e_m=1, s_{i,j}|d_i, s_{i,j}|e_j} λ_d λ_e / ∏ φ([d_i,e_i])`.
- **Sums over s.** `s2Detect` is the sum of `sTerm` over all s. `s2Rest` is the same sum with the term
  s = `sOne k` = (1,…,1) removed.
- **The moduli in (5.24).** `aV k u s` has entries a_i = lcm(u_i, lcm_{j≠i} s_{i,j}) (via `rowL`).
  `bV k u s` has entries b_j = lcm(u_j, lcm_{i≠j} s_{i,j}) (via `colL`).
- **The (5.24) shape.** `sTermY R k m λ s = ∏ μ(s_{i,j}) ∑_u ∏ g(u_i) · (y^(m)_a μ(a)/g(a)) · (y^(m)_b μ(b)/g(b))`.

## Main statements (copied)

```lean
theorem crossOK_offd_iff (k : Nat) (d e : List Nat) :
    crossOK (offd k) d e = true ↔
      ∀ i j, i < k → j < k → i ≠ j → Nat.gcd (d.getD i 1) (e.getD j 1) = 1

theorem sigmaPrime_eq_s2Restr (R k m W : Nat) (lam : List Nat → Rat)
    (hW : ∀ d ∈ box R k, lam d ≠ 0 → ∀ i, i < k → Nat.Coprime (d.getD i 1) W)
    (hpw : ∀ d ∈ box R k, lam d ≠ 0 → ∀ i j, i < k → j < k → i ≠ j →
      Nat.Coprime (d.getD i 1) (d.getD j 1)) :
    sigmaPrime R k m W lam = s2Restr R k m lam

theorem mob_pairs (R : Nat) (d e : List Nat) : ∀ P : List (Nat × Nat),
    (∀ p ∈ P, d.getD p.1 1 ∈ rng R) →
    (if crossOK P d e = true then (1 : Rat) else 0)
      = ((box R P.length).map fun s => if sDvd P s d e = true then tmu s else 0).sum

theorem maynard_S2_coprime_mobius (R k m : Nat) (lam : List Nat → Rat) :
    s2Restr R k m lam = s2Detect R k m lam

theorem sTerm_one_eq_diag (R k m : Nat) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0) :
    sTerm R k m lam (sOne k)
      = ((box R k).map fun u => yS2 R k m lam u * yS2 R k m lam u / tg u).sum

theorem s2Restr_sub_s2Unr (R k m : Nat) (hR : 1 ≤ R) (lam : List Nat → Rat) :
    s2Restr R k m lam = s2Unr R k m lam + s2Rest R k m lam

theorem maynard_S2_coprime_decomp (R k m : Nat) (hR : 1 ≤ R) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0) :
    s2Restr R k m lam
      = ((box R k).map fun u => yS2 R k m lam u * yS2 R k m lam u / tg u).sum
        + s2Rest R k m lam

theorem inv_tphiLcm {R k : Nat} {d e : List Nat} (hd : d ∈ box R k) (he : e ∈ box R k) (c : Rat) :
    c / tphiLcm d e = c * tphiGcd d e / (tphi d * tphi e)

theorem sTerm_eq_g (R k m : Nat) (lam : List Nat → Rat) (s : List Nat) :
    sTerm R k m lam s
      = tmu s * ((box R k).map fun u => tg u *
          ((box R k).map fun d => ((box R k).map fun e =>
            if (sDvd (offd k) s d e && (tdvd u d && tdvd u e)) = true
            then fS2 m lam d * fS2 m lam e else 0).sum).sum).sum

theorem sTerm_eq_upSum (R k m : Nat) (lam : List Nat → Rat) (s : List Nat) :
    sTerm R k m lam s
      = tmu s * ((box R k).map fun u => tg u *
          (upSum R k (fS2 m lam) (aV k u s) * upSum R k (fS2 m lam) (bV k u s))).sum

theorem upSum_eq_yS2 (R k m : Nat) (lam : List Nat → Rat)
    (hsq : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, mu x ≠ 0)
    (hodd : ∀ d ∈ box R k, lam d ≠ 0 → ∀ x ∈ d, x % 2 = 1) (r : List Nat) :
    upSum R k (fS2 m lam) r = yS2 R k m lam r * tmu r / tg r

theorem maynard_S2_coprime_y (R k m : Nat) (lam : List Nat → Rat) (hsq …) (hodd …) :
    s2Restr R k m lam = ((box R (offd k).length).map fun s => sTermY R k m lam s).sum

theorem maynard_S2_coprime_decomp_y (R k m : Nat) (hR : 1 ≤ R) (lam : List Nat → Rat) (hsq …) (hodd …) :
    s2Restr R k m lam
      = ((box R k).map fun u => yS2 R k m lam u * yS2 R k m lam u / tg u).sum
        + ((box R (offd k).length).map fun s =>
            if s = sOne k then 0 else sTermY R k m lam s).sum
```

Also in the file:
- `mob_gcd_rat`: ∑_{x≤R, x|a, x|b} μ(x) = [(a,b) = 1] for 1 ≤ a ≤ R;
- `sTerm_one`: the s = 1 term equals `s2Unr`, with no hypotheses;
- `s2Detect_split`;
- `natprod_lcm_gcd`;
- `sDvd_split`, `sDvdL_iff`/`sDvdR_iff`, `rowL_eq_one`/`colL_eq_one`;
- `tdvd_iff` (coordinatewise characterisation of `tdvd`), `tdvd_aV`/`tdvd_bV`;
- `sTerm_eq_sTermY`;
- `coprime_lcm_left`/`_right`: ([a,b], c) = 1 ⇔ (a,c) = (b,c) = 1.

## Correspondence with Maynard

| Lean | Maynard |
|---|---|
| `sigmaPrime`, `pwCop` | Σ′ in (5.18) (main term, without the factor X_N/φ(W)) |
| `sigmaPrime_eq_s2Restr` | "we only need (d_i, e_j) = 1 for i ≠ j" (the S2 proof refers back to the S1 argument after (5.5)) |
| `mob_gcd_rat`, `mob_pairs` | "multiplying our expression by ∑_{s_{i,j}\|d_i,e_j} μ(s_{i,j})", for all i ≠ j |
| `maynard_S2_coprime_mobius` | Σ′ = ∑_s ∏μ(s_{i,j}) ∑_{s_{i,j}\|d_i,e_j} (unrestricted), i.e. (5.22) before (5.21) is applied |
| `inv_tphiLcm` | (5.21) in the form 1/φ([d,e]) = φ((d,e))/(φ(d)φ(e)) for all d, e; with `tphiGcd_eq_sum` this is ∑_{u\|d,e} g(u)/(φ(d)φ(e)) |
| `sTerm_eq_g` | (5.22), for each s |
| `sTerm_eq_upSum`, `upSum_eq_yS2`, `maynard_S2_coprime_y` | (5.24) before the Σ* simplification |
| `sTerm_one_eq_diag` | the s_{i,j} = 1 term of (5.24) is the main term ∑_u (y^(m)_u)²/∏g(u_i) of (5.26) |
| `maynard_S2_coprime_decomp(_y)`, `s2Restr_sub_s2Unr` | (5.24) = (s = 1 term) + (terms with some s_{i,j} ≠ 1). The second part is what (5.25) bounds; it is **not** bounded here |

## How the hypotheses differ from Maynard's

1. **Finite box, arbitrary λ.** λ is any function on {1..R}^k. The Möbius step
   (`maynard_S2_coprime_mobius`), `sTerm_eq_g`, `sTerm_eq_upSum` and `s2Restr_sub_s2Unr` hold for every λ,
   with no hypotheses. Maynard's support conditions enter only where stated:
   - `hsq` (squarefree entries) for the s = 1 term `= ∑ y²/g`;
   - `hodd` (odd entries, i.e. Maynard's (d_i, W) = 1 with 2 | W) for `upSum_eq_yS2`. Without it
     g(a) = 0 is possible, and Lean's x/0 = 0 would break the identity;
   - `hW`, `hpw` ((d_i, W) = 1 and (d_i, d_j) = 1) only for `sigmaPrime_eq_s2Restr`.

   Maynard's ∏ d_i < R is replaced by the box.
2. **(5.21) needs no squarefreeness here.** `inv_tphiLcm` holds for all d, e in the box, because
   φ([a,b])φ((a,b)) = φ(a)φ(b) for all a, b (`totient_lcm_mul_gcd`) and ∑_{u|n} g(u) = φ(n) for all n.
   Maynard states (5.21) for squarefree d_i, e_i.
3. **No Σ\* restriction; lcm instead of product.**
   - The s-sum runs over **all** s ∈ {1..R}^{k(k−1)}.
   - Maynard restricts s_{i,j} to be coprime to u_i, u_j, s_{i,a}, s_{b,j} (Σ\*). He argues that the other
     terms vanish on the support of λ, and then writes a_j = u_j ∏_{i≠j} s_{j,i} with
     μ(a_j) = μ(u_j)∏μ(s_{j,i}) and g(a_j) = g(u_j)∏g(s_{j,i}). This gives the weights μ(u)²/g(u) and
     μ(s)/g(s)².
   - We keep a_i = lcm(u_i, s_{i,j} : j ≠ i). That keeps the identity exact without any coprimality, and
     the weights stay in the form tg(u) · μ(a)μ(b)/(g(a)g(b)).
   - Under Σ\* the lcm is the product, and the two forms agree term by term. **That reduction is not
     proved here.**
4. **The role of m.** With d_m = e_m = 1, every condition (d_i, e_j) = 1 with i = m or j = m holds
   trivially. For k = 2 both off-diagonal pairs involve m, so Σ′ equals the unrestricted form. This
   follows from the definitions but is not stated as a theorem. Hence the non-vacuity example uses k = 3.
5. Constant factors such as X_N/φ(W) are omitted. The ordering of the s_{i,j} is the lexicographic order
   of `offd k`.

## NOT covered

- **The bound (5.25)** on the s ≠ 1 terms, and therefore the error term of (5.26). This needs:
  - s_{i,j} = 1 or s_{i,j} > D_0 (from (s_{i,j}, W) = 1);
  - the support of y^(m);
  - analytic sums.
- **The Σ\* reduction** and the product form a_j = u_j ∏ s_{j,i}, with the weights μ(u_i)²/g(u_i) and
  μ(s_{i,j})/g(s_{i,j})² as printed in (5.24). See item 3 above.
- The step from the count S2^(m) to Σ′, i.e. (5.15)–(5.20): prime counts in APs, E(N, q) and
  Bombieri–Vinogradov. Also (5.27), the prime number theorem.
- A lemma `(offd k).length = k(k−1)`.

## Non-vacuity

`lamC` lives on {1,2,3}^3 with m = 0: λ(1,3,1) = λ(1,1,3) = 1, and λ = 0 elsewhere. The support is
squarefree, odd, coprime to W = 2 and pairwise coprime within each tuple. These are `lamC_hsq`,
`lamC_hodd`, `lamC_hW` and `lamC_hpw`, all by `decide +kernel`.

- **`lamC_values`:** s2Restr = 1 and s2Unr = 3/2. The pairs (d, e) = ((1,3,1), (1,1,3)) and the reverse
  pair are excluded from Σ′, since (d_2, e_3) = 3. So the restricted and unrestricted forms **differ**.
- **`lamC_sigmaPrime`:** Maynard's literal Σ′ with W = 2 is also 1, and it agrees with
  `sigmaPrime_eq_s2Restr`.
- **The s ≠ 1 sum is −1/2.**
  - `lamC_rest` derives s2Rest = −1/2 from the theorem and the values above.
  - `lamC_rest_direct` checks it **independently** by `decide +kernel`, over all 3^6 = 729 choices of s.
    This takes about 28 s of the build.
- **`lamC_sterms`:** the two nonzero s-terms (s_{2,3} = 3, resp. s_{3,2} = 3, in 1-based indices) are
  −1/4 each, and the (5.24) form `sTermY` gives the same −1/4.
- **`lamC_decomp`:** `maynard_S2_coprime_decomp` with every hypothesis discharged.

## Build / audit

Before (fresh Lean 4.35.0 install, unchanged tree): `lake build` gave
`Build completed successfully (29 jobs).` `lake env lean Audit.lean` printed 337 lines.

After: `Build completed successfully (30 jobs).` `lake env lean Audit.lean` printed 402 lines (+65).

| axioms | before | after |
|---|---|---|
| `[propext, Classical.choice, Quot.sound]` | 204 | 240 |
| `[propext, Quot.sound]` | 78 | 92 |
| `[propext]` | 22 | 34 |
| none | 33 | 36 |

No `sorryAx` and no other axiom appears. The 65 new lines are: 36 with all three axioms, 14 with
`[propext, Quot.sound]`, 12 with `[propext]`, and 3 with none (`offd`, `sOne`, `lamC_offd`).
