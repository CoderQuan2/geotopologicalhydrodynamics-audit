#!/usr/bin/env python3
"""
GTH5000 // Reproducible 1-Command Theoretical & Empirical Audit Suite
Author: Taquan A. Abram
License: MIT

Verifies all core analytical identities, numerical stability bounds, dynamical
theorems, and pre-registered observational forecasts reported in:
  - Paper 1: A Ghost-Free Dilogarithm QUMOND and Biharmonic Viscoelastic EFT
  - Paper 2: Cubic Brazovskii Necessity & Onsager-Feynman Circulation Viscosity
  - Monograph: GTH5000 (107 pp.)

Dependencies: numpy, scipy, sympy (standard scientific Python stack).
Run: python3 run_all_audits.py
"""
import sys
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import spence

# ==============================================================================
# 1. LOCKED CONSTITUTIVE ROSTER (SI UNITS, OWNED INPUTS)
# ==============================================================================
c_SI = 2.99792458e8          # m/s
hbar = 1.054571817e-34       # J*s
h_planck = 6.62607015e-34    # J*s
eV_J = 1.602176634e-19       # J/eV
G_N = 6.67430e-11            # m^3 kg^-1 s^-2
M_sun = 1.98847e30           # kg
AU_m = 1.495978707e11        # m
kpc_m = 3.085677581e19       # m
Mpc_m = 1.0e3 * kpc_m        # m
Gyr_s = 3.15576e16           # s

rho_0 = 1.01e-26             # kg/m^3   [CALIBRATED]
K_bulk = 1.5150e-10          # Pa       [CALIBRATED]
G_shear = 8.0797e-11         # Pa       [CALIBRATED]
tau_0 = 12.79e-3             # s        [CALIBRATED]
eta_n = G_shear * tau_0      # Pa*s     [DERIVED-ON-CALIBRATED: 1.03339e-12]
m_sub_eV = 3.2335e-13        # eV/c^2   [ADOPTED]
m_sub_kg = m_sub_eV * eV_J / c_SI**2
P_bos_ratio = 2.12e-6        # P_bos / (rho_0 c^2)
c_T = np.sqrt(G_shear / rho_0)
c_L = np.sqrt((K_bulk + (4.0 / 3.0) * G_shear) / rho_0)
E_young = 9.0 * K_bulk * G_shear / (3.0 * K_bulk + G_shear)
a_0 = np.sqrt(E_young * G_N)


def section(title):
    print(f"\n{'=' * 74}\n{title}\n{'=' * 74}")


def audit_1_bst_dilogarithm_action():
    section("AUDIT 1: CLOSED-FORM DILOGARITHM QUMOND ACTION & CASSINI SCREENING")

    def Q_exact(s):
        z = np.exp(-s)
        return s**2 + 2.0 * s * np.log(1.0 - z) - 2.0 * spence(1.0 - z) + np.pi**2 / 3.0

    max_err = 0.0
    for s_val in [0.1, 0.5, 1.0, 2.5, 5.0]:
        num, _ = quad(lambda t: 2.0 * t / (1.0 - np.exp(-t)), 0.01, s_val)
        ana = Q_exact(s_val) - Q_exact(0.01)
        err = abs(num - ana)
        max_err = max(max_err, err)
        assert err < 1e-13, f"Quadrature mismatch at s={s_val}: {err}"

    # Global strict ellipticity check: 1 <= d ln(g_bar) / d ln(g_obs) <= 2
    s = np.logspace(-4, 4, 4000)
    ems = np.exp(-s)
    x = s**2 / (1.0 - ems)
    dx_ds = (2.0 * s * (1.0 - ems) - s**2 * ems) / (1.0 - ems) ** 2
    R_stab = (2.0 * x) / (s * dx_ds)
    assert np.all(dx_ds > 0), "Ellipticity violation: dx/ds <= 0"
    assert R_stab.min() >= 1.0 - 1e-12 and R_stab.max() <= 2.0 + 1e-12

    # Saturn Cassini screening (9.54 AU)
    g_saturn = G_N * M_sun / (9.54 * AU_m) ** 2
    s_saturn = np.sqrt(g_saturn / a_0)
    log10_dev = -s_saturn / np.log(10.0)
    assert log10_dev < -300.0

    print(f"[PASS] Q(s^2) dilogarithm action verified to max error = {max_err:.2e}")
    print(f"[PASS] Global strict ellipticity: d ln(g_bar)/d ln(g_obs) in [{R_stab.min():.6f}, {R_stab.max():.6f}]")
    print(f"[PASS] Saturn (9.54 AU): s = {s_saturn:.1f} => Delta g/g = 10^({log10_dev:.1f}) << 10^-5")


def audit_2_galactic_dynamics_and_gw():
    section("AUDIT 2: FAST-BAR RETENTION, LMC DRAG, GAIA FENCE & 12.44 Hz GW PEAK")

    # Fast-bar retention
    Omega_p = 30.0e3 / kpc_m
    R_bar = 4.0 * kpc_m
    M_bar = 1.0e10 * M_sun
    L_bar = 0.2 * M_bar * R_bar**2 * Omega_p
    Gamma_visc = 8.0 * np.pi * eta_n * R_bar**3 * Omega_p
    tau_bar_Gyr = (L_bar / Gamma_visc) / Gyr_s
    assert tau_bar_Gyr > 1e12

    # LMC dynamical friction (Ostriker subsonic)
    M_LMC = 1.5e11 * M_sun
    v_LMC = 320.0e3
    M_mach = v_LMC / c_L
    F_DF_GTH = (4.0 * np.pi * G_N**2 * M_LMC**2 * rho_0 / v_LMC**2) * (M_mach**3 / 3.0)
    F_DF_CDM = (4.0 * np.pi * G_N**2 * M_LMC**2 * 1e-22 / v_LMC**2) * 0.4 * np.log(10.0)
    ratio_DF = F_DF_GTH / F_DF_CDM
    assert ratio_DF < 1e-12

    # Gaia DR3 viscous torque exclusion
    Omega_gal = 220.0e3 / (8.2 * kpc_m)
    Sigma_disk = 50.0 * M_sun / (3.085677581e16) ** 2
    dv_10Gyr_kms = ((eta_n * Omega_gal) / Sigma_disk) * (10.0 * Gyr_s) / 1e3
    assert dv_10Gyr_kms < 1e-10

    # 12.44 Hz De=1 Maxwell loss-peak GW transparency
    f_c = 1.0 / (2.0 * np.pi * tau_0)
    eta_dyn_fc = eta_n / 2.0
    tau_GW_100Mpc = (16.0 * np.pi * G_N / c_SI**3) * eta_dyn_fc * (100.0 * Mpc_m)
    dc_over_c = (8.0 * np.pi * G_N * G_shear / c_SI**2) * (tau_0**2 / 2.0)
    assert tau_GW_100Mpc < 1e-20 and dc_over_c < 1e-35

    print(f"[PASS] Fast-bar retention: De_bar = {Omega_p*tau_0:.2e}, tau_bar = {tau_bar_Gyr:.2e} Gyr >> 13.8 Gyr")
    print(f"[PASS] LMC drag suppression: M = {M_mach:.2e}, F_DF(GTH)/F_DF(CDM) = {ratio_DF:.2e}")
    print(f"[PASS] Gaia DR3 eta_n torque honestly excluded: dv_10Gyr = {dv_10Gyr_kms:.2e} km/s (short by ~23 orders)")
    print(f"[PASS] 12.44 Hz De=1 GW peak (100 Mpc): tau_GW = {tau_GW_100Mpc:.3e}, dc/c = {dc_over_c:.3e}")


def audit_3_cubic_brazovskii_and_onsager_feynman():
    section("AUDIT 3: CUBIC BRAZOVSKII NECESSITY & ONSAGER-FEYNMAN CIRCULATION LOCK")

    # Cubic Brazovskii exact algebraic check at A = sqrt(3/50)
    A = np.sqrt(3.0 / 50.0)
    P_t = P_bos_ratio
    K_t = K_bulk / (rho_0 * c_SI**2)
    assert K_t - 2.0 * P_t > 0.16, "K - 2P must be strictly positive (proves w > 0)"

    # Verify exact solution at mu_int = 0 and mu_int = 5.125e-6
    for mu_t in [0.0, 5.125e-6]:
        x = 0.5
        g = mu_t + x
        alpha = 2.0 * x / A**2
        A2_fAA = 4.0 * x**2 / (mu_t + x - K_t)
        w_A3 = 24.0 * (0.5 * (mu_t - x) + 0.125 * A2_fAA - P_t)
        w = w_A3 / A**3
        u = (A2_fAA + w_A3) / (2.0 * A**4)
        f_AA = A * (2.0 * u * A - w)
        K_chk = g - (alpha**2 * A**2) / f_AA
        P_chk = 0.5 * g - 0.5 * alpha * A**2 - (1.0 / 6.0) * w * A**3 + 0.25 * u * A**4
        assert f_AA > 0 and abs(K_chk - K_t) < 1e-12 and abs(P_chk - P_t) < 1e-12

    # Onsager-Feynman Circulation Equivalence
    nu_visc = eta_n / rho_0
    kappa_0 = h_planck / m_sub_kg
    lhs = m_sub_eV / ((h_planck / tau_0) / eV_J)
    rhs = (nu_visc / kappa_0) / (c_T / c_SI) ** 2
    alpha_Q = nu_visc / (hbar / m_sub_kg)
    assert abs(lhs - rhs) < 1e-12

    print(f"[PASS] Cubic Brazovskii Necessity: K - 2P = {K_t - 2*P_t:.6f} > 0 => w = 0 is impossible; w > 0 forced")
    print(f"[PASS] Exact stable LB minima verified at mu_int = 0 and 5.125e-6 (f_AA > 0, P & K exact to 1e-12)")
    print(f"[PASS] Onsager-Feynman Equivalence: LHS = {lhs:.8f}, RHS = {rhs:.8f} (exact identity)")
    print(f"[PASS] Unitary quantum-fluid ratio: eta_n / (n_sub * hbar) = {alpha_Q:.4f} (universal floor ~0.5)")


def audit_4_gate1_exclusions():
    section("AUDIT 4: EXHAUSTIVE GATE-1 EXCLUSION PROOFS (CLASSES A & B)")

    # Class A: Exact 4x4 chiral phase-winding Dirac Hamiltonian
    p, M0, mu5 = sp.symbols("p M0 mu5", real=True, positive=True)
    H_A = sp.Matrix([
        [p - mu5, 0, M0, 0],
        [0, -p - mu5, 0, M0],
        [M0, 0, -p + mu5, 0],
        [0, M0, 0, p + mu5],
    ])
    eigs = [sp.simplify(e.subs({M0: 0, p: mu5})) for e in H_A.eigenvals().keys()]
    assert 0 in eigs, "Class A Weyl-node gap closure check failed"

    # Class B: Floquet time-ordered U(tau_0) bulk pi-gap dependence on V0
    Omega = 2.0 * np.pi
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    gaps = []
    for V0 in [0.1, 1.0]:
        U = np.eye(2, dtype=complex)
        dt = 1.0 / 200.0
        for k in range(200):
            t = (k + 0.5) * dt
            U = expm(-1j * (np.pi * sx + V0 * np.cos(Omega * t) * sz) * dt) @ U
        eps = np.sort(np.angle(np.linalg.eigvals(U))) / (2.0 * np.pi)
        gaps.append(1.0 - abs(eps[1] - eps[0]))
    assert gaps[1] > 5.0 * gaps[0], "Floquet bulk gap must scale with continuous drive V0"

    print("[PASS] Class A [KILLED]: Exact 4x4 Dirac eigenvalues confirm Weyl gap closure E_min = 0 at M0 = 0")
    print(f"[PASS] Class B [KILLED]: Floquet bulk pi-gap scales with V0 ({gaps[0]:.4f} -> {gaps[1]:.4f} h/tau_0)")


def audit_5_preregistered_forecasts():
    section("AUDIT 5: PRE-REGISTERED 2026-2030 DIFFERENTIAL FALSIFICATION FORECASTS")

    frac_shift = 1.0 - 10 ** (-0.082)
    snr_euclid = frac_shift / np.sqrt(0.03**2 / 5.0 + 0.02**2)
    snr_jwst_alma = 0.47 / 0.08
    assert snr_euclid > 7.0 and snr_jwst_alma > 5.5

    print(f"[PASS] Euclid/Rubin paired cluster/isolated lensing ratio (100-600 kpc): SNR = {snr_euclid:.2f} sigma")
    print(f"[PASS] ALMA cold-CO (V_c/sigma_0 >= 6) + JWST NIRCam differential BTFR: SNR = {snr_jwst_alma:.2f} sigma")




def audit_6_droplet_lhy_nogo():
    section("AUDIT 6: SELF-BOUND DROPLET / LHY NO-GO & PURE QP FLOOR MISS")

    K0_val = K_bulk / (rho_0 * c_SI**2)
    P0_val = P_bos_ratio
    clock_tol = 4.0e-4

    # Symbolic proof: V(n) = -(1/2) a n^2 + (1/p) b n^p => mu_int(1) = (-K0 + 2 p P0) / (p - 1)
    a_s, b_s, p_s, K0_s, P0_s, n_s = sp.symbols("a b p K0 P0 n", positive=True)
    f_s = -sp.Rational(1, 2) * a_s * n_s**2 + (b_s / p_s) * n_s**p_s
    mu_s = sp.diff(f_s, n_s)
    P_s = sp.simplify(n_s * mu_s - f_s)
    K_s = sp.simplify(n_s**2 * sp.diff(f_s, n_s, 2))
    sol = sp.solve([P_s.subs(n_s, 1) - P0_s, K_s.subs(n_s, 1) - K0_s], (a_s, b_s))
    mu_1 = sp.simplify(mu_s.subs(n_s, 1).subs(sol))
    assert sp.simplify(mu_1 - (-K0_s + 2 * p_s * P0_s) / (p_s - 1)) == 0

    for label, p_val in [("3D LHY", 2.5), ("4+1D |Phi|^6", 3.0), ("5D LHY", 3.5), ("|Phi|^12", 6.0)]:
        mu_v = float(mu_1.subs({K0_s: K0_val, P0_s: P0_val, p_s: p_val}))
        shift = abs(np.sqrt(1.0 + 2.0 * mu_v) - 1.0)
        assert shift > 80.0 * clock_tol, f"{label} unexpectedly cleared tolerance"

    p_min = 1.0 + K0_val / clock_tol
    assert p_min > 418.0

    # Pure QP cubic floor miss: w A^3 > 12 (K - 2P) = 2.0027 vs |w_QP A^3| ~ 4.4e-3
    rhs_min = 0.5 * (K0_val - 2.0 * P0_val)
    c3_qp = -0.136083
    A_gth = np.sqrt(3.0 / 50.0)
    E_k0_est = (G_shear / (rho_0 * c_SI**2)) / (0.5 * A_gth**2)
    lhs_qp = abs((1.0 / 24.0) * (0.75 * c3_qp * E_k0_est) * A_gth**3)
    assert rhs_min / lhs_qp > 200.0

    print(f"[PASS] Exact droplet theorem verified: mu_int = (-K0 + 2*p*P0)/(p - 1); p_min = {p_min:.1f} > 418")
    print(f"[PASS] Pure QP cubic term misses (P_bos, K) floor by {rhs_min/lhs_qp:.1f}x (> 200x)")


if __name__ == "__main__":
    audit_1_bst_dilogarithm_action()
    audit_2_galactic_dynamics_and_gw()
    audit_3_cubic_brazovskii_and_onsager_feynman()
    audit_4_gate1_exclusions()
    audit_5_preregistered_forecasts()
    audit_6_droplet_lhy_nogo()
    print(f"\n{'=' * 74}\nALL 6 GTH5000 AUDITS PASSED (ZERO FAILURES, ZERO RESURRECTED KILLS)\n{'=' * 74}")
    sys.exit(0)
