# GTH5000 — Reproducible Effective Field Theory Audit Suite

Self-contained verification suite for **Geotopological Hydrodynamics (GTH5000)**: a ghost-free dilogarithm QUMOND and 5D bosonic Lifshitz–Brazovskii viscoelastic Effective Field Theory (EFT) for galactic dynamics, compact objects, and pre-registered 2026–2030 cosmological tests.

Programme page: [coderquan2.github.io/gthprogram](https://coderquan2.github.io/gthprogram/)

## Quickstart — 30-Second Full Audit

```bash
pip install numpy scipy sympy
python3 run_all_audits.py
```

## What `run_all_audits.py` Verifies

1. **Closed-Form Dilogarithm QUMOND Action.** Verifies $\mathcal{Q}(s^2) = s^2 + 2s\ln(1 - e^{-s}) - 2\,\mathrm{Li}_2(e^{-s}) + \pi^2/3$ against numerical quadrature ($< 10^{-13}$), proves global strict ellipticity ($1 \le d\ln\bar{g}/d\ln g_{\mathrm{obs}} \le 2$), and confirms Saturn Cassini screening ($\Delta g/g = 10^{-323.8} \ll 10^{-5}$).

2. **Derived Galactic Dynamics & GW Transparency.** Verifies fast galactic bar retention ($\tau_{\mathrm{bar}} = 3.93\times 10^{13}\,\mathrm{Gyr}$), vanishing LMC dynamical friction ($F_{\mathrm{DF,GTH}}/F_{\mathrm{DF,CDM}} = 2.91\times 10^{-13}$), exclusion of $\eta_n$ viscous torque for Gaia DR3 asymmetric drift (short by 23 orders), and full-band GW transparency at the $12.44\,\mathrm{Hz}$ $\mathrm{De}=1$ Maxwell loss peak ($\tau_{\mathrm{GW}} = 1.99\times 10^{-22}$ at $100\,\mathrm{Mpc}$).

3. **Cubic Brazovskii Necessity & Onsager–Feynman Circulation Equivalence.** Verifies $\frac{1}{24}wA^3 = \frac{(\mu_{\mathrm{int}}-K)^2 + (K-2P)D}{2D} > 0$, a two-parameter family of exact stable equilibria — $\mu_{\mathrm{int}}$ is underdetermined by $(P, K, A)$, exhibited members spanning $\mu_{\mathrm{int}} = -0.2$ to $+1.0$, so the phase-lock's $\mu_{\mathrm{int}} = 0$ condition stands as an explicitly open condition, not discharged by these constraints — and the exact algebraic identity $m_{\mathrm{sub}}c^2 = h/\tau_0 \iff \nu_{\mathrm{visc}} = (c_T/c)^2\kappa_0$ ($\eta_n/(n_{\mathrm{sub}}\hbar) = 0.5593$), which carries the standing of the clock identity as a consistency relation.

4. **Exhaustive Gate-1 Exclusions.** Symbolic $4\times 4$ Dirac proof excluding chiral phase-winding (Weyl gap closure) and time-ordered Floquet propagator $U(\tau_0)$ proof excluding bulk periodic driving.

5. **Pre-Registered 2026–2030 Falsifiers.** Verifies the $7.14\sigma$ Euclid/Rubin paired cluster-vs-isolated weak-lensing ratio ($100$–$600\,\mathrm{kpc}$) and $5.87\sigma$ ALMA cold-CO + JWST NIRCam differential BTFR ($z = 0 \to 2$).

6. **Self-Bound Droplet / LHY No-Go.** Proves the exact identity $\mu_{\mathrm{int}} = \frac{-K_0 + 2pP_0}{p - 1}$ for the self-bound two-term $|\Phi|^{2p}$ family matched to $(P_{\mathrm{bos}}, K)$: $\mu_{\mathrm{int}} < 0$ at every physical exponent (reaching the clock tolerance would require $p > 418.2$), and the pure Madelung quantum-pressure cubic term misses the $(P_{\mathrm{bos}}, K)$ floor by $450\times$. The droplet route is excluded; the phase-lock condition remains open.

## Release Notes

Geotopological Hydrodynamics — programme works by T. Abram.

**Monograph.** *Geotopological Hydrodynamics: A Supersolid Substrate Theory of Galactic Dynamics and Emergent Spacetime.* The full theory: substrate action, the five structural laws, galactic dynamics on the complete SPARC catalogue, cluster and lensing sectors, the matter sector, and the domain of validity. The monograph includes a complete audit of the microscopic derivation of its galactic screening kernel: the kernel's exact variational potential is given in closed form, and all four local field-theoretic derivation routes — fiber winding on a circle, driven non-equilibrium occupation, two-sector phase-locked mixing, and horizon-coupled mode integrals — are excluded by explicit computation on stated grounds. The kernel stands as a phenomenological constitutive closure; an entropic mode-counting interpretation is recorded as an unadopted proposal.

**Paper 1.** *The Astrophysical Wedge.* The ghost-free local two-field formulation, global ellipticity of the field equation, solar-system screening at the Cassini bound, and the SPARC 175 benchmark, with the kernel's microscopic-derivation status stated in the same complete form.

**Paper 2.** *Supersolid Microphysics and the Clock.* The substrate microphysics and the transport-time sector. Unchanged.

**Master equations.** The programme's single reference sheet: every governing equation, the closed routes and excluded constructions, the kernel's exact variational identities, and the explicit list of what is not claimed — including that no microscopic derivation of the kernel within local field theory is claimed.

These works are presented for peer review.

## The Works

- **Monograph:** `GTH5000-monograph-2026-12-14-complete.pdf` (108 pp.) — [doi.org/10.5281/zenodo.25211337](https://doi.org/10.5281/zenodo.25211337)
- **Paper 1:** `GTH5000-Paper1-2026-12-14-corrected.pdf` — [doi.org/10.5281/zenodo.25212166](https://doi.org/10.5281/zenodo.25212166)
- **Paper 2:** `GTH5000_Paper2_Supersolid_Microphysics_and_Clock_sealed.pdf` — [doi.org/10.5281/zenodo.25036327](https://doi.org/10.5281/zenodo.25036327)
- **Master equations:** `master-equations-2026-12-14-complete.pdf` (26 pp.)
- **Formal Core (Lean 4):** `GthStep7Theorems.lean`

Earlier texts remain in the repository alongside the current ones (`gth5000.pdf`, `GTH5000_Paper1_Astrophysical_Wedge.pdf`, `GTH5000_Paper2_Supersolid_Microphysics_and_Clock.pdf`, with sources under `gth5000-source/`).

## Versions & Cross-Links

| Work | Current version (DOI) | Record |
|---|---|---|
| Monograph — *Geotopological Hydrodynamics* | [10.5281/zenodo.25211337](https://doi.org/10.5281/zenodo.25211337) | [zenodo.org/records/25211337](https://zenodo.org/records/25211337) |
| Paper 1 — *The Astrophysical Wedge* | [10.5281/zenodo.25212166](https://doi.org/10.5281/zenodo.25212166) | [zenodo.org/records/25212166](https://zenodo.org/records/25212166) |

Paper 1's current version states the internal audit's comparison class and definitions in the text.
| Paper 2 — *Supersolid Microphysics and the Clock* | [10.5281/zenodo.25036327](https://doi.org/10.5281/zenodo.25036327) | [zenodo.org/records/25036327](https://zenodo.org/records/25036327) |

- **Monograph, all versions:** [doi.org/10.5281/zenodo.18103329](https://doi.org/10.5281/zenodo.18103329)
- **Programme landing page:** [coderquan2.github.io/gthprogram](https://coderquan2.github.io/gthprogram/)
- **This repository:** the audit suite, the works, and the public record of excluded results.

## Epistemic Policy & Public Record of Excluded Results

All absolute scales in $\Theta_{\mathrm{native}}$ are explicitly adopted constitutive inputs with registered falsification conditions. If you find a mathematical error, stability violation, or empirical contradiction in any module, open an issue with a minimal reproducible script — verified exclusions are logged permanently. The supersolid phase-lock's $\mu_{\mathrm{int}} = 0$ condition is registered as underdetermined by the Lifshitz–Brazovskii equilibrium constraints: the LB sector returns a family of equilibria, not a value, pending an independent determination of the couplings. The self-bound droplet / LHY route to discharging it is separately excluded by Audit 6: within that family $\mu_{\mathrm{int}}$ is forced negative, never zero.

## Field Contact

**Scout Field Research & Operations Division** — Direct Line for Scout: **(810) 676-3156** · Geotopological Hydrodynamics Field Contact · Quanum Systems, Grand Blanc, Michigan · Email: tabram2000@proton.me
