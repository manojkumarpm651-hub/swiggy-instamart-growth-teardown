"""
Canonical Instamart (Swiggy Quick Commerce) metric series.

Single source of truth for every figure and analysis in this repository.
No script should hardcode a metric — import from here.

EVIDENCE TIERS
--------------
T1   Stated in a Swiggy shareholder letter, press release, audited statement,
     or earnings call transcript.
T1*  Stated in the Q1 FY27 shareholder letter as quoted by tier-1 press;
     the letter PDF itself was not directly retrieved.
T2   Derived here from T1 figures. Formulas in derived().
T3   Derived using an assumption Swiggy has not disclosed (cohort deflation).

SOURCES
-------
S1  Q4 FY26 Shareholders' Letter, 8 May 2026 (incl. audited FY26 results)
S2  Q3 FY26 Shareholders' Letter, 29 Jan 2026
S3  Q2 FY26 Shareholders' Letter, 30 Oct 2025  <- contains the cohort table
S4  Q1 FY26 Shareholders' Letter, Jul 2025
S5  Q4 FY26 Press Release, 8 May 2026
S6  Q4 FY26 Earnings Call Transcript, 8 May 2026
S7  Q1 FY27 Earnings Call Transcript, 30 Jul 2026
S8  Q1 FY27 results coverage quoting the shareholder letter (T1*)
S9  Capital Markets Day, 6 Aug 2026

Evidence as of: 7 August 2026
Author: Manoj Kumar P M
"""

# ---------------------------------------------------------------- quarters --

QUARTERS = ["Q2FY25", "Q3FY25", "Q4FY25", "Q1FY26",
            "Q2FY26", "Q3FY26", "Q4FY26", "Q1FY27"]

# Days per quarter. Indian FY: Q1 Apr-Jun, Q2 Jul-Sep, Q3 Oct-Dec, Q4 Jan-Mar.
# Needed because Q3 (92d) vs Q4 (90d) materially distorts sequential order growth.
DAYS = {"Q2FY25": 92, "Q3FY25": 92, "Q4FY25": 90, "Q1FY26": 91,
        "Q2FY26": 92, "Q3FY26": 92, "Q4FY26": 90, "Q1FY27": 91}

# ------------------------------------------------------- disclosed metrics --

# Total completed Instamart orders, millions. T1 (S1/S2/S3); Q1FY27 T1* (11.5 Cr).
ORDERS = {"Q2FY25": 67.8, "Q3FY25": 73.2, "Q4FY25": 88.6, "Q1FY26": 92.4,
          "Q2FY26": 100.8, "Q3FY26": 106.4, "Q4FY26": 112.6, "Q1FY27": 115.0}

# Gross AOV, INR/order. T1; Q1FY27 T2 (= GOV x 10 / orders, both T1*).
AOV = {"Q2FY25": 499, "Q3FY25": 534, "Q4FY25": 527, "Q1FY26": 612,
       "Q2FY26": 697, "Q3FY26": 746, "Q4FY26": 700, "Q1FY27": 688}

# NOV as % of GOV. NOV = GOV less ALL discounts (platform- and partner-funded).
# T1; Q1FY27 T2 derived from management's stated "+3% QoQ" NOV growth (S7).
NOV_PCT = {"Q2FY25": 0.85, "Q3FY25": 0.79, "Q4FY25": 0.76, "Q1FY26": 0.74,
           "Q2FY26": 0.70, "Q3FY26": 0.69, "Q4FY26": 0.72, "Q1FY27": 0.739}

# Average Monthly Transacting Users, millions. T1; Q1FY27 T1* (1.4 Cr).
MTU = {"Q2FY25": 6.2, "Q3FY25": 7.0, "Q4FY25": 9.8, "Q1FY26": 11.1,
       "Q2FY26": 12.0, "Q3FY26": 12.8, "Q4FY26": 13.3, "Q1FY27": 14.0}

# Active dark stores at period exit. T1; Q1FY27 T1*.
STORES = {"Q2FY25": 609, "Q3FY25": 705, "Q4FY25": 1021, "Q1FY26": 1062,
          "Q2FY26": 1102, "Q3FY26": 1136, "Q4FY26": 1143, "Q1FY27": 1171}

# Orders per dark store per day, on active darkstore-days. T1. Not disclosed Q1FY27.
ORDERS_PER_STORE_DAY = {"Q2FY25": 1260, "Q3FY25": 1236, "Q4FY25": 1190,
                        "Q1FY26": 985, "Q2FY26": 1025, "Q3FY26": 1034,
                        "Q4FY26": 1093}

# GOV per sq ft of active dark store area, INR. T1. Not disclosed Q1FY27.
GOV_PER_SQFT = {"Q2FY25": 17359, "Q3FY25": 15946, "Q4FY25": 11762,
                "Q1FY26": 13163, "Q2FY26": 15287, "Q3FY26": 16571,
                "Q4FY26": 16391}

# Contribution margin, % of GOV. T1; Q1FY27 T1* (-0.2%, NOT +0.2% -- see Trap 3).
CONTRIBUTION_MARGIN = {"Q4FY25": -5.6, "Q1FY26": -4.6, "Q2FY26": -2.6,
                       "Q3FY26": -2.5, "Q4FY26": -1.8, "Q1FY27": -0.2}

# Segment Adjusted EBITDA, INR Cr. T1; Q1FY27 T1*.
ADJ_EBITDA = {"Q2FY25": -359, "Q3FY25": -578, "Q4FY25": -840, "Q1FY26": -896,
              "Q2FY26": -849, "Q3FY26": -908, "Q4FY26": -858, "Q1FY27": -778}

# Blended SWIGGY PLATFORM frequency (food delivery + quick commerce). T1.
# TRAP 1: this is NOT Instamart frequency. Included only to make the trap visible.
PLATFORM_FREQUENCY = {"Q2FY25": 4.53, "Q3FY25": 4.46, "Q4FY25": 4.22,
                      "Q1FY26": 4.13, "Q2FY26": 4.10, "Q3FY26": 4.04,
                      "Q4FY26": 4.01}

# Retained-cohort GOV index, Q0 of the Q4FY24 cohort = 100%. T1 (S3, Q2FY26).
# Rows are acquisition cohorts; columns are quarters since acquisition (Q0..Q6).
# NOTE: indexed on GOV, i.e. gross of discounts at MRP -- see Trap 4.
COHORT_INDEX = {
    "Q4FY24": [100, 240, 303, 322, 304, 346, 414],
    "Q1FY25": [105, 287, 308, 292, 333, 401],
    "Q2FY25": [121, 289, 280, 320, 387],
    "Q3FY25": [124, 261, 297, 361],
    "Q4FY25": [126, 261, 316],
    "Q1FY26": [140, 311],
    "Q2FY26": [161],
}

# Calendar order used to map a cohort cell (cohort, age) -> the quarter it falls in.
COHORT_CALENDAR = ["Q4FY24", "Q1FY25", "Q2FY25", "Q3FY25", "Q4FY25",
                   "Q1FY26", "Q2FY26", "Q3FY26", "Q4FY26"]

# NOV/GOV by quarter for cohort deflation. Q4FY24 and Q1FY25 are NOT DISCLOSED
# and are deliberately left as None rather than estimated.
COHORT_DEFLATOR = {"Q4FY24": None, "Q1FY25": None, "Q2FY25": 0.85,
                   "Q3FY25": 0.79, "Q4FY25": 0.76, "Q1FY26": 0.74,
                   "Q2FY26": 0.70, "Q3FY26": 0.69, "Q4FY26": 0.72}
DEFLATOR_BASE = 0.85  # rebased to the earliest disclosed ratio

# ------------------------------------------------------------- derivations --


def derived(q):
    """All T2 metrics for one quarter, derived from the disclosed series above.

    GOV            = orders (mn) x AOV (INR) / 10          -> INR Cr
    NOV            = GOV x (NOV/GOV)
    net AOV        = gross AOV x (NOV/GOV)
    discount/order = gross AOV - net AOV
    orders/day     = orders / days in quarter
    frequency      = orders / (MTU x 3 months)
    GOV per MTU    = GOV / MTU                             -> INR per quarter
    """
    gov = ORDERS[q] * AOV[q] / 10
    nov = gov * NOV_PCT[q]
    net_aov = AOV[q] * NOV_PCT[q]
    return {
        "quarter": q,
        "gov_cr": gov,
        "nov_cr": nov,
        "net_aov": net_aov,
        "discount_per_order": AOV[q] - net_aov,
        "orders_per_day_mn": ORDERS[q] / DAYS[q],
        "frequency": ORDERS[q] / MTU[q] / 3,
        "gov_per_mtu": gov * 1e7 / (MTU[q] * 1e6),
    }


def series(key):
    """Return (quarters, values) for a derived metric across all quarters."""
    return QUARTERS, [derived(q)[key] for q in QUARTERS]


def qoq(values):
    """Sequential % change; first element is None."""
    out = [None]
    for prev, cur in zip(values, values[1:]):
        out.append((cur / prev - 1) * 100)
    return out


def gov_bridge(q0, q1):
    """Decompose the GOV change between two quarters into volume and price/mix.

        dGOV = (dOrders x AOV_0) + (Orders_1 x dAOV)
    """
    o0, o1, a0, a1 = ORDERS[q0], ORDERS[q1], AOV[q0], AOV[q1]
    return {
        "gov_start": o0 * a0 / 10,
        "volume_effect": (o1 - o0) * a0 / 10,
        "price_mix_effect": o1 * (a1 - a0) / 10,
        "gov_end": o1 * a1 / 10,
    }


def aov_decomposition(q0, q1):
    """Split the gross-AOV change into discount withdrawal vs. real basket change."""
    d0 = AOV[q0] * (1 - NOV_PCT[q0])
    d1 = AOV[q1] * (1 - NOV_PCT[q1])
    n0, n1 = AOV[q0] * NOV_PCT[q0], AOV[q1] * NOV_PCT[q1]
    gross_delta = AOV[q1] - AOV[q0]
    share = (d0 - d1) / (AOV[q0] - AOV[q1]) if AOV[q0] != AOV[q1] else float("nan")
    return {
        "gross_aov_delta": gross_delta,
        "discount_delta": d1 - d0,
        "net_aov_delta": n1 - n0,
        "discount_share_of_fall": share,
    }


def deflated_cohorts():
    """Cohort index deflated by the disclosed NOV/GOV ratio of each cell's quarter.

    T3. The deflator is a NETWORK-level ratio used as a proxy for cohort-level
    discount intensity, which Swiggy does not disclose. Cells whose quarter has
    no disclosed ratio return None -- they are never estimated.
    """
    idx = {q: i for i, q in enumerate(COHORT_CALENDAR)}
    out = {}
    for cohort, row in COHORT_INDEX.items():
        cells = []
        for age, val in enumerate(row):
            quarter = COHORT_CALENDAR[idx[cohort] + age]
            ratio = COHORT_DEFLATOR[quarter]
            cells.append(None if ratio is None else val * ratio / DEFLATOR_BASE)
        out[cohort] = cells
    return out
