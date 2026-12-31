# Control Addendum C₁ — The Inter-Window Interval of 26–31 October 2026

**Paper:** Ghioni (2026), *The Collapse Equation*, v1.4.1, §13.12–13.13
**Register:** `PREREGISTRATION_NOV2026.md` (this addendum is referenced there; its SHA-256 fingerprint and the UTC time of registration are written in the register block, outside this file, so that the fingerprint covers the whole text)
**Authorised by:** F. Ghioni, 26 October 2026
**Registered:** 26 October 2026, before any collection for the interval

---

## 1. Scope

This addendum adds collection and a comparator. The rows μ₅⁽²⁾–μ₈⁽²⁾, their windows, hit criteria, grades and the failure condition stay as frozen on 20 October 2026, and the μ₅⁽²⁾ seal of 25 October stands as sealed. Nothing in this text narrows a criterion, moves or shrinks a window, or changes a score.

## 2. Purpose

The frozen protocol scores a window on «≥1 Class-J event in window». The μ₅⁽²⁾ log records nine rows and at least three independent clusters in six days, a density of about 15 clusters per month. Under the paper's own Poisson null (§13.13, P = 1 − e^(−λw), w = 6 days), at λ = 15 per month a six-day window placed anywhere contains at least one Class-J event with probability 0.95. At this density the quantity that keeps discriminating power is the contrast between in-window and out-of-window density, measured with the same instrument. This addendum measures the out-of-window density on the first interval available.

## 3. The control interval

- **C₁ (primary): 26 October 2026 00:00 UTC – 31 October 2026 23:59 UTC**, six days. It is the whole gap between μ₅⁽²⁾ (20–25 Oct) and μ₆⁽²⁾ (1–6 Nov), fixed by the frozen calendar, and it has the length of the frozen windows μ₅⁽²⁾–μ₇⁽²⁾.
- **C₁′ (strictly prospective subset): 27 October 2026 00:00 UTC – 31 October 2026 23:59 UTC**, five days, wholly after registration. It is reported separately. Where the readings of C₁ and C₁′ differ, C₁′ governs.
- **Dating convention for this comparison:** an act is dated to the UTC day of its first public primary record. The convention serves the comparison of §6 and applies to the control rows and to the in-window rows counted in §6; the frozen hit criteria of §13.12 stay as written.

## 4. Instrument

The instrument is the one used for the windows, unchanged.

- **Class-J test, verbatim from CE v1.4.1 §13.12:** «An event qualifies as junction-class when it (a) fractures or reconfigures an institution or architecture of systemic scale — the qualification standard of the §13.9 table — **or** forces a parameter-level response from a systemic actor (a reserve release, a blockade imposed or lifted, a mandate expiry acted upon, an electoral-node resolution or its contestation); and (b) is documented by at least two independent S₀ sources.»
- **Collection:** the daily threshold scan against the SCIMS grid, together with the independent multi-vector sweep defined in the addendum of 21 October 2026 («Addendum — second collection instrument»), run for each day before reading the diaries' claims for that day, with the same battery and the rotating quiet-sector slot.
- **Miss discipline, as on 21 October:** «searched and not found» is the only way to record an empty day; a day of C₁ counts as scanned only after the sweep has run for it.
- **Cadence:** daily for each day of C₁ (the frozen protocol already prescribes daily collection through 3 November).
- **Log:** same register, same columns, with «Row it bears on» = **CONTROL C₁ (26–31 Oct)**, and the column «Scheduled?» defined in §5.

## 5. Metadata «Scheduled?»

From 26 October 2026 every new row of the register, in a window or in a control interval, carries the tag «Scheduled?». The tag classifies rows; it leaves Class-J qualification untouched.

- **S (scheduled):** the date on which the act occurs was publicly fixed before the opening of the window or interval in which it falls — by statute, published calendar, announced convocation, mandate expiry date or set election day.
- **N (unscheduled):** every other act, including an unforeseen act triggered by a scheduled node. The vote of an election is S; a coalition rupture the day after is N.
- The tag attaches to the date of occurrence: a scheduled vote with a surprising result is S.
- A row with components of both kinds carries the tag of each component.

**Reason.** CE v1.4.1 §13.3 states that «the model does not predict scheduled events; elections are placed by statute and coalition arithmetic, not by g_j», while clause (a) of the Class-J test can qualify a scheduled node («a mandate expiry acted upon», «an electoral-node resolution»). The density the model claims is the density of unscheduled acts. The comparison of §6 is therefore made on N clusters, with S clusters reported alongside.

## 6. Comparison and reading rule (fixed before collection)

**Counted quantities**, for C₁, C₁′, μ₅⁽²⁾ and μ₆⁽²⁾: the number of logged rows; the number of independent N clusters; the number of S clusters. A cluster is the set of logged rows bearing on the same act-chain (same architecture, same principal actors). Clustering is recorded in the log row by row, with its reason, on the day of logging. For μ₅⁽²⁾ the S/N tags are applied after the seal (register block of 26 October).

**Reading rule.** Let n_C be the number of independent N clusters in C₁, and n₅, n₆ those in μ₅⁽²⁾ and μ₆⁽²⁾, the two windows that bracket C₁. The reading is made after μ₆⁽²⁾ closes (6 November).

1. **n_C ≥ min(n₅, n₆) — full control.** The base rate erodes the specificity of the windows: at the measured density, a single-window hit carries no timing information. Version 1.5 states this in these terms and moves the weight of the timing claim to the in/out contrast across all windows and all control intervals.
2. **n_C = 0, with the sweep run on all six days — empty control.** The specificity of the windows holds on this interval.
3. **0 < n_C < min(n₅, n₆) — intermediate.** Reported with the counts, graded at most S₁.

The same rule applies to C₁′ on densities per day (n_C′/5 against n₅/6 and n₆/6). One interval yields a measurement of the base rate; with counts of this size no p-value is computed. The statistical treatment (Molchan point, binomial tail, clustered null) is deferred to version 1.5, over all windows and all control intervals; each further control interval requires its own addendum, registered before its collection.

## 7. Clause on the *senza vista* saturation

CE v1.4.1 §13.3 writes that «the Arajat delay (Δt₀ ≈ 22 days, §6.3) places the *senza vista* saturation in late October», which falls inside C₁. For this interval:

1. **Neither outcome of C₁ counts as a manifestation of the *senza vista* saturation.** A full control is read under §6.1 as base rate; an empty or intermediate control is read under §6.2–6.3 as a count. The sv saturation has no observable assigned in C₁; an sv observable, if one is wanted, is defined in its own pre-registration before the data for it are looked at.
2. Every Class-J act dated in C₁ counts as out-of-window, whatever its reading as a precursor of μ₈⁽²⁾.
3. No act dated in C₁ can be scored, in full or in part, for μ₆⁽²⁾, μ₇⁽²⁾ or μ₈⁽²⁾; those rows are scored on their own windows.
4. Any sv reading of an act in C₁ goes to the anomaly register, graded S₃, and enters no statistic.

The general convention «only the *con vista* coordinate is scored», for all rows, is the object of a separate decision.

## 8. Scheduled nodes known at registration

| Date (2026, UTC day) | Node | Source in the corpus |
|---|---|---|
| 27 Oct | Israeli general elections | `fonti_monitoraggio_giunzioni.md` (calendar; Al Jazeera 24/10) |
| 27 Oct | GECF summit in Moscow, Iranian President scheduled | μ₅⁽²⁾ log, energy row of 22–24 Oct (Al Jazeera 25/10) |
| 27–28 Oct | FOMC meeting | `fonti_monitoraggio_giunzioni.md` (Fed calendar) |
| 28 Oct | Africa CDC virtual meeting of health ministers | `fonti_monitoraggio_giunzioni.md` (AP 21/10) |
| 28–29 Oct | ECB Governing Council | Letter v1.0 §6 |
| 31 Oct | Mandate expiries: MINURSO, UN Verification Mission in Colombia, UNSMIL, EUFOR ALTHEA | `fonti_monitoraggio_giunzioni.md` (Security Council Report) |

Rows bearing on these nodes carry the tag S for the scheduled component. Items of the natural substrate (for example the Kīlauea eruptive-episode forecast of 30 Oct – 5 Nov) go to the anomaly register. Market-infrastructure items (prediction-market contracts expiring on 31 Oct; the Polymarket Protocol V2 switchover of 2 Nov) belong to the notes of any market-based detector and stay outside the Class-J log.

## 9. Declared limitations of this addendum

- The interval was fixed by the frozen calendar; the registration falls on 26 October, after part of that day had elapsed. C₁′ exists for this reason.
- Collection and classification are carried out by the programme's own sessions, aware of the hypothesis. A second rater, blind to dates and to the in/out label, is the object of a separate decision.
- One control interval of six days gives a single base-rate measurement.
