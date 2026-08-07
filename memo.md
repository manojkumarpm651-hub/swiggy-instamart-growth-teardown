# The Discount Mirage

### What Instamart's flat GOV is actually telling us — and the bet Swiggy is about to place against it

**Author:** Manoj Kumar P M
**Case type:** Growth / Metrics Teardown
**Evidence as of:** 7 August 2026
**Covers:** Q4 FY25 – Q1 FY27 (Jan 2025 – Jun 2026)

---

## Bottom line up front

Instamart's Gross Order Value has been flat for three consecutive quarters — ₹7,938 Cr, ₹7,881 Cr, ₹7,907 Cr. The market read this as a growth stall. **It is not a stall. It is the visible signature of a deliberate strategy, and the metric everyone is watching is the one Swiggy set out to shrink.**

Across those same three quarters, Net Order Value rose 6.7%, discount per order fell 22%, and contribution margin improved from −2.5% to −0.2%. Instamart did not lose demand. It stopped paying for demand.

That is the good news, and it is genuinely impressive execution. The problem is what the same data says about the *next* phase.

Swiggy has now declared it will spend 0–100 bps of that hard-won margin to re-accelerate growth, on the stated thesis that its user base is structurally healthier after culling 4mn+ low-value users. **The evidence for "structurally healthier" does not survive scrutiny.** Every headline improvement — retention up to 61%, AOV up, contribution up — is equally well explained by portfolio pruning as by genuine behaviour change. And three engagement metrics that pruning *cannot* flatter are all deteriorating: purchase frequency is at a series low of 2.74, GOV per user has fallen two quarters running, and day-adjusted order growth collapsed from +8.2% to +1.0% in Q1 FY27.

**Instamart has proven it can select a better customer. It has not yet produced evidence that it can deepen one.** Selection is replicable by any competitor willing to set a minimum order value. Deepening is the only thing that becomes a moat.

**Recommendation:** proceed with the growth re-acceleration, but instrument it to distinguish selection from deepening before the store expansion commits fixed cost. Four experiments, detailed in §8, would resolve this within two quarters. If Swiggy cannot show cohort-held frequency gains by Q3 FY27, it is buying volume again — and will re-import precisely the users it spent four quarters expelling.

---

## 1. Why this question, and why now

Instamart is the most-watched line item in Indian consumer tech, and the public narrative around it is measurably wrong. That gap is the opportunity.

The decision under examination is live and unresolved. As of 30 July 2026, management has committed to re-accelerating growth while holding contribution margin in a 0 to −100 bps band, and to opening more dark stores in Q2 FY27 than in the previous four quarters combined. That is a real bet with a real cost, made on a specific empirical claim about user quality. This memo tests that claim.

**The headline question:** *Is Instamart's differentiation-and-premium-cohort strategy producing a structurally better business, or a better-filtered one?*

The distinction matters because it determines whether the growth spend compounds or evaporates.

---

## 2. Evidence standard

Portfolio-grade analysis requires that every load-bearing number be traceable. All figures are tagged:

| Tier | Meaning |
|---|---|
| **T1** | Stated in a Swiggy shareholder letter, press release, audited statement, or earnings call transcript |
| **T1\*** | Stated in the Q1 FY27 shareholder letter as quoted by tier-1 press; **letter PDF not directly retrieved** |
| **T2** | Derived by us from T1 figures; formula shown, fully reproducible |
| **T3** | Derived using an assumption Swiggy has not disclosed; presented as sensitivity only |

Sources: Q1–Q4 FY26 shareholder letters and audited FY26 financials (Walker Chandiok, unmodified opinion, 8 May 2026); Q4 FY26 press release; Q4 FY26 and Q1 FY27 earnings call transcripts; Capital Markets Day, 6 August 2026.

**Deliberately excluded:** third-party market-share estimates, brokerage targets, and SEO-grade aggregators. Where a competitor figure is unavoidable it is marked and used directionally only.

### 2a. Four traps in the public data

Standard teardowns of this business fail on at least one of these. Each is documented because avoiding them *is* the analysis.

**Trap 1 — the frequency figure everyone quotes is the wrong one.** Commentary widely cites platform frequency of 4.01, declining four straight quarters, as evidence of Instamart disengagement. **4.01 is the blended Swiggy platform figure**, spanning food delivery and quick commerce. Instamart-specific frequency is not disclosed. Swiggy's CFO confirmed the composition problem directly on the Q1 FY27 call: the platform decline is *"a mix impact… Quick Commerce has lower frequency compared to food delivery."* We derive the Instamart-specific series in §5.

**Trap 2 — the Blinkit comparison is doubly invalid.** The ubiquitous "Instamart 68.8% vs Blinkit 95.4%" compares Instamart's **GOV** growth to Blinkit's **NOV** growth — different metrics — and Blinkit has additionally shifted ~90% of NOV to an inventory-led 1P model, changing revenue recognition. Any comparison must be NOV-to-NOV with the model caveat stated.

**Trap 3 — a sign error is circulating.** Multiple outlets reported Q1 FY27 contribution margin as **+0.2% positive**. It is **−0.2%**. The CEO states it plainly on the call: *"we closed the last quarter at -0.2."* Monthly breakeven was achieved in May 2026; the quarter as a whole remained marginally negative. The sign inverts the story.

**Trap 4 — the cohort table is denominated in a moving unit.** Swiggy's cohort spend table is indexed on GOV, which is gross of discounts and struck at MRP — while the discount ratio moved 16 percentage points across the same window. Read raw, it overstates real spend growth. Corrected in §6.

---

## 3. The headline correction: three measures, three directions

The single most important fact in this dataset is that the same quarter moves three different ways depending on which number you pick up.

**Q3 FY26 → Q4 FY26** *(T1 / T2)*

| Measure | Change | Direction |
|---|---|---|
| GOV | ₹7,937 Cr → ₹7,882 Cr | **−0.7%** |
| NOV (GOV less all discounts) | ₹5,477 Cr → ₹5,675 Cr | **+3.6%** |
| Orders, day-adjusted | 1.157 → 1.251 mn/day | **+8.2%** |

The day-adjusted figure reproduces Swiggy's own stated "8.2% vs 5.5%" **exactly** once you account for Q3 having 92 days and Q4 having 90. That match validates the model and is worth stating: the reconciliation is the proof the derivation is sound.

**GOV bridge, Q3 → Q4 FY26** *(T2)*

```
Q3 FY26 GOV                          ₹7,937 Cr
  volume effect   (+6.2mn orders)      +₹463 Cr
  price/mix effect (AOV −₹46)          −₹518 Cr
Q4 FY26 GOV                          ₹7,882 Cr
```

Volume was positive and accelerating. **The entire decline sits in the AOV term.**

And the AOV term is mostly Swiggy spending less, not customers buying less:

| Per order | Q3 FY26 | Q4 FY26 | Δ |
|---|---|---|---|
| Gross AOV | ₹746 | ₹700 | **−₹46** |
| Discount per order | ₹231 | ₹196 | −₹35 |
| **Net AOV** | ₹515 | ₹504 | **−₹11** |

**77% of the gross AOV decline is discount withdrawal. Only 23% is smaller baskets.**

### 3a. It is a pattern, not a quarter

One quarter could be noise. Three is a strategy with a signature. *(T1 / T1\* / T2)*

| | Q3 FY26 | Q4 FY26 | Q1 FY27 |
|---|---|---|---|
| GOV (₹ Cr) | 7,937 | 7,882 | 7,907 |
| NOV (₹ Cr) | 5,477 | 5,675 | ~5,845 |
| NOV/GOV | 69% | 72% | ~74% |
| Gross AOV | ₹746 | ₹700 | ₹688 |
| Discount/order | ₹231 | ₹196 | **₹179** |
| **Net AOV** | ₹515 | ₹504 | **₹508** |
| Contribution margin | −2.5% | −1.8% | **−0.2%** |

Across three quarters: GOV −0.4%, **NOV +6.7%**, discount per order **−22.5%**, contribution margin **+230 bps**.

In Q1 FY27 the pattern is at its cleanest: gross AOV fell ₹12, discount per order fell ₹17, and **net AOV actually rose ₹4**. Customers spent slightly more of their own money per order while Swiggy spent materially less of its own.

> **This is the memo's first finding, and it should reframe how the business is discussed.** Instamart spent three quarters converting subsidy into margin at roughly constant gross volume. Reading GOV as a demand signal during a deliberate discount withdrawal is a category error. Anyone leading with "Instamart stalled" has mistaken the instrument for the patient.

---

## 4. What it cost, and what it bought

The discipline was not free, and Swiggy's own disclosures quantify both sides with unusual candour.

**The no-fee campaign is a company-documented natural experiment.** In Q3 FY26 Swiggy introduced "no-fee above ₹299" — the third in a sequence of consumer-facing investments (Maxxsaver in Q1, non-grocery push in Q2). The Q3 letter states that underlying improvements delivered *"over 100 bps planned improvement in Contribution margin QoQ"*, but that most of it was reinvested into the campaign, leaving realised improvement at **9 bps**.

So the campaign cost roughly **90–100 bps of contribution margin in a single quarter**. What it returned, in management's own words: *"limited success"*, *"lesser incrementality of orders than we had hoped for."* Day-adjusted order growth that quarter was +5.6%.

It was withdrawn in January 2026. The following quarter, day-adjusted order growth **rose to +8.2%** and contribution margin improved 65 bps.

**Volume growth accelerated after the incentive was removed.** That is a disclosed, adverse-to-management-interest data point, and it is the single best-evidenced item in the dataset. It establishes that at least one major inducement had negative measured ROI — which is the empirical foundation for the discipline strategy that followed.

**One caveat that belongs in the same breath.** In Q1 FY27, Instamart revenue grew 13% QoQ against NOV growth of just 3%, and adjusted revenue per order rose from ₹97 to ₹108. The CFO attributes this to three levers — brand take-rate renegotiation, advertising, and **user fees**: *"we did experiment with a few levers around no fee… In the previous quarter, we have been able to now monetize better on the user side."* Plainly: fees came back. A meaningful share of the march to breakeven is not efficiency but higher consumer prices. That is a legitimate lever, but it has a ceiling, and it is exposed to competitors who choose not to charge.

---

## 5. The metrics that pruning cannot flatter

Culling low-value users mechanically improves every *average*. It cannot manufacture engagement. So the honest test of user-base health lives in the metrics that survive composition effects.

**Derived Instamart frequency** — `orders ÷ (MTU × 3)`, orders per Instamart user per month *(T2)*:

| Q2FY25 | Q3FY25 | Q4FY25 | Q1FY26 | Q2FY26 | Q3FY26 | Q4FY26 | Q1FY27 |
|---|---|---|---|---|---|---|---|
| 3.65 | 3.49 | 3.01 | 2.77 | 2.80 | 2.77 | 2.82 | **2.74** |

Frequency fell 23% from Q2 FY25 to Q1 FY26, went flat for four quarters, and in Q1 FY27 **hit a series low**. Swiggy's own Q3 FY26 letter corroborates the plateau — *"frequencies remaining flat QoQ"* — which is a useful independent check on our derivation.

**GOV per user per quarter** *(T2)*: ₹5,094 → ₹5,855 → ₹6,201 → ₹5,926 → **₹5,648**. Two consecutive quarterly declines, and Q1 FY27 is below Q2 FY26.

This matters more than it first appears, because **these are the metrics Swiggy itself nominated.** The Q2 FY26 letter states that GOV/sq ft and spend per user *"are the real determinants of progress in platform economics."* Both have since turned down — GOV/sq ft peaked at ₹16,571 in Q3 FY26 and has declined since. The memo holds management to its own choice of yardstick.

**The Q1 FY27 divergence is the sharpest single observation in the dataset** *(T1\* / T2)*:

- MTU: 13.3mn → 14.0mn, **+5.3%**
- Orders: 112.6mn → 115.0mn, **+2.1%**
- Day-adjusted order growth: **+8.2% → +1.0%**

Swiggy added 0.7mn users and got 2.4mn incremental orders per quarter out of them — roughly 1.1 orders per new user per month, against a base of 2.74. **The users being added transact at well under half the rate of the existing base.** Volume growth did not merely decelerate; it nearly stopped, in the same quarter that the user base grew fastest in three quarters.

That is the opposite of what a successful premiumisation strategy produces.

---

## 6. Adjudicating the differentiation claim: the cohort table

Swiggy's strongest public evidence for differentiation is the retained-cohort spend table in the Q2 FY26 letter, indexed to the Q4 FY24 cohort's acquisition quarter *(T1)*:

| Cohort | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|
| Q4'FY24 | 100% | 240% | 303% | 322% | 304% | 346% | 414% |
| Q1'FY25 | 105% | 287% | 308% | 292% | 333% | 401% | |
| Q2'FY25 | 121% | 289% | 280% | 320% | 387% | | |
| Q3'FY25 | 124% | 261% | 297% | 361% | | | |
| Q4'FY25 | 126% | 261% | 316% | | | | |
| Q1'FY26 | 140% | 311% | | | | | |
| Q2'FY26 | 161% | | | | | | |

**Read raw, it is compelling.** Entry spend rises monotonically, 100 → 161. Newer users arrive spending 61% more. At age Q1, the newest observable cohort out-earns the oldest by 30%.

**But the index is denominated in GOV** — gross of discounts, struck at MRP — while NOV/GOV moved from 85% to 69% and back to 74% across exactly this window. A cohort shifting into heavily-discounted non-grocery categories will show GOV expansion that overstates what it actually spent.

**Correcting for this** *(T3 — deflating each cell by the disclosed NOV/GOV ratio of the quarter it falls in, rebased to Q2 FY25 = 0.85; the Q4 FY24 and Q1 FY25 ratios are **not disclosed** and are left blank rather than estimated):*

| Cohort | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|
| Q4'FY24 | n/d | n/d | 303 | 299 | 272 | 301 | 341 |
| Q1'FY25 | n/d | 287 | 286 | 261 | 290 | 330 | |
| Q2'FY25 | 121 | 269 | 250 | 279 | 319 | | |
| Q3'FY25 | 115 | 233 | 259 | 297 | | | |
| Q4'FY25 | 113 | 227 | 260 | | | | |
| Q1'FY26 | 122 | 256 | | | | | |
| Q2'FY26 | 133 | | | | | | |

Same-age comparison, oldest cohort → newest, on deflated values:

| Age | Change |
|---|---|
| Q1 | **−11%** |
| Q2 | **−14%** |
| Q3 | −1% |
| Q4 | +17% |

**The deflation splits the finding cleanly, and the split is the answer:**

- **Selection is real.** Deflated entry spend still rises (121 → 133, +10% from the Q2 FY25 to Q2 FY26 cohorts). Newer users genuinely do arrive spending more, even after stripping discount inflation. The curation strategy works.
- **Deepening is not improving.** Once discount inflation is removed, newer cohorts do **not** expand faster than older ones at comparable ages — at ages Q1 and Q2 they are materially worse. Most of the apparent expansion in the raw table is a discount-and-mix artifact.

*This deflation uses a network-level ratio as a proxy for cohort-level discount intensity, which Swiggy does not disclose. It is a sensitivity, not a measurement. Two cells are unavailable and left blank. Directionally, however, it is the correct adjustment, and the conclusion is robust across ages Q1–Q3.*

---

## 7. The retention trap — and why management's best counter-evidence does not land

The strongest challenge to everything above arrived on the Q1 FY27 call: **one-month retention rose to 61%, from ~55% a year earlier — the highest Swiggy has recorded.** Taken at face value, that looks like direct proof of deepening.

**It is not, and the reason is arithmetic.**

Swiggy shed **4mn+ low-value, low-frequency users** over this period. If you remove the users least likely to return, **average retention rises mechanically, with zero change in any individual's behaviour.** A 55% → 61% move is precisely what a pure composition effect predicts.

The 61% figure is therefore consistent with both hypotheses and **discriminates between neither.** To separate them you would need same-cohort retention tracked through the cull, or retention measured only among users who were already retained before it. Swiggy discloses neither.

And the metric that composition *cannot* flatter — frequency — went the other way, to a series low, in the same quarter.

**Management has independently reached the same conclusion.** On the Q1 FY27 call the CEO retrospectively demoted the entire FY26 AOV story:

> *"When we did Max Saver last year, I think that should have been seen more as a tactic than a strategy… Looking back, I think we could have done even more to cement more distinctive positioning for Instamart."*

This deserves to be sat with. In Q2 FY26, Maxxsaver-driven AOV expansion was presented to shareholders as evidence that *"our efforts to win wallet-share are bearing fruit."* Nine months later, its author calls it a tactic. The CFO now adds that AOV is *"something that we are not banking on going forward,"* with growth to come instead from user count and frequency.

The differentiation narrative that anchored FY26 has been disowned by the people who wrote it. On the current push, the CEO says *"still early days"* — the same phrase as the previous quarter's *"early green shoots."* Two consecutive quarters of "early."

### Verdict on the headline question

> **Instamart has demonstrably improved the *composition* of its user base. It has not yet produced evidence that it has changed the *behaviour* of any individual user.**
>
> Retention up, AOV up, contribution up — every headline improvement is consistent with a portfolio-pruning story. The metrics that pruning cannot explain (frequency, GOV/user, day-adjusted volume) are all deteriorating. Differentiation is currently operating as an **acquisition filter, not a retention engine.**
>
> This matters because a filter is replicable by any competitor willing to set a minimum order value. Only deepening compounds into a moat.

---

## 8. The decision, and the recommendation

The original framing of this decision — hold discipline or re-accelerate — has been answered by disclosure and is closed. Management has chosen: contribution margin guidance of 0 to −100 bps, more stores in Q2 FY27 than in the prior four quarters combined, and a Capital Markets Day target of ~₹10,000 Cr adjusted EBITDA by FY31 on ~₹2.5 lakh Cr consolidated GOV.

**The live decision is what that spend is aimed at.**

> Swiggy is about to spend 0–100 bps of hard-won contribution margin to buy growth, on the thesis that its user base is now structurally healthier. **If the retention gain is a composition artifact rather than a behaviour change, that spending will re-import precisely the low-value users it spent four quarters expelling — and the margin will not hold.**

The asymmetry is what makes this urgent. Store expansion converts variable spend into **fixed cost**. Discount spend can be withdrawn in a quarter — Swiggy proved exactly that in January 2026. A dark store cannot. Committing fixed cost against an unvalidated demand thesis is the expensive version of being wrong. And Instamart needs roughly **2.5x scale** — a ₹60,000 Cr NOV run-rate — to reach EBITDA breakeven, so this growth phase has to compound, not churn.

### Recommendation

**Proceed with re-acceleration, but sequence it: instrument first, commit fixed cost second.** Specifically —

**1. Split the growth budget by hypothesis, not by channel.** Ring-fence the 0–100 bps into a *deepening* budget (frequency, assortment, retention among existing users) and an *acquisition* budget, and report them separately internally. The FY26 failure mode was that Maxxsaver, non-grocery and no-fee were all justified by the same blended AOV metric, which is why it took five quarters to discover one of them was a tactic.

**2. Hold store expansion to demonstrated capacity constraint, not forecast demand.** Management already has the right trigger and states it: some stores are hitting 2,500–3,000 orders/day against a network average of 1,093 and ~40% utilisation. Expansion justified by *observed* saturation in specific catchments is defensible. Expansion justified by expected demand from the differentiation bet is not — that bet is unproven, by the CEO's own "early days."

**3. Publish the metric that settles the argument.** Instamart should disclose cohort-held frequency: orders per user per month for a fixed cohort, tracked over time, excluding users acquired or culled during the window. It is the one number that separates selection from deepening, and Swiggy already computes everything needed for it.

### Experiment portfolio

Four experiments, all runnable inside two quarters, that would resolve the fork before the fixed cost lands:

| # | Experiment | Design | Reads out |
|---|---|---|---|
| **E1** | **Composition vs. behaviour** | Fix the cohort of users active pre-cull (pre-Q3 FY26). Track their retention and frequency through Q2 FY27, excluding all subsequent acquisitions and culls. | If held-cohort retention is flat while blended retention rose 55%→61%, the improvement is composition. **This is the decisive test.** |
| **E2** | **Exclusivity elasticity** | For "Switch to Better" SKUs, run a holdout: matched user groups with and without merchandising exposure. Measure incremental frequency, not incremental AOV. | Whether differentiated assortment drives *return visits* or only bigger single baskets. Maxxsaver moved AOV without moving frequency — that is the failure pattern to avoid repeating. |
| **E3** | **Fee-ceiling discovery** | Staged RPO increases by cohort decile (₹108 → ₹112 → ₹116) in matched geographies. Measure order-rate elasticity per decile. | How much of breakeven is durable monetisation vs. price increases the base will eventually reject. Directly tests the §4 caveat. |
| **E4** | **Re-import risk** | Before scaling acquisition spend, run it in two matched cities. Compare the incoming cohort's net AOV and 30-day frequency against the culled population's pre-cull profile. | Whether growth spend brings back the same users at the same economics. If the new cohort resembles the culled one, stop. |

**Sequencing:** E1 and E4 are gating — they should read out before the Q2 FY27 store commitment. E2 and E3 are optimisation and can run in parallel.

---

## 9. What would change my mind

Stating this in advance is the point; a thesis that cannot be falsified is not analysis. By Q2–Q3 FY27, I would consider this memo's central claim **wrong** if:

1. **Instamart frequency rises above 2.90** while MTU continues growing. That would be deepening and selection simultaneously, which is the bull case and is not what the current series shows.
2. **GOV/user resumes climbing** for two consecutive quarters *while* NOV/GOV holds at or above 74% — expansion not bought with discounts.
3. **Contribution margin holds inside the 0 to −100 bps band** through Q3 FY27 *while* day-adjusted order growth exceeds 5%. That combination would demonstrate growth and discipline are not trading off, refuting the re-import concern.
4. **Cohort-held retention** (E1) shows gains among users who predate the cull.

Conversely, the thesis is **confirmed** if contribution margin breaches −100 bps while frequency stays below 2.80 — the signature of buying volume again.

The nearest scheduled test is Q2 FY27 results. The CFO has already flagged that trailing four-week order growth reached 10% against 1% in the preceding four weeks; if that holds through the quarter *and* frequency rises with it, point 3 is met. If volume accelerates while frequency falls further, it is confirmation.

---

## 10. Limitations

Stated plainly, because the alternative is a false claim to precision.

- **Instamart frequency and GOV/user are our derivations, not disclosures.** Formula: `orders ÷ (MTU × 3)`. Swiggy publishes only blended platform frequency. The derivation is corroborated by management's own "frequencies remaining flat QoQ" but is not independently confirmed.
- **The cohort deflation (§6) is a sensitivity, not a measurement.** It applies a network-level NOV/GOV ratio as a proxy for cohort-level discount intensity, which is not disclosed. Two cells lack disclosed ratios and are left blank rather than estimated.
- **The cohort table has not been republished since Q2 FY26.** The two most recent cohorts are unobserved, and the deflated analysis cannot be extended forward without new disclosure.
- **Q1 FY27 figures are T1\*** — sourced from tier-1 press quoting the shareholder letter, as the letter PDF could not be directly retrieved. The Q1 FY27 NOV figure is derived from management's stated "+3% QoQ" applied to the disclosed Q4 FY26 NOV, and is approximate.
- **No competitor comparison is included.** Blinkit's 1P shift makes FY26-vintage comparisons invalid (Trap 2), and no NOV-to-NOV figures from Eternal's own filings have been verified for this memo. One directional press observation — that Instamart has drawn roughly level with Blinkit on net AOV — is noted but not relied upon.
- **A structural change is pending.** Swiggy has proposed converting Instamart to an Indian-Owned and Controlled Company, enabling direct inventory ownership and an estimated ~+80 bps of contribution margin, subject to shareholder approval on 18 August 2026 — after this memo's evidence date. If approved, a meaningful share of the remaining path to profitability comes from legal restructuring rather than the differentiation bet, which would further reduce the load that bet is carrying. It also means Instamart and Blinkit are converging on business model, making future comparisons more valid and past ones less so.

---

## Appendix A — Master series

Quick Commerce (Instamart), all T1 from shareholder letters except Q1 FY27 (T1\*) and derived rows (T2).

| Metric | Q4FY25 | Q1FY26 | Q2FY26 | Q3FY26 | Q4FY26 | Q1FY27 |
|---|---|---|---|---|---|---|
| GOV (₹ Cr) | 4,669 | 5,655 | 7,026 | 7,937 | 7,882 | 7,907 |
| GOV QoQ | — | +21.1% | +24.2% | +13.0% | −0.7% | +0.3% |
| NOV (₹ Cr) *(T2)* | 3,549 | 4,185 | 4,918 | 5,477 | 5,675 | ~5,845 |
| NOV QoQ *(T2)* | — | +17.9% | +17.5% | +11.4% | +3.6% | +3.0% |
| NOV/GOV | 76% | 74% | 70% | 69% | 72% | ~74% |
| Orders (mn) | 88.6 | 92.4 | 100.8 | 106.4 | 112.6 | 115.0 |
| Orders/day (mn) *(T2)* | 0.984 | 1.015 | 1.096 | 1.157 | 1.251 | 1.264 |
| Day-adj. QoQ *(T2)* | — | +3.1% | +7.9% | +5.6% | +8.2% | **+1.0%** |
| Gross AOV (₹) | 527 | 612 | 697 | 746 | 700 | 688 |
| Net AOV (₹) *(T2)* | 401 | 453 | 488 | 515 | 504 | 508 |
| Discount/order (₹) *(T2)* | 126 | 159 | 209 | 231 | 196 | **179** |
| MTU (mn) | 9.8 | 11.1 | 12.0 | 12.8 | 13.3 | 14.0 |
| **Frequency** *(T2)* | 3.01 | 2.77 | 2.80 | 2.77 | 2.82 | **2.74** |
| GOV/MTU (₹/qtr) *(T2)* | 4,765 | 5,094 | 5,855 | 6,201 | 5,926 | **5,648** |
| Dark stores | 1,021 | 1,062 | 1,102 | 1,136 | 1,143 | 1,171 |
| Orders/store/day | 1,190 | 985 | 1,025 | 1,034 | 1,093 | — |
| GOV/sq ft (₹) | 11,762 | 13,163 | 15,287 | 16,571 | 16,391 | — |
| Contribution margin | −5.6% | −4.6% | −2.6% | −2.5% | −1.8% | **−0.2%** |
| Adj. EBITDA (₹ Cr) | −840 | −896 | −849 | −908 | −858 | −778 |

## Appendix B — Reproducibility

All T2 derivations follow from Appendix A by these formulas:

```
NOV              = GOV × (NOV/GOV)
Net AOV          = Gross AOV × (NOV/GOV)
Discount/order   = Gross AOV − Net AOV
Orders/day       = Orders ÷ days in quarter
                   (Q4FY25 90, Q1FY26 91, Q2FY26 92, Q3FY26 92, Q4FY26 90, Q1FY27 91)
Frequency        = Orders ÷ (MTU × 3)
GOV/MTU          = GOV ÷ MTU
GOV bridge:  ΔGOV = (ΔOrders × AOV₀) + (Orders₁ × ΔAOV)
Cohort deflation = raw index × (NOV/GOV of the quarter the cell falls in) ÷ 0.85
```

Validation check: the derived day-adjusted growth for Q3→Q4 FY26 (+8.2%) and Q2→Q3 FY26 (+5.6%) reproduce management's stated "8.2% vs 5.5%" to within rounding, confirming the day-count model.
