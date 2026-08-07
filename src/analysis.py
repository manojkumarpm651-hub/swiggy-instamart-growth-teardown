"""
Reproduce every derived figure quoted in memo.md, and validate the model
against management-stated numbers.

    python src/analysis.py

Exit code is non-zero if any validation check fails.
"""

import sys

from data import (QUARTERS, MTU, ORDERS, AOV, NOV_PCT, CONTRIBUTION_MARGIN,
                  COHORT_INDEX, COHORT_CALENDAR, aov_decomposition, deflated_cohorts,
                  derived, gov_bridge, qoq, series)

RULE = "-" * 100


def h(title):
    print(f"\n{RULE}\n{title}\n{RULE}")


def master_series():
    h("MASTER SERIES  (memo Appendix A)")
    hdr = (f"{'Qtr':8}{'GOV Cr':>9}{'QoQ%':>8}{'NOV Cr':>9}{'QoQ%':>8}"
           f"{'AOV':>6}{'netAOV':>8}{'disc':>6}{'ord/day':>9}{'QoQ%':>8}"
           f"{'freq':>7}{'GOV/MTU':>9}{'CM%':>7}")
    print(hdr)
    gov = [derived(q)["gov_cr"] for q in QUARTERS]
    nov = [derived(q)["nov_cr"] for q in QUARTERS]
    opd = [derived(q)["orders_per_day_mn"] for q in QUARTERS]
    g_q, n_q, o_q = qoq(gov), qoq(nov), qoq(opd)
    for i, q in enumerate(QUARTERS):
        d = derived(q)
        f = lambda v: f"{v:8.1f}" if v is not None else "     n/a"
        cm = CONTRIBUTION_MARGIN.get(q)
        print(f"{q:8}{d['gov_cr']:9.0f}{f(g_q[i])}{d['nov_cr']:9.0f}{f(n_q[i])}"
              f"{AOV[q]:6.0f}{d['net_aov']:8.0f}{d['discount_per_order']:6.0f}"
              f"{d['orders_per_day_mn']:9.3f}{f(o_q[i])}{d['frequency']:7.2f}"
              f"{d['gov_per_mtu']:9.0f}"
              f"{cm:7.1f}" if cm is not None else "    n/a")


def bridges():
    for q0, q1 in [("Q3FY26", "Q4FY26"), ("Q4FY26", "Q1FY27")]:
        h(f"GOV BRIDGE  {q0} -> {q1}   (memo section 3)")
        b = gov_bridge(q0, q1)
        print(f"  {q0} GOV                {b['gov_start']:10.0f} INR Cr")
        print(f"    volume effect        {b['volume_effect']:+10.0f}")
        print(f"    price/mix effect     {b['price_mix_effect']:+10.0f}")
        print(f"  {q1} GOV                {b['gov_end']:10.0f} INR Cr")

        a = aov_decomposition(q0, q1)
        print(f"\n  AOV DECOMPOSITION (INR/order)")
        print(f"    gross AOV       {AOV[q0]:4.0f} -> {AOV[q1]:4.0f}"
              f"  ({a['gross_aov_delta']:+.0f})")
        print(f"    discount/order  {AOV[q0]*(1-NOV_PCT[q0]):4.0f} -> "
              f"{AOV[q1]*(1-NOV_PCT[q1]):4.0f}  ({a['discount_delta']:+.0f})")
        print(f"    net AOV         {AOV[q0]*NOV_PCT[q0]:4.0f} -> "
              f"{AOV[q1]*NOV_PCT[q1]:4.0f}  ({a['net_aov_delta']:+.0f})")
        if a["discount_share_of_fall"] == a["discount_share_of_fall"]:
            print(f"    -> discount withdrawal explains "
                  f"{a['discount_share_of_fall']*100:.0f}% of the gross AOV fall")


def engagement():
    h("ENGAGEMENT: the metrics composition cannot flatter  (memo section 5)")
    print(f"{'Qtr':8}{'MTU mn':>9}{'orders mn':>11}{'frequency':>11}{'GOV/MTU':>10}")
    for q in QUARTERS:
        d = derived(q)
        print(f"{q:8}{MTU[q]:9.1f}{ORDERS[q]:11.1f}{d['frequency']:11.2f}"
              f"{d['gov_per_mtu']:10.0f}")

    print("\n  Q4FY26 -> Q1FY27 divergence:")
    dm = (MTU["Q1FY27"] / MTU["Q4FY26"] - 1) * 100
    do = (ORDERS["Q1FY27"] / ORDERS["Q4FY26"] - 1) * 100
    inc_orders = ORDERS["Q1FY27"] - ORDERS["Q4FY26"]
    inc_users = MTU["Q1FY27"] - MTU["Q4FY26"]
    print(f"    MTU    {dm:+.1f}%   orders {do:+.1f}%")
    print(f"    incremental orders/month per incremental user: "
          f"{inc_orders/3/inc_users:.2f}")
    print(f"    vs. existing base frequency: {derived('Q4FY26')['frequency']:.2f}")


def cohorts():
    h("COHORT ANALYSIS  (memo section 6)")
    ages = range(7)
    print("RAW (GOV-indexed, as disclosed)")
    print(f"  {'cohort':9}" + "".join(f"{'Q'+str(a):>8}" for a in ages))
    for c, row in COHORT_INDEX.items():
        print(f"  {c:9}" + "".join(f"{v:8.0f}" for v in row))

    print("\nDEFLATED by disclosed NOV/GOV  (T3; 'n/d' = ratio not disclosed)")
    defl = deflated_cohorts()
    print(f"  {'cohort':9}" + "".join(f"{'Q'+str(a):>8}" for a in ages))
    for c, row in defl.items():
        print(f"  {c:9}" + "".join("     n/d" if v is None else f"{v:8.0f}"
                                   for v in row))

    print("\nSAME-AGE TEST, oldest -> newest cohort (fully-disclosed cells only)")
    for age in range(1, 5):
        vals = [(c, r[age]) for c, r in defl.items()
                if len(r) > age and r[age] is not None]
        if len(vals) > 1:
            chg = (vals[-1][1] / vals[0][1] - 1) * 100
            print(f"  age Q{age}: {vals[0][0]}={vals[0][1]:.0f} -> "
                  f"{vals[-1][0]}={vals[-1][1]:.0f}   ({chg:+.0f}%)")

    print("\n  Entry spend (Q0), deflated, where disclosed:")
    for c, row in defl.items():
        if row[0] is not None:
            print(f"    {c}: {row[0]:.0f}")


def validate():
    """Check derivations against figures management stated independently."""
    h("VALIDATION")
    checks, failures = [], 0

    # Management (Q4FY26 letter): "better sequential volume growth in Q4
    # (8.2% vs 5.5%, adjusted for number of days)".
    opd = {q: derived(q)["orders_per_day_mn"] for q in QUARTERS}
    q4 = (opd["Q4FY26"] / opd["Q3FY26"] - 1) * 100
    q3 = (opd["Q3FY26"] / opd["Q2FY26"] - 1) * 100
    checks.append(("day-adjusted order growth Q3->Q4FY26", q4, 8.2, 0.15))
    checks.append(("day-adjusted order growth Q2->Q3FY26", q3, 5.5, 0.30))

    # Q4FY26 letter: NOV INR 5,675 Cr, "sequential growth at 4%".
    nov_q4 = derived("Q4FY26")["nov_cr"]
    checks.append(("Q4FY26 NOV (INR Cr)", nov_q4, 5675, 15))
    nov_qoq = (nov_q4 / derived("Q3FY26")["nov_cr"] - 1) * 100
    checks.append(("Q4FY26 NOV QoQ growth", nov_qoq, 4.0, 0.6))

    # Q4FY26 press release / letter: GOV INR 7,881 Cr.
    checks.append(("Q4FY26 GOV (INR Cr)", derived("Q4FY26")["gov_cr"], 7881, 10))
    # Q1FY27 (T1*): GOV INR 7,907 Cr.
    checks.append(("Q1FY27 GOV (INR Cr)", derived("Q1FY27")["gov_cr"], 7907, 10))

    for label, got, expected, tol in checks:
        ok = abs(got - expected) <= tol
        failures += 0 if ok else 1
        print(f"  [{'PASS' if ok else 'FAIL'}] {label:42} "
              f"derived={got:9.2f}  stated={expected:9.2f}")

    print(f"\n  {len(checks) - failures}/{len(checks)} checks passed")
    return failures


if __name__ == "__main__":
    master_series()
    bridges()
    engagement()
    cohorts()
    sys.exit(1 if validate() else 0)
