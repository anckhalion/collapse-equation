#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
collapse_calendar.py — companion script to
Ghioni (2026), "The Collapse Equation: Predicting Phase Transitions", v1.4.1.

Reproduces, from the two published constants and nothing else:
  (1) the phase-1 micro-junction calendar (t0 = 28 Feb 2026),
  (2) the phase-2 calendar as a pure translation (t0 = 10-11 Jul 2026,
      zero fitted parameters),
  (3) the macro-junction windows for both phases,
  (4) the null-model arithmetic of paper section 13.13.

Python standard library only. Run:  python collapse_calendar.py
"""

from math import sqrt, exp, factorial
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
    print("Null model - P(>=1 Class-J event in w-day window), four windows:")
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
    print(f"  compression order (6 values, 2 tied): P = 2/6! = "
          f"{2/factorial(6):.2e}  (= 1/360)")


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
