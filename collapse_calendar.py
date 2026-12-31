#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
collapse_calendar.py — companion script to
Ghioni (2026), "The Collapse Equation: Predicting Phase Transitions", v1.5
(Empirical data cutoff: 21 December 2026; Release: 31 December 2026).

Reproduces, from the two published constants and nothing else:
  (1) the phase-1 micro-junction calendar (t0 = 28 Feb 2026),
  (2) the phase-2 calendar as a pure translation (t0 = 10-11 Jul 2026,
      zero fitted parameters),
  (3) the macro-junction windows for both phases,
  (4) the homogeneous Poisson & rank-order null arithmetic of section 13.13,
  (5) the v1.5 in/out statistical evaluation of section 13.15:
        - Alarm-time coverage fractions tau_alarm across cycles and windows,
        - Event-based Molchan operating point (tau_alarm, nu_miss) on the
          prospectively swept 20 Oct - 6 Nov triad (mu5(2) + C1 + mu6(2)),
        - Exact conditional binomial tail on (mu5(2) + mu6(2) vs. C1),
        - Two-regime clustered / overdispersed nulls (Negative-Binomial
          clumping vs. mesoscale C1-calibrated burst),
        - Symmetric custodial-leverage >90% interior plateau [30.7%, 64.0%].

Python standard library only. Run:  python3 collapse_calendar.py
"""

from math import comb, exp, factorial, sqrt
from datetime import date, timedelta

# Published constants (calibrated once, April 2026, from mu1 + mu2; paper s.6.4)
G_J = 0.075        # IC / month^2  (apparent ordinative acceleration)
V0 = 0.054         # IC / month    (initial ordinative velocity)
N = 8              # micro-junctions per phase (IC = n/8)
DAYS_PER_MONTH = 30.44

T0_PHASE1 = date(2026, 2, 28)   # t0(cv), kinetic onset
T0_PHASE2 = date(2026, 7, 10)   # centre of the observed mu8 window (10-11 Jul)


def t_of_ic(ic, v0=V0, g=G_J):
    """Months from t0 at which IC(t) = v0*t + g*t^2/2 reaches `ic`."""
    return (-v0 + sqrt(v0 * v0 + 2.0 * g * ic)) / g


def calendar(t0):
    rows = []
    for n in range(1, N + 1):
        t = t_of_ic(n / N)
        d = t * DAYS_PER_MONTH
        rows.append((n, n / N, d, t0 + timedelta(days=d)))
    return rows


def macro_window(t0):
    """Macro-junction dates under g_j = 0.075 / 0.083 / 0.100 (paper s.13.3)."""
    out = []
    for g in (0.075, 0.083, 0.100):
        t = t_of_ic(1.0, g=g)
        out.append((g, t0 + timedelta(days=t * DAYS_PER_MONTH)))
    return out


def null_model():
    """Paper s.13.13: Poisson base-rate sensitivity + compression-order statistic."""
    print("Section 13.13 — Homogeneous Poisson null, P(>=1 Class-J event in w-day window):")
    for lam_month in (1, 2, 4, 8):
        lam_day = lam_month / DAYS_PER_MONTH
        p = 1.0 - exp(-lam_day * 6)          # w = 6 days (phase-2 tolerance)
        print(f"  lambda={lam_month}/month: per-window P={p:.3f}, "
              f"all four P={p**4:.2e}")
    for lam_month in (2, 4):
        lam_day = lam_month / DAYS_PER_MONTH
        p = 1.0 - exp(-lam_day * 2)          # w = 2 days (phase-1 exact arrivals)
        print(f"  phase-1 exact-day (w=2), lambda={lam_month}: "
              f"per-window P={p:.3f}, three in series P={p**3:.2e}")
    print(f"  phase-1 compression order (6 values, 2 tied): P = 2/6! = "
          f"{2/factorial(6):.2e}  (= 1/360)")


def v15_in_out_statistics():
    """Paper s.13.15 & s.14.2: Event-based Molchan point, binomial tail, clustered nulls, leverage plateau."""
    print("\nSection 13.15 — Complete v1.5 In/Out Statistical Evaluation:")

    # 1. Alarm-time coverage tau_alarm (reported strictly as calendar coverage, NOT Molchan gain where out-of-window census is absent)
    print("  1a. Alarm-time coverage fractions tau_alarm (calendar occupancy):")
    for lbl, d_cov, d_tot in [
        ("Phase 2 full cycle (11 Jul – 25 Nov, 138 d; 6x6d + 19d macro)", 55, 138),
        ("Prospective micro-windows (20 Oct – 17 Nov, 29 d; 3x6d)",       18,  29),
        ("Prospective full protocol (20 Oct – 25 Nov, 37 d; union 31 d)", 31,  37),
    ]:
        print(f"     {lbl}: tau_alarm = {d_cov/d_tot:.3f} ({d_cov}/{d_tot} d)")

    # 1b. True Event-Based Molchan Operating Point (Molchan 1990: nu_miss = N_out / N_tot)
    # Computed on the sole prospectively swept in+out interval: 20 Oct - 6 Nov (18 d: 12 d in mu5+mu6, 6 d in C1)
    # Corporate arbitration closed 30 Oct: Microsoft & Binance IN -> n_C1 = 8 unconditionally; n5 = 3, n6 = 6..8
    print("  1b. Event-based Molchan operating point on 20 Oct – 6 Nov (tau_alarm = 12/18 = 0.667, n_C1 = 8):")
    tau_triad = 12.0 / 18.0
    for lbl, n_in, n_out in [
        ("Lower in-window count (n5=3, n6=6 -> n_in=9,  n_C1=8, N_tot=17)",  9, 8),
        ("Upper in-window count (n5=3, n6=8 -> n_in=11, n_C1=8, N_tot=19)", 11, 8),
    ]:
        n_tot = n_in + n_out
        nu_miss = n_out / n_tot
        g_molchan = 1.0 - tau_triad - nu_miss
        print(f"     {lbl}: nu_miss = {n_out}/{n_tot} = {nu_miss:.3f}, "
              f"tau + nu = {tau_triad + nu_miss:.3f}, G_Molchan = {g_molchan:+.3f}")

    # 2. Exact conditional binomial tail on (mu5 + mu6 = 12 d vs C1 = 6 d; p0 = 2/3, n_C1 = 8)
    print("  2. Exact conditional binomial tail on 20 Oct – 6 Nov (p0 = 12/18 = 2/3, n_C1 = 8):")
    for lbl, n_in, n_c1 in [
        ("Lower in-window count (n_in=9,  n_C1=8, N_tot=17)",  9, 8),
        ("Upper in-window count (n_in=11, n_C1=8, N_tot=19)", 11, 8),
    ]:
        n_tot = n_in + n_c1
        p0 = 12.0 / 18.0
        p_tail = sum(comb(n_tot, k) * (p0 ** k) * ((1.0 - p0) ** (n_tot - k))
                     for k in range(n_in, n_tot + 1))
        print(f"     {lbl}: E[n_in]={n_tot*p0:.2f}, P(X_in >= {n_in}) = {p_tail:.4f}")

    # 3. Clustered / overdispersed nulls across 4 six-day windows
    print("  3. Two-regime clustered nulls across four 6-day windows:")
    for lam_m in (2, 4, 8):
        mu = (lam_m / DAYS_PER_MONTH) * 6.0
        p_pois = (1.0 - exp(-mu)) ** 4
        p_nb1 = (1.0 - (1.0 + 1.0 * mu) ** (-1.0)) ** 4
        p_nb2 = (1.0 - (1.0 + 2.0 * mu) ** (-0.5)) ** 4
        print(f"     Short-range NB clumping (lambda={lam_m}/mo, mu={mu:.3f}): "
              f"Pois P4={p_pois:.4f}, NB(kappa=1) P4={p_nb1:.4f}, NB(kappa=2) P4={p_nb2:.4f}")
    lam_c1_day = 8.0 / 6.0
    p_burst = (1.0 - exp(-lam_c1_day * 6.0)) ** 4
    print(f"     Mesoscale active burst (calibrated to C1: lambda_C1 = 8/6 = {lam_c1_day:.2f}/day): "
          f"P4_burst = {p_burst:.4f}")

    # 4. Exact >90% interior plateau of symmetric custodial leverage (alpha_P = beta_P = 1, c0 = 0.05)
    c0 = 0.05
    r_star = (1.0 - 2.0 * c0) / (2.0 - 2.0 * c0)
    p_max = (c0 + (1.0 - c0) * r_star) * (1.0 - r_star)
    # Solve (1-c0)*r^2 - (1-2c0)*r + (0.9*p_max - c0) = 0
    a_q = 1.0 - c0
    b_q = -(1.0 - 2.0 * c0)
    c_q = 0.90 * p_max - c0
    disc = sqrt(b_q * b_q - 4.0 * a_q * c_q)
    r_lo = (-b_q - disc) / (2.0 * a_q)
    r_hi = (-b_q + disc) / (2.0 * a_q)
    r_obs = 3.5 / 6.0
    p_obs_ratio = ((c0 + (1.0 - c0) * r_obs) * (1.0 - r_obs)) / p_max
    print(f"\nSection 14.2 — Symmetric Custodial Leverage (alpha_P=1, beta_P=1, c0=0.05):")
    print(f"  r* = {r_star:.4f} ({r_star*100:.1f}%), >90% plateau = [{r_lo*100:.1f}%, {r_hi*100:.1f}%] "
          f"(rounds to 31%–64%), P(r_obs=58.3%)/P_max = {p_obs_ratio*100:.2f}%")


if __name__ == "__main__":
    for label, t0 in (("PHASE 1", T0_PHASE1), ("PHASE 2 (translation)", T0_PHASE2)):
        print(f"\n{label}  (t0 = {t0}, g_j = {G_J}, v0 = {V0})")
        for n, ic, d, when in calendar(t0):
            print(f"  mu{n}: IC={ic:.3f}  day {d:5.1f}  ->  {when}")
        print("  macro-junction window:")
        for g, when in macro_window(t0):
            print(f"    g_j={g:.3f}  ->  {when}")
    print()
    null_model()
    v15_in_out_statistics()
