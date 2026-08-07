"""
Generate every exhibit in memo.md from the canonical series in data.py.

    python src/generate_figures.py

Writes PNGs to ../assets/. Deterministic: same input, same output.
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from data import (AOV, COHORT_INDEX, MTU, NOV_PCT, ORDERS, PLATFORM_FREQUENCY,
                  QUARTERS, aov_decomposition, deflated_cohorts, derived,
                  gov_bridge)

ASSETS = os.path.join(os.path.dirname(__file__), "..", "assets")

# Muted palette; readable in print and greyscale.
INK      = "#1a1a1a"
MUTED    = "#8a8a8a"
GRID     = "#e4e4e4"
ACCENT   = "#c1440e"   # the number that matters
SUPPORT  = "#2b6a8f"
NEUTRAL  = "#b0b0b0"
POSITIVE = "#2e7d5b"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 200,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "figure.facecolor": "white",
})

SOURCE = ("Source: Swiggy shareholder letters Q1\u2013Q4 FY26, Q1 FY27 results, "
          "earnings call transcripts. Q1 FY27 figures are T1*.")


def _finish(fig, ax, title, subtitle, filename, note=None):
    ax.set_title(subtitle, fontsize=9.5, color=MUTED, loc="left", pad=6)
    fig.suptitle(title, fontsize=12.5, fontweight="bold", x=0.125,
                 ha="left", y=0.99)
    ax.grid(axis="y", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)
    caption = SOURCE if note is None else f"{note}\n{SOURCE}"
    fig.text(0.125, -0.055, caption, fontsize=6.8, color=MUTED, ha="left",
             va="top", wrap=True)
    path = os.path.join(ASSETS, filename)
    fig.savefig(path)
    plt.close(fig)
    print(f"  wrote {filename}")


def fig1_three_measures():
    """The thesis in one image: GOV flat, NOV up, orders up."""
    # Based at Q3 FY26 -- the quarter GOV growth stops and the three measures
    # separate. Indexing earlier lets GOV and NOV converge and hides the point.
    qs = ["Q3FY26", "Q4FY26", "Q1FY27"]
    gov = [derived(q)["gov_cr"] for q in qs]
    nov = [derived(q)["nov_cr"] for q in qs]
    opd = [derived(q)["orders_per_day_mn"] for q in qs]
    idx = lambda s: [v / s[0] * 100 for v in s]

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    lines = [(idx(opd), POSITIVE, "Orders per day, quarter-length adjusted"),
             (idx(nov), SUPPORT, "NOV \u2014 net of all discounts"),
             (idx(gov), ACCENT, "GOV \u2014 gross, struck at MRP")]
    for vals, colour, label in lines:
        ax.plot(qs, vals, marker="o", ms=5, lw=2.3, color=colour, label=label)
        ax.annotate(f"{vals[-1]:.1f}", (len(qs) - 1, vals[-1]),
                    textcoords="offset points", xytext=(9, -3), color=colour,
                    fontsize=9.5, fontweight="bold")
    ax.axhline(100, color=NEUTRAL, lw=0.9, ls=":")
    ax.annotate("Three flat GOV quarters.\nEverything underneath moved.",
                xy=(0.03, 0.95), xycoords="axes fraction", va="top",
                fontsize=8.4, color=INK,
                bbox=dict(boxstyle="round,pad=0.45", fc="#faf6f2", ec=GRID))
    ax.set_ylabel("Indexed, Q3 FY26 = 100")
    ax.legend(frameon=False, loc="lower left", fontsize=8.4)
    ax.set_xlim(-0.12, len(qs) - 0.68)
    ax.set_ylim(97, 110)
    _finish(fig, ax,
            "The stall is a discount artifact",
            "Three measures of the same business, three directions",
            "fig1_three_measures.png",
            note="Orders per day adjusts for quarter length "
                 "(Q3 FY26 92d, Q4 FY26 90d, Q1 FY27 91d).")


def fig2_gov_bridge():
    """Waterfall: volume vs price/mix, Q3->Q4 FY26."""
    b = gov_bridge("Q3FY26", "Q4FY26")
    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    labels = ["Q3 FY26\nGOV", "Volume\n(+6.2mn orders)",
              "Price / mix\n(AOV \u2212\u20b946)", "Q4 FY26\nGOV"]
    start, vol, price, end = (b["gov_start"], b["volume_effect"],
                              b["price_mix_effect"], b["gov_end"])
    base = min(start, end) * 0.965
    ax.bar(0, start - base, bottom=base, color=NEUTRAL, width=0.6)
    ax.bar(1, vol, bottom=start, color=POSITIVE, width=0.6)
    ax.bar(2, price, bottom=start + vol, color=ACCENT, width=0.6)
    ax.bar(3, end - base, bottom=base, color=NEUTRAL, width=0.6)
    ax.plot([0.3, 0.7], [start, start], color=MUTED, lw=0.8, ls=":")
    ax.plot([1.3, 1.7], [start + vol, start + vol], color=MUTED, lw=0.8, ls=":")
    ax.plot([2.3, 2.7], [end, end], color=MUTED, lw=0.8, ls=":")
    for x, v, txt, col in [(0, start, f"\u20b9{start:,.0f}", INK),
                           (1, start + vol, f"+\u20b9{vol:,.0f}", POSITIVE),
                           (2, start + vol, f"\u2212\u20b9{abs(price):,.0f}", ACCENT),
                           (3, end, f"\u20b9{end:,.0f}", INK)]:
        off = 6 if x != 2 else -14
        ax.annotate(txt, (x, v), ha="center", textcoords="offset points",
                    xytext=(0, off), fontsize=9, fontweight="bold", color=col)
    ax.set_xticks(range(4))
    ax.set_xticklabels(labels, fontsize=8.5, color=INK)
    ax.set_ylim(base, start + vol + abs(price) * 0.55)
    ax.set_ylabel("INR Cr")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    _finish(fig, ax,
            "Volume grew. Price gave it back.",
            "Instamart GOV bridge, Q3 FY26 \u2192 Q4 FY26",
            "fig2_gov_bridge.png")


def fig3_aov_split():
    """Gross AOV = net AOV + discount per order."""
    qs = ["Q1FY26", "Q2FY26", "Q3FY26", "Q4FY26", "Q1FY27"]
    net = [AOV[q] * NOV_PCT[q] for q in qs]
    disc = [AOV[q] - n for q, n in zip(qs, net)]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.bar(qs, net, color=SUPPORT, width=0.55, label="Net AOV (customer's own spend)")
    ax.bar(qs, disc, bottom=net, color=ACCENT, width=0.55, alpha=0.85,
           label="Discount per order (Swiggy's spend)")
    for i, q in enumerate(qs):
        ax.annotate(f"\u20b9{net[i]:.0f}", (i, net[i] / 2), ha="center",
                    va="center", color="white", fontsize=8.5, fontweight="bold")
        ax.annotate(f"\u20b9{disc[i]:.0f}", (i, net[i] + disc[i] / 2), ha="center",
                    va="center", color="white", fontsize=8.5, fontweight="bold")
        ax.annotate(f"\u20b9{AOV[q]:.0f}", (i, AOV[q]), ha="center",
                    textcoords="offset points", xytext=(0, 5), fontsize=8.5,
                    color=INK, fontweight="bold")
    a = aov_decomposition("Q3FY26", "Q4FY26")
    ax.annotate(f"Q3\u2192Q4: {a['discount_share_of_fall']*100:.0f}% of the "
                f"\u20b946 AOV fall\nis discount withdrawal, not smaller baskets",
                xy=(0.98, 0.965), xycoords="axes fraction", ha="right", va="top",
                fontsize=8.2, color=INK,
                bbox=dict(boxstyle="round,pad=0.45", fc="#faf6f2", ec=GRID))
    ax.set_ylabel("INR per order")
    ax.set_ylim(0, max(AOV[q] for q in qs) * 1.22)
    ax.legend(frameon=False, loc="lower left", fontsize=8.2, ncol=1)
    _finish(fig, ax,
            "Who was paying for the basket",
            "Gross AOV decomposed into customer spend and platform discount",
            "fig3_aov_split.png")


def fig4_cohorts():
    """Raw vs deflated cohort index, side by side."""
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.3), sharey=True)
    defl = deflated_cohorts()
    cmap = plt.cm.viridis
    cohorts = list(COHORT_INDEX)
    colors = {c: cmap(i / max(len(cohorts) - 1, 1)) for i, c in enumerate(cohorts)}

    for ax, data, title in [(axes[0], COHORT_INDEX, "As disclosed (GOV-indexed)"),
                            (axes[1], defl, "Deflated by disclosed NOV/GOV (T3)")]:
        for c in cohorts:
            row = data[c]
            xs = [i for i, v in enumerate(row) if v is not None]
            ys = [v for v in row if v is not None]
            if len(ys) >= 1:
                ax.plot(xs, ys, marker="o", ms=3.2, lw=1.5, color=colors[c], label=c)
        ax.set_xlabel("Quarters since acquisition")
        ax.set_title(title, fontsize=9, color=MUTED, loc="left", pad=6)
        ax.grid(color=GRID, linewidth=0.7)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Cohort spend index (Q4 FY24 cohort Q0 = 100)")
    axes[1].legend(frameon=False, fontsize=7.2, ncol=2, loc="lower right",
                   title="Cohort", title_fontsize=7.2)
    axes[1].annotate("Same-age gaps narrow\nor invert once discount\ninflation is removed",
                     xy=(0.03, 0.96), xycoords="axes fraction", va="top",
                     fontsize=7.8, color=INK,
                     bbox=dict(boxstyle="round,pad=0.4", fc="#faf6f2", ec=GRID))
    fig.suptitle("Cohort expansion, before and after correcting for discounts",
                 fontsize=12.5, fontweight="bold", x=0.09, ha="left", y=1.0)
    fig.text(0.09, -0.02,
             "T3. Deflator is a network-level NOV/GOV ratio used as a proxy for "
             "cohort-level discount intensity, which Swiggy does not disclose.\n"
             "Cells whose quarter has no disclosed ratio are omitted, not estimated. "
             + SOURCE,
             fontsize=6.8, color=MUTED, ha="left", va="top")
    path = os.path.join(ASSETS, "fig4_cohort_deflation.png")
    fig.savefig(path)
    plt.close(fig)
    print("  wrote fig4_cohort_deflation.png")


def fig5_frequency():
    """Derived Instamart frequency vs the platform figure everyone misquotes."""
    inst = [derived(q)["frequency"] for q in QUARTERS]
    plat = [PLATFORM_FREQUENCY.get(q) for q in QUARTERS]
    xs_p = [i for i, v in enumerate(plat) if v is not None]
    ys_p = [v for v in plat if v is not None]

    fig, ax = plt.subplots(figsize=(7.8, 4.3))
    ax.plot(xs_p, ys_p, marker="s", ms=4, lw=1.8, color=NEUTRAL, ls="--",
            label="Swiggy PLATFORM frequency (food + quick commerce) \u2014 T1")
    ax.plot(range(len(QUARTERS)), inst, marker="o", ms=4.8, lw=2.3, color=ACCENT,
            label="Instamart frequency, derived: orders \u00f7 (MTU \u00d7 3) \u2014 T2")
    ax.annotate(f"{inst[-1]:.2f}\nseries low", (len(QUARTERS) - 1, inst[-1]),
                textcoords="offset points", xytext=(-6, -34), color=ACCENT,
                fontsize=8.5, fontweight="bold", ha="center")
    ax.annotate("Trap: this blended figure is\nwidely misquoted as Instamart's",
                xy=(1.2, 4.5), fontsize=7.8, color=MUTED)
    ax.set_xticks(range(len(QUARTERS)))
    ax.set_xticklabels(QUARTERS, fontsize=8)
    ax.set_ylabel("Orders per user per month")
    ax.set_ylim(2.2, 5.0)
    ax.legend(frameon=False, loc="upper right", fontsize=8)
    _finish(fig, ax,
            "The frequency figure everyone quotes is the wrong one",
            "Instamart-specific engagement has fallen to a series low",
            "fig5_frequency.png",
            note="Swiggy does not disclose Instamart-specific frequency; "
                 "the red series is derived. Platform frequency not disclosed "
                 "for Q1 FY27.")


if __name__ == "__main__":
    os.makedirs(ASSETS, exist_ok=True)
    print("Generating figures ->", os.path.normpath(ASSETS))
    fig1_three_measures()
    fig2_gov_bridge()
    fig3_aov_split()
    fig4_cohorts()
    fig5_frequency()
    print("Done.")
