# GTH5000 — Reproducible Effective Field Theory Audit Suite

Self-contained verification suite for **Geotopological Hydrodynamics (GTH5000)**: a ghost-free dilogarithm QUMOND and 5D bosonic Lifshitz–Brazovskii viscoelastic Effective Field Theory (EFT) for galactic dynamics, compact objects, and pre-registered 2026–2030 cosmological tests.

## Quickstart — 30-Second Full Audit

```bash
pip install numpy scipy sympy
python3 run_all_audits.py
```

## What `run_all_audits.py` Verifies

1. **Closed-Form Dilogarithm QUMOND Action.** Verifies $\mathcal{Q}(s^2) = s^2 + 2s\ln(1 - e^{-s}) - 2\,\mathrm{Li}_2(e^{-s}) + \pi^2/3$ against numerical quadrature ($< 10^{-13}$), proves global strict ellipticity ($1 \le d\ln\bar{g}/d\ln g_{\mathrm{obs}} \le 2$), and confirms Saturn Cassini screening ($\Delta g/g = 10^{-323.8} \ll 10^{-5}$).

2. **Derived Galactic Dynamics & GW Transparency.** Verifies fast galactic bar retention ($\tau_{\mathrm{bar}} = 3.93\times 10^{13}\,\mathrm{Gyr}$), vanishing LMC dynamical friction ($F_{\mathrm{DF,GTH}}/F_{\mathrm{DF,CDM}} = 2.91\times 10^{-13}$), exclusion of $\eta_n$ viscous torque for Gaia DR3 asymmetric drift (short by 23 orders), and full-band GW transparency at the $12.44\,\mathrm{Hz}$ $\mathrm{De}=1$ Maxwell loss peak ($\tau_{\mathrm{GW}} = 1.99\times 10^{-22}$ at $100\,\mathrm{Mpc}$).

3. **Cubic Brazovskii Necessity & Onsager–Feynman Circulation Equivalence.** Verifies $\frac{1}{24}wA^3 = \frac{(\mu_{\mathrm{int}}-K)^2 + (K-2P)D}{2D} > 0$, a two-parameter family of exact stable equilibria — $\mu_{\mathrm{int}}$ is underdetermined by $(P, K, A)$, exhibited members spanning $\mu_{\mathrm{int}} = -0.2$ to $+1.0$, so the phase-lock's $\mu_{\mathrm{int}} = 0$ condition stands fenced and undischarged — and the exact algebraic identity $m_{\mathrm{sub}}c^2 = h/\tau_0 \iff \nu_{\mathrm{visc}} = (c_T/c)^2\kappa_0$ ($\eta_n/(n_{\mathrm{sub}}\hbar) = 0.5593$), which carries the clock identity's [CONSISTENCY] standing.

4. **Exhaustive Gate-1 Exclusions.** Symbolic $4\times 4$ Dirac proof killing chiral phase-winding (Weyl gap closure) and time-ordered Floquet propagator $U(\tau_0)$ proof killing bulk periodic driving.

5. **Pre-Registered 2026–2030 Falsifiers.** Verifies the $7.14\sigma$ Euclid/Rubin paired cluster-vs-isolated weak-lensing ratio ($100$–$600\,\mathrm{kpc}$) and $5.87\sigma$ ALMA cold-CO + JWST NIRCam differential BTFR ($z = 0 \to 2$).

6. **Self-Bound Droplet / LHY No-Go.** Proves the exact identity $\mu_{\mathrm{int}} = \frac{-K_0 + 2pP_0}{p - 1}$ for the self-bound two-term $|\Phi|^{2p}$ family matched to $(P_{\mathrm{bos}}, K)$: $\mu_{\mathrm{int}} < 0$ at every physical exponent (reaching the clock tolerance would require $p > 418.2$), and the pure Madelung quantum-pressure cubic term misses the $(P_{\mathrm{bos}}, K)$ floor by $450\times$. The droplet escape hatch is killed; the phase-lock fence stands.

## Papers & Archival Monograph

- **Paper 1:** `GTH5000_Paper1_Astrophysical_Wedge.pdf` — byline-corrected: [doi.org/10.5281/zenodo.25040960](https://doi.org/10.5281/zenodo.25040960) (supersedes [10.5281/zenodo.24958874](https://doi.org/10.5281/zenodo.24958874))
- **Paper 2:** `GTH5000_Paper2_Supersolid_Microphysics_and_Clock.pdf` — sealed edition, byline-corrected: [doi.org/10.5281/zenodo.25036327](https://doi.org/10.5281/zenodo.25036327) (supersedes sealed [10.5281/zenodo.25018744](https://doi.org/10.5281/zenodo.25018744))
- **Full Monograph:** `gth5000.pdf` (104 pp., sealed edition, public-review corrected) — this version: [doi.org/10.5281/zenodo.25048212](https://doi.org/10.5281/zenodo.25048212) (supersedes sealed [10.5281/zenodo.25018790](https://doi.org/10.5281/zenodo.25018790)) · all versions: [doi.org/10.5281/zenodo.18103329](https://doi.org/10.5281/zenodo.18103329)
- **Formal Core (Lean 4):** `GthStep7Theorems.lean`

## Epistemic Policy & Public Kill Ledger

All absolute scales in $\Theta_{\mathrm{native}}$ are explicitly owned constitutive inputs with registered kill conditions. If you find a mathematical error, stability violation, or empirical contradiction in any module, open an issue with a minimal reproducible script — verified kills are logged permanently. The supersolid phase-lock's $\mu_{\mathrm{int}} = 0$ condition is registered as underdetermined by the Lifshitz–Brazovskii equilibrium constraints: the LB sector returns a family of equilibria, not a value, pending an independent determination of the couplings. The self-bound droplet / LHY route to discharging it is separately killed by Audit 6: within that family $\mu_{\mathrm{int}}$ is forced negative, never zero.

## Field Contact

**Scout Field Research & Operations Division** — Direct Line for Scout: **(810) 676-3156** · Geotopological Hydrodynamics Field Contact · Quanum Systems, Grand Blanc, Michigan · Email: tabram2000@proton.me
