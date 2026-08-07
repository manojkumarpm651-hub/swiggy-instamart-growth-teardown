# The Discount Mirage — Swiggy Instamart Growth Teardown

**A growth/metrics teardown of Swiggy Instamart, built entirely from primary disclosures.**

Author: **Manoj Kumar P M** · Evidence as of **7 August 2026** · Period covered: **Q4 FY25 – Q1 FY27**

---

## The finding

Instamart's Gross Order Value has been flat for three consecutive quarters — ₹7,938 Cr, ₹7,881 Cr, ₹7,907 Cr. This was widely read as a growth stall.

It is not a stall. Across the same three quarters, Net Order Value rose **6.7%**, discount per order fell **22.5%**, and contribution margin improved from **−2.5% to −0.2%**. Instamart did not lose demand. It stopped paying for demand — and GOV, struck gross at MRP, is precisely the metric that strategy was designed to shrink.

![Three measures, three directions](assets/fig1_three_measures.png)

The harder question is what the same data says about the next phase. Swiggy has now committed to spending 0–100 bps of that margin to re-accelerate growth, on the thesis that its user base is structurally healthier after culling 4mn+ low-value users.

**That thesis does not survive the data.** Every headline improvement — retention to 61%, AOV up, contribution up — is equally well explained by portfolio pruning as by behaviour change. The metrics pruning *cannot* flatter all deteriorated: frequency hit a series low of **2.74**, GOV per user fell two quarters running, and day-adjusted order growth collapsed from **+8.2% to +1.0%**.

> **Instamart has proven it can select a better customer. It has not yet shown it can deepen one.** Selection is replicable by any competitor willing to set a minimum order value. Only deepening compounds into a moat.

**→ [Read the full memo](memo.md)** · [PDF](memo.pdf)

---

## Why this case exists

This is a **growth/metrics teardown**, built to demonstrate quantitative diagnosis and experiment design rather than strategic narrative. Three things distinguish it:

1. **It corrects the public record rather than restating it.** The consensus reading of Instamart's numbers is wrong in a way that is demonstrable from the company's own filings.
2. **Every load-bearing claim is tier-tagged and reproducible.** Run `src/analysis.py` and the numbers in the memo regenerate, including six validation checks against figures management stated independently.
3. **It commits to a falsifiable prediction.** Section 9 states in advance what would prove the thesis wrong, keyed to Q2–Q3 FY27.

---

## Exhibits

| | |
|---|---|
| **Fig 1** — [Three measures, three directions](assets/fig1_three_measures.png) | GOV flat while NOV and orders rise |
| **Fig 2** — [GOV bridge](assets/fig2_gov_bridge.png) | Volume +₹463 Cr, price/mix −₹518 Cr |
| **Fig 3** — [Who paid for the basket](assets/fig3_aov_split.png) | 77% of the AOV fall is discount withdrawal |
| **Fig 4** — [Cohort deflation](assets/fig4_cohort_deflation.png) | Expansion narrows once discount inflation is removed |
| **Fig 5** — [The frequency trap](assets/fig5_frequency.png) | Derived Instamart frequency vs. the misquoted platform figure |

---

## Method and evidence standard

All figures are tagged by tier. Nothing SEO-grade or brokerage-sourced is load-bearing.

| Tier | Meaning |
|---|---|
| **T1** | Shareholder letter, press release, audited statement, or earnings call transcript |
| **T1\*** | Q1 FY27 shareholder letter as quoted by tier-1 press; PDF not directly retrieved |
| **T2** | Derived here from T1 figures; formulas in `src/data.py` |
| **T3** | Derived using an assumption Swiggy has not disclosed; presented as sensitivity only |

**Primary sources:** Swiggy shareholder letters Q1–Q4 FY26 and audited FY26 financials (Walker Chandiok, unmodified opinion, 8 May 2026); Q4 FY26 press release; Q4 FY26 and Q1 FY27 earnings call transcripts; Capital Markets Day, 6 August 2026.

### Four traps in the public data

Documented because avoiding them *is* the analysis:

1. **The frequency figure everyone quotes is blended.** Platform frequency of 4.01 spans food delivery and quick commerce. Instamart-specific frequency is not disclosed — it is derived here, and Swiggy's CFO confirmed the composition problem on the Q1 FY27 call.
2. **The Blinkit comparison is doubly invalid.** "Instamart 68.8% vs Blinkit 95.4%" compares GOV growth to NOV growth, and Blinkit has moved ~90% of NOV to a 1P model.
3. **A sign error is circulating.** Several outlets reported Q1 FY27 contribution margin as **+0.2%**. It is **−0.2%** — the CEO states it on the call. The sign inverts the story.
4. **The cohort table is denominated in a moving unit.** It is GOV-indexed while the discount ratio moved 16 points across the same window.

---

## Reproducing the analysis

```bash
git clone https://github.com/<your-org>/instamart-teardown.git
cd instamart-teardown
pip install -r requirements.txt

python src/analysis.py           # all derived tables + validation checks
python src/generate_figures.py   # regenerates assets/*.png
python src/export_pdf.py         # builds memo.pdf from memo.md
```

`src/analysis.py` exits non-zero if any validation check fails. Current status: **6/6 passing**, including reproducing management's stated day-adjusted growth of "8.2% vs 5.5%" to within rounding.

---

## Repository layout

```
├── README.md                      you are here
├── memo.md                        the case study (canonical)
├── memo.pdf                       print/share version
├── assets/
│   ├── fig1_three_measures.png
│   ├── fig2_gov_bridge.png
│   ├── fig3_aov_split.png
│   ├── fig4_cohort_deflation.png
│   └── fig5_frequency.png
├── src/
│   ├── data.py                    canonical series, single source of truth
│   ├── analysis.py                derivations + validation checks
│   ├── generate_figures.py        exhibit generation
│   └── export_pdf.py              memo.md -> memo.pdf
├── docs/
│   ├── evidence-base.md           full working evidence log, tier-tagged
│   └── sources.md                 primary source register
└── requirements.txt
```

---

## Known limitations

Stated plainly; the alternative is a false claim to precision.

- Instamart frequency and GOV/user are **derived, not disclosed**. Formula: `orders ÷ (MTU × 3)`.
- The cohort deflation is a **sensitivity, not a measurement** — it applies a network-level NOV/GOV ratio as a proxy for cohort-level discount intensity. Two cells lack disclosed ratios and are left blank rather than estimated.
- The cohort table **has not been republished since Q2 FY26**; the two most recent cohorts are unobserved.
- **Q1 FY27 figures are T1\*** — the shareholder letter PDF could not be directly retrieved.
- **No competitor comparison is included.** Blinkit's 1P shift invalidates FY26-vintage comparisons, and no NOV-to-NOV figures from Eternal's own filings have been verified.
- A structural change is **pending**: the proposed IOCC conversion (shareholder vote 18 August 2026) would enable direct inventory ownership and an estimated ~+80 bps of contribution margin — after this memo's evidence date.

---

## Portfolio context

Part of a product management portfolio by Manoj Kumar P M. Companion cases cover market-entry strategy, AI-native 0→1 delivery, and responsible-AI risk design. This case is the quantitative-rigor entry: no build, no narrative — diagnosis, decomposition, and experiment design against primary disclosures.

*Not investment advice. An independent analysis using public filings; no affiliation with Swiggy Limited.*
