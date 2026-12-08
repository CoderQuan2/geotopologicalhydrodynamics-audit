# Repair Log — gth5000 Push Set

**Spec applied:** `~/workspace/gth5000-intake/mu-int/FRAMING-REPAIRS.md`
**Basis:** `~/workspace/gth5000-intake/mu-int/COMPUTATION.md` — verdict (c): μ_int is underdetermined by the record's Lifshitz–Brazovskii sector (two-parameter family of exact equilibria; μ_int a free coordinate). All repairs are tier corrections only; no substance and no number was changed anywhere.
**Built:** 2026-12-07 (ET). Originals in `~/workspace/gth5000-intake/` are untouched — verified: the intake copies still carry the pre-repair wording, and the two copied PDFs are byte-identical to their originals (md5 match).

---

## 1. run_all_audits.py (repaired copy)

| Spec | Change |
|---|---|
| R10 | Audit 3 section title: "…ONSA­GER-FEYNMAN CIRCULATION LOCK" → "…CIRCULATION EQUIVALENCE". |
| R14 (recommended in spec; applied) | Audit 3 verification loop extended from the two pairs at x = 0.5 to six (μ_t, x) pairs: (0, 0.5), (5.125×10⁻⁶, 0.5), (0, 0.3), (0, 0.8), (−0.01, 0.5), (+0.02, 0.5), with the loop comment rewritten to state that μ_int is a free coordinate of the family. No structural change; the same closed-form solution is checked at each pair. |
| R11 | Minima PASS line replaced verbatim with the spec's family wording, ending: "mu_int is UNDERDETERMINED by (P, K, A); the phase-lock's mu_int = 0 condition is not discharged by this audit." |
| R12 | Equivalence PASS line parenthetical: "(exact identity)" → "(exact algebraic identity over the locked roster; [CONSISTENCY] standing of the clock identity)". |
| R13 | Ratio PASS line parenthetical: "(universal floor ~0.5)" → "(computed ratio; comparable in size to reported unitary quantum-fluid viscosity scales ~0.5)". |

**Verification:** repaired script run in this folder — **exit 0, all 5 audits PASS**, including all six extended Audit 3 family pairs (P & K exact to 1e-12, f_AA > 0 at each). Printed Audit 3 language states the underdetermination (R11 line, quoted above). Full output saved as `audit-run-output.txt` in this folder. The closing banner stands unrepaired, per spec.

## 2. README.md (from README_gth5000_audit.md)

| Spec | Change |
|---|---|
| R15 | Audit item 3 rewritten: "exact stable minima at μ_int = 0 and 5.125×10⁻⁶, and the exact identity …" → "a two-parameter family of exact stable equilibria — μ_int is underdetermined by (P, K, A), exhibited members spanning μ_int = −0.2 to +1.0, so the phase-lock's μ_int = 0 condition stands fenced and undischarged — and the exact algebraic identity … , which carries the clock identity's [CONSISTENCY] standing." |
| R16 | Epistemic Policy section: one sentence added — "The supersolid phase-lock's μ_int = 0 condition is registered as underdetermined by the Lifshitz–Brazovskii equilibrium constraints: the LB sector returns a family of equilibria, not a value, pending an independent determination of the couplings." |

No other README text changed (its Cassini figure 10^−323.8 was already correct, per spec §5). Formatting note: the spec writes the symbol as Unicode "μ_int"; in the README the symbol is set in the file's own markup convention ($\mu_{\mathrm{int}}$), wording otherwise exactly as spec'd.

## 3. GTH5000_Paper2_Supersolid_Microphysics_and_Clock.pdf (rebuilt)

Rebuilt as a clean LaTeX document (source: `~/workspace/gth5000-intake/paper2-build/paper2.tex`) from `paper2.txt`'s content — same title, author (Taquan A. Abram), date (December 7, 2026), five-section structure, equations (1)–(4), Table 1, and every number — with the spec's Paper 2 repairs:

| Spec | Change |
|---|---|
| R1 | Abstract: "…isolating the relativistic U(1) supersolid phase-lock as the sole survivor." → "…as the sole class not excluded by the Gate-1 audit. In the program's Kill Ledger the phase-lock stands fenced — the strongest surviving variant, one step inside the khronon route — on a single condition, μ_int = 0, which the Lifshitz–Brazovskii equilibrium constraints do not determine (Section 2)." |
| R2 | Theorem heading: "Resolution of the µint Anomaly" → "The µint Freedom: the Equilibrium Constraints Do Not Determine µint". The exhibited-minima sentence stays verbatim; the spec's family paragraph is appended immediately after it (three equations in the five couplings (g, α, r₀, w, u); two-parameter family parametrized by (μ_int, ½αA²); exhibited members μ_int = −0.2, 0, +5.125×10⁻⁶, +1.0; condition recorded as **underdetermined by the LB sector**). |
| R3 | Table 1, Class D verdict: "[SURVIVOR]" → "[SURVIVOR — FENCED: μ_int = 0 condition undischarged]". |
| R4 | §3 Class D sentence: "…gauge invariance fixes ℏΘ̇ = μ_tot = … identically (y_Θ ≡ 1)…" → "…gauge invariance gives ℏΘ̇ = μ_tot = m_sub c² + μ_int identically; the lock y_Θ ≡ 1 then holds exactly on the condition μ_int = 0, whose standing is Section 2's: underdetermined by the LB equilibrium constraints, fenced in the Kill Ledger…". The spec's replacement ends in an ellipsis; it is joined to the Gate-2 clause that followed the replaced span in the original ("…and the marginal gradient instability on u = a (Gate 2) is cured…"), which is preserved verbatim. |
| R5 | Abstract: equivalence re-tiered to "we establish the Onsager–Feynman circulation equivalence … — an exact algebraic rearrangement of the clock identity over the locked roster, carrying that identity's [CONSISTENCY] standing, neither strengthening nor weakening it —" and the floor clause replaced by "comparable in size to the quantum-viscosity scales (≈ 0.5 ħ per particle) reported for unitary quantum fluids." §4: "uniquely selecting" → "consistent with, and at this precision selecting nothing beyond," and the "directly on the universal experimental quantum-viscosity floor (≈ 0.5 ħ/m)" clause replaced by the same comparison wording. The exceptional-point and Planckian exclusions stand as computed. |
| R6 | Conclusion: "…closes the microphysical audit cleanly with zero unpriced claims." → "…closes the microphysical audit with its claims priced: the species mass [ADOPTED], the clock identity at [CONSISTENCY], and the phase-lock fenced on μ_int = 0 — a condition the LB sector underdetermines, whose discharge awaits an independent determination of the couplings." The "[ADOPTED] pending a precision separation test" sentence is untouched, per spec. |

**Verification:** pdflatex compile, zero errors; **2 pages** (matching the original). Text sweep of the rebuilt PDF — all counts zero: "sole survivor", "universal unitary", "quantum-fluid floor", "universal experimental", "uniquely selecting", "zero unpriced claims", "Resolution of the", "Anomaly". Survival checks — all present: "Cubic Brazovskii Necessity", K_eff = 0.166898, K_eff − 2P = +0.166894, P = 2.12×10⁻⁶, 0.5593, 3.2335×10⁻¹³ eV, f_AA = 50.03, 5.125×10⁻⁶, 7.873×10⁴, 0.664, κ₀ = 1.1495×10¹⁵, 6.28315, f_n = 0.2401, τ₀ = 12.79 ms, L₅ = 3,834 km, 0.99999487; repaired language present: "sole class not excluded", "two-parameter family", "underdetermined", "[SURVIVOR — FENCED…]", "[CONSISTENCY]".

**Rebuild notes (not spec items — extraction repair only):** `paper2.txt` is a column-interleaved pdftotext extraction; the text was un-interleaved into the paper's actual reading order. Two garbles were resolved against COMPUTATION.md §2: Eq. (2)'s prefactor is 1/24 (confirmed by the computation record and the README's own rendering), and D ≡ μ_int + ½αA² − K_eff (the extraction's "12 αA2" is the ½ glyph merged). The fragments "…zero-parameter derivations" and "Every structural theorem below is cleanly separated from owned normalizations and fenced against a permanent Kill Ledger" survive in the extraction without a certain home; they are placed once, as §1's closing, where they complete §1's own sentence ("absolute scales are owned constitutive inputs rather than zero-parameter derivations: …") — each fragment used exactly once, no words added beyond the join. Layout was tightened (10pt, 0.65in margins) only to hold the original's 2-page extent with the R2 paragraph added.

## 4. Copied unchanged

- `GTH5000_Paper1_Astrophysical_Wedge.pdf` — byte-identical copy (spec: no repairs; §5 confirms its Cassini figure).
- `gth5000.pdf` (monograph) — byte-identical copy, untouched, per the work order. Spec items R7–R9 (monograph §8.11 / §8.11.1 wording) were **not** applied here; they are handled at record level, outside this work order.

## 5. Not in scope / not done

- No GitHub push, no Zenodo minting (per work order).
- Exposure Directive items (spec §5, Cassini standardization of draft posts) — the directive is not in the push set; nothing applied.
- The audit script's mathematics was not altered beyond the R14 loop extension; every number it prints is unchanged.
