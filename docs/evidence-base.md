# Instamart Teardown — Verified Evidence Base

**Case:** Growth / Metrics Teardown (Portfolio Case 3)
**Compiled:** 7 August 2026 | **Author:** Manoj Kumar P M
**Status:** Evidence sweep complete. Pre-draft. No memo prose written yet.

---

## 0. Source register and evidence tiers

| Tier | Definition | Use in memo |
|---|---|---|
| **T1** | Stated verbatim in a Swiggy shareholder letter, press release, or audited financial statement | Load-bearing; cite directly |
| **T2** | Arithmetically derived by us from T1 figures, fully reproducible | Load-bearing **if** the derivation is shown |
| **T3** | Derived using an assumption or a proxy that Swiggy has not disclosed | Sensitivity/illustration only; must be labelled |
| **T4** | Third-party press, estimates, SEO-grade | Excluded, or used only to characterise the public narrative |

**Primary sources retrieved in full:**

- `S1` Q4 FY26 Shareholders' Letter (swiggy.com, 8 May 2026) — incl. audited FY26 consolidated results, Walker Chandiok unmodified opinion
- `S2` Q3 FY26 Shareholders' Letter (29 Jan 2026)
- `S3` Q2 FY26 Shareholders' Letter (30 Oct 2025) — **contains the cohort table**
- `S4` Q1 FY26 Shareholders' Letter (Jul 2025) — partial
- `S5` Q4 FY26 Press Release (8 May 2026)
- `S6` Q4 FY26 Earnings Call Transcript (8 May 2026) — partial; **full read still outstanding**

---

## 1. Quick Commerce (Instamart) master series — all T1

Every figure below is printed in the quarterly metric tables of S1/S2/S3.

| Metric | Q2FY25 | Q3FY25 | Q4FY25 | Q1FY26 | Q2FY26 | Q3FY26 | Q4FY26 |
|---|---|---|---|---|---|---|---|
| Total orders (mn) | 67.8 | 73.2 | 88.6 | 92.4 | 100.8 | 106.4 | 112.6 |
| AOV (₹) | 499 | 534 | 527 | 612 | 697 | 746 | **700** |
| NOV as % of GOV | 85% | 79% | 76% | 74% | 70% | 69% | **72%** |
| MTU (mn) | 6.2 | 7.0 | 9.8 | 11.1 | 12.0 | 12.8 | 13.3 |
| Active dark stores (exit) | 609 | 705 | 1,021 | 1,062 | 1,102 | 1,136 | 1,143 |
| Orders/store/day | 1,260 | 1,236 | 1,190 | 985 | 1,025 | 1,034 | 1,093 |
| Dark store area (mn sq ft) | 1.95 | 2.45 | 3.97 | 4.30 | 4.59 | 4.79 | 4.81 |
| GOV per sq ft (₹) | 17,359 | 15,946 | 11,762 | 13,163 | 15,287 | 16,571 | **16,391** |
| Adj. EBITDA (₹ Cr) | −359 | −578 | −840 | −896 | −849 | −908 | −858 |
| Contribution margin (% GOV) | — | — | −5.6% | −4.6% | −2.6% | −2.5% | **−1.8%** |

Other T1 anchors: Q4FY26 GOV ₹7,881 Cr (+68.8% YoY); NOV ₹5,675 Cr (+60.3% YoY, **+4% QoQ**); 129 cities; March-2026 monthly CM −1.1%; non-grocery mix 8.7% (Q2FY25) → 26.2% (Q2FY26) → >32% (Q3FY26); net AOV ₹485 (Q2FY26), ₹513 (Q3FY26); CM breakeven guidance Q1FY27 reiterated; medium-term target ">₹1 lakh crore NOV at 4–5% EBITDA"; consolidated cash ₹15,053 Cr.

---

## 2. THE HEADLINE CORRECTION — the "stall" is a GOV artifact (T2)

The public narrative is that Instamart's growth stalled in Q4FY26. **The disclosed data does not support that as stated.** Three measures of the same quarter move in three different directions:

| Measure | Q3FY26 → Q4FY26 | Direction |
|---|---|---|
| **GOV** | ₹7,937 Cr → ₹7,882 Cr | **−0.7%** |
| **NOV** (GOV less discounts) | ₹5,477 Cr → ₹5,675 Cr | **+3.6%** |
| **Orders, day-adjusted** | 1.157 → 1.251 mn/day | **+8.2%** |

The day-adjusted figure reproduces Swiggy's own claim of "8.2% vs 5.5%" **exactly** (Q3 = 92 days, Q4 = 90 days), which validates the model.

**GOV bridge, Q3 → Q4 (T2):**

```
Q3FY26 GOV                        ₹7,937 Cr
  volume effect  (+6.2mn orders)    +₹463 Cr
  price/mix effect (AOV −₹46)       −₹518 Cr
Q4FY26 GOV                        ₹7,882 Cr
```

Volume was *positive and accelerating*. The entire decline is the AOV term.

**And the AOV term is mostly discount withdrawal, not basket shrinkage (T2):**

| | Q3FY26 | Q4FY26 | Δ |
|---|---|---|---|
| Gross AOV | ₹746 | ₹700 | **−₹46** |
| Discount per order | ₹231 | ₹196 | −₹35 |
| **Net AOV** | ₹515 | ₹504 | **−₹11** |

**77% of the gross-AOV fall is Swiggy spending less per order. Only 23% is the customer buying less.**

> **Memo implication.** The strongest opening move available: the number everyone is reacting to (GOV) is the one Swiggy's own strategy was designed to reduce. A teardown that leads with "GOV fell" fails; a teardown that leads with "GOV fell *because* NOV rose" passes. This is the paper's entry ticket.

---

## 3. THE TRAPS — errors a standard teardown would make

| # | Trap | Why it's wrong | Correct handling |
|---|---|---|---|
| **T-1** | Citing platform frequency **4.01** (down 4 straight quarters) as Instamart's | 4.01 is the **Swiggy platform** figure (S1 platform table). Instamart-specific frequency is not disclosed. | Derive it (§4). Never use 4.01 for Instamart. |
| **T-2** | "Instamart 68.8% vs Blinkit 95.4%" | Compares Instamart **GOV** to Blinkit **NOV**; Blinkit also shifted ~90% of NOV to 1P inventory-led. Doubly non-comparable. | Compare NOV to NOV (Instamart NOV +60.3%), and state the 1P caveat. |
| **T-3** | Treating the AOV fall as demand weakness | 77% is discount withdrawal (§2). | Always decompose gross AOV into net AOV + discount/order. |
| **T-4** | Using the cohort table at face value | It is indexed on **GOV**, gross of discounts, at MRP — while NOV/GOV moved 85%→69%→72% across the same window. Raw index overstates real spend. | Deflate (§5). Flag as T3. |
| **T-5** | Quoting market shares (46% / 25–27%) | Traceable to Q1FY25-vintage third-party estimates. T4. | Omit, or use directional language only. |
| **T-6** | Reading "~40% utilisation" as reconciling to orders/store/day | 1,093 ÷ 2,000 stated capacity = 54.7%, not 40%. Megapods carry "much higher" capacity, so blended denominator is larger. | Present both; label the gap as a disclosure ambiguity, don't paper over it. |
| **T-7** | Assuming FY27 data will be comparable | Instamart transferred to Swiggy Instamart Pvt Ltd by slump sale, **effective 1 April 2026**; already shown as "discontinued operations" / "held for sale" in FY26 standalone accounts. | Note that the disclosure basis changes from Q1FY27. |

---

## 4. Derived Instamart-specific frequency (T2)

`frequency = Total Orders ÷ (MTU × 3 months)` — orders per Instamart user per month:

| Q2FY25 | Q3FY25 | Q4FY25 | Q1FY26 | Q2FY26 | Q3FY26 | Q4FY26 |
|---|---|---|---|---|---|---|
| 3.65 | 3.49 | **3.01** | 2.77 | 2.80 | 2.77 | **2.82** |

Frequency fell ~23% from Q2FY25 to Q1FY26, then went **flat for four quarters**. Swiggy corroborates the flatness in S2 ("frequencies remaining flat QoQ"), which is a useful T1 cross-check on a T2 derivation.

**GOV per MTU per quarter (T2):** ₹5,094 (Q1FY26) → ₹5,855 → ₹6,201 → **₹5,926** (Q4FY26, −4.4% QoQ).

> **This is the counter-evidence.** In S3, Swiggy names GOV/user and GOV/sq ft as *"the real determinants of progress in platform economics."* **Both turned down in Q4FY26** (GOV/MTU −4.4%; GOV/sq ft ₹16,571 → ₹16,391). By management's own chosen yardstick, Q4 was a step backwards — even as NOV and CM improved. The memo should hold Swiggy to its own metric selection.

---

## 5. FORK C ADJUDICATION — the cohort table

Source: S3, Q2FY26 letter. Retained-cohort GOV indexed to Q4FY24 cohort's acquisition quarter = 100%.

| Cohort | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|
| Q4'FY24 | 100% | 240% | 303% | 322% | 304% | 346% | 414% |
| Q1'FY25 | 105% | 287% | 308% | 292% | 333% | 401% | |
| Q2'FY25 | 121% | 289% | 280% | 320% | 387% | | |
| Q3'FY25 | 124% | 261% | 297% | 361% | | | |
| Q4'FY25 | 126% | 261% | 316% | | | | |
| Q1'FY26 | 140% | 311% | | | | | |
| Q2'FY26 | 161% | | | | | | |

### 5a. Raw reading (what Swiggy wants you to see)
Entry spend rises monotonically: **100 → 161** over seven cohorts. Newer users arrive spending 61% more than the Q4FY24 cohort did. Same-age comparisons are positive: at age Q1, 240% → 311% (+30%).

### 5b. Deflated reading (T3 — the correction)
The index is GOV, gross of discounts. Deflating each cell by the disclosed NOV/GOV ratio of the quarter it falls in (rebased to Q2FY25 = 0.85; Q4FY24 and Q1FY25 ratios are **not disclosed** and are left blank rather than estimated):

| Cohort | Q0 | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
|---|---|---|---|---|---|---|---|
| Q4'FY24 | n/d | n/d | 303 | 299 | 272 | 301 | 341 |
| Q1'FY25 | n/d | 287 | 286 | 261 | 290 | 330 | |
| Q2'FY25 | 121 | 269 | 250 | 279 | 319 | | |
| Q3'FY25 | 115 | 233 | 259 | 297 | | | |
| Q4'FY25 | 113 | 227 | 260 | | | | |
| Q1'FY26 | 122 | 256 | | | | | |
| Q2'FY26 | 133 | | | | | | |

Same-age, oldest → newest, on deflated values: **age Q1 −11%, age Q2 −14%, age Q3 −1%, age Q4 +17%.**

### 5c. The verdict

**Split, and the split is the finding.**

- **Selection is working.** Deflated entry spend still rises (121 → 133, +10% from Q2FY25 to Q2FY26 cohorts). Users genuinely arrive richer even after stripping discount inflation. Swiggy's deliberate curation away from low-AOV users is real and measurable.
- **Deepening is not improving.** Once discount inflation is removed, newer cohorts do **not** expand faster than older ones at comparable ages — Q1/Q2 ages are *worse*. The apparent expansion in the raw table is substantially a discount-and-mix artifact.

So the honest Fork C answer is: **Instamart has proven it can *select* a better customer; it has not yet proven it can *deepen* one.** Differentiation is currently operating as an acquisition filter, not as a retention engine — and it is retention, not selection, that produces a durable moat, because a filter is replicable by any competitor willing to set a minimum order value.

### 5d. Management's own admission — decisive T1 corroboration

The Q4 letter (S1) is unusually candid, and it lands on the same side:

- The CEO frames it as a binary: *"every participant in the category has to choose between being a differentiated platform or a value-led/price-led one"* and commits to differentiation-led.
- But: *"early green shoots"*, *"our job is very clearly cut out"*, and *"it's not a flip of a switch and we are fully committed to making this more and more visible over the next 1-2 quarters."*
- The only named differentiation asset with proven stickiness is **Noice**, one clean-label private brand.

**Management is describing differentiation as an intention with early evidence, not an achieved position.** The memo can therefore adjudicate Fork C without contradicting the company — a much stronger rhetorical position than picking a fight with disclosure.

---

## 6. Fork B evidence — the natural experiment

The no-fee campaign is a clean, company-documented quasi-experiment:

- **Introduced Q3FY26:** "no-fee above INR 299" (S2), explicitly the third in a sequence of consumer-facing investments (Maxxsaver Q1 → non-grocery/QIM Q2 → no-fee Q3).
- **Cost, quantified (T1):** S2 states Q3 delivered "over 100 bps planned improvement in Contribution margin QoQ" but that Swiggy "reinvested most of these gains into lower consumer-side monetization," limiting realised CM improvement to **9 bps**. → **the campaign cost ~90–100 bps of contribution margin in one quarter.**
- **Return, quantified (T1):** "have had limited success"; "lesser incrementality of orders than we had hoped for"; day-adjusted order growth in Q3 was **+5.6%**.
- **Withdrawal:** rolled back January 2026. Day-adjusted order growth in Q4 rose to **+8.2%**, and CM improved 65 bps.

**Volume growth accelerated *after* the incentive was withdrawn.** That is a strong, disclosed, adverse-to-management-interest data point: this particular inducement had negative measured ROI. It is the single best-evidenced item in the whole dataset.

**Store-economics thread (T1, with a disclosure flag):**
- Q2FY26: "~25% of our stores are now profitable vs sub-10% just two quarters ago"
- Q3FY26: "25% of our stores **still remain** Contribution positive" — *stalled*
- Q4FY26: metric **dropped**; replaced with "top decile of stores… 3-5% CM" and "most mature city ~3% CM"

The disappearance of the %-of-stores-profitable series exactly when it stopped improving is worth one dry sentence in the memo. Flag it; don't editorialise.

---

## 7. Fork A — what the decision actually is

Reframed by the evidence: this is **not** "hold vs. re-accelerate." Swiggy has already re-accelerated volume (+8.2% day-adjusted) *while* improving CM 65 bps. Both moved the right way at once. The real decision is:

> **Instamart will hit contribution breakeven around Q1FY27 with a customer base it has successfully *filtered* but has not yet learned to *deepen*. Does it spend the post-breakeven margin on differentiated assortment (the stated Noice-style path, unproven at scale), or on frequency (proven demand, but the commoditised battleground where Blinkit and Zepto have scale advantages)?**

That is genuinely open, is not answered by any disclosure, has a real cost on both sides, and is answered by the §4 and §5 findings. Fork A survives as the decision output.

---

## 8. Outstanding before drafting

1. **Full read of S6** (Q4 earnings call transcript) — CFO Rahul Bothra's cohort-curation commentary; MTU-per-store framing; the "repurposed customer incentives" exchange. Partial only so far.
2. **Eternal/Blinkit Q4FY26 disclosures** — for a NOV-to-NOV comparison built on primary sources, not press.
3. **Primary research exhibit** — Bengaluru fee-and-pricing audit: identical basket priced on Instamart / Blinkit / Zepto, with all fees, thresholds, and surge documented; screenshots timestamped. This is the load-bearing firsthand differentiator, and it maps directly onto §5c: *if the assortment is genuinely differentiated, the same basket should not be reproducible across all three platforms.* That is a falsifiable field test of Fork C.
4. Confirm whether Q1FY27 results are published; if so, whether CM breakeven landed as guided.

## 9. Reusable figure candidates

- **Fig 1** — Three-line chart: GOV / NOV / day-adjusted orders, indexed, Q1FY26–Q4FY26. The whole thesis in one image.
- **Fig 2** — Waterfall: Q3→Q4 GOV bridge (volume +463, price/mix −518).
- **Fig 3** — Stacked bar: gross AOV = net AOV + discount/order, showing the 77/23 split.
- **Fig 4** — Cohort heatmap, raw vs. deflated, side by side.
- **Fig 5** — Instamart derived frequency vs. platform frequency (makes trap T-1 visible).

## 10. Honest limitations to state in the memo

- Instamart frequency and GOV/MTU are **our derivations**, not disclosures (§4). Show the formula.
- The cohort deflation (§5b) uses a **network-level** NOV/GOV ratio as a proxy for cohort-level discount intensity; actual cohort discount rates are not disclosed. It is a sensitivity, not a measurement. Two cells are unavailable and are left blank rather than estimated.
- The cohort table has not been republished since Q2FY26 — the two most recent cohorts are unobserved.
- No competitor NOV-to-NOV comparison is included unless retrieved from Eternal's own filings.

---
---

# ADDENDUM — Q1 FY27 and Capital Markets Day
**Added 7 August 2026 after a post-cutoff sweep. This materially changes the memo. Read with §5 and §7.**

Two events landed after the evidence base above was compiled:
- **Q1 FY27 results**, 30 July 2026 (quarter ended 30 June 2026)
- **Capital Markets Day**, 6 August 2026 — *yesterday*

Sources added: `S7` Q1FY27 earnings call transcript (full, via Investing.com); `S8` Q1FY27 press coverage quoting the shareholder letter; `S9` Capital Markets Day coverage. **The Q1FY27 shareholder letter PDF itself has not yet been retrieved** — all Q1FY27 figures below are therefore **T1-reported-secondhand** until that PDF is obtained. Flagged individually.

## A1. Q1FY27 headline figures

| Metric | Q4FY26 | Q1FY27 | Note |
|---|---|---|---|
| QC GOV | ₹7,881 Cr | **₹7,907 Cr** | +0.3% QoQ; +39.8% YoY |
| QC NOV | ₹5,675 Cr | ~₹5,845 Cr (T2) | **+3% QoQ** (mgmt-stated) |
| QC revenue | ₹1,057 Cr | ₹1,232 Cr | **+13% QoQ**, +53% YoY |
| Adj. revenue per order (RPO) | ₹97 | **₹108** | monetisation-led |
| Contribution margin | −1.8% | **−0.2%** | breakeven hit in **May 2026** (monthly) |
| QC adj. EBITDA | −₹858 Cr | **−₹778 Cr** | |
| Dark stores | 1,143 | **1,171** (+28) | 131 cities |
| Stores CM-positive | "top decile" | **>45%** | plus 5 of 7 largest cities |
| Consolidated net loss | ₹800 Cr | **₹791 Cr** | vs ₹1,197 Cr Q1FY26 |

**Correction to a widely-repeated error:** several outlets (incl. Inc42) reported contribution margin as **+0.2% positive**. It is **−0.2%**. The CEO states it on the call: *"we closed the last quarter at -0.2."* Monthly breakeven was reached in May 2026; the **quarter** was still marginally negative. **Add as trap T-8.** This is a good live example for the memo of why primary sourcing matters — the sign error inverts the story.

## A2. THE THIRD FLAT QUARTER — and the pattern holds

GOV: ₹7,938 (Q3FY26) → ₹7,881 (Q4FY26) → ₹7,907 (Q1FY27). **Three consecutive quarters of flat GOV.** But across the same three quarters NOV went ₹5,477 → ₹5,675 → ~₹5,845, i.e. **+6.7% cumulative**, and NOV/GOV climbed 69% → 72% → ~74%.

**The §2 finding is not a one-quarter artifact. It is the defining pattern of the whole period.** Instamart has spent three quarters converting discount into margin at roughly constant gross volume. That strengthens the memo's spine considerably — one quarter could be noise; three is a strategy with a visible signature.

**But note where the Q1FY27 improvement came from.** Revenue +13% QoQ against NOV +3% QoQ ⇒ take-rate expansion, not volume. The CFO attributes it to three levers: brand take-rate renegotiation, advertising, and **user fees**. On the last: *"we did experiment with a few levers around no fee… In the previous quarter, we have been able to now monetize better on the user side."* Plainly: they withdrew the no-fee campaign and are now charging users more. **A legitimate teardown question is how much of the march to contribution breakeven is efficiency versus simply raising consumer prices** — and RPO ₹97→₹108 in one quarter is the number to interrogate.

## A3. FORK C — new evidence on BOTH sides

### Evidence FOR differentiation (new)
- **M1 retention 61%, up from ~55% a year earlier — highest ever recorded.** This is the retention disclosure that was missing from the FY26 letters.
- "Switch to Better" campaign live: exclusive SKUs with a mix of incumbents (Aashirvaad/ITC), D2C challengers, and own-brand Noice. CEO says *some SKUs are genuinely exclusive*, others exclusive-priced.
- **Nandita Sinha appointed CEO of Instamart**, explicitly mandated on differentiated assortment — a retail merchandising leader. Organisational commitment, not just narrative.
- Contribution per order up ~₹30 over five quarters.

### Evidence AGAINST (new, and it is stronger)
- **The CEO retrospectively demoted Maxxsaver from strategy to tactic:** *"when we did Max Saver last year, I think that should have been seen more as a tactic than a strategy… Looking back, I think we could have done even more to cement more distinctive positioning for Instamart."*

  This is the single most valuable quote in the entire dataset. In Q2FY26 (S3), Maxxsaver-driven AOV expansion was presented as proof that *"our efforts to win wallet-share are bearing fruit."* Nine months later the CEO calls that same lever a tactic. **Management has independently arrived at the memo's §5c conclusion.** The AOV story that anchored the differentiation narrative through FY26 has been disowned by its author.
- CEO on the current differentiation push: *"Still early days."* Same language as Q4FY26's "early green shoots." **Two consecutive quarters of "early."**
- CFO explicitly says AOV is no longer the growth engine: *"on AOV… that is something that we are not banking on going forward."* Growth is to come from MTU and frequency instead — i.e. the volume game, not the premium game.

### Revised Fork C verdict — **and a correction to §5c**

§5c said "selection works, deepening doesn't." **The 61% M1 retention figure appears to refute the second half. It does not — and the reason is the memo's sharpest analytical move.**

Swiggy shed **4mn+ low-value users** over this period. If you remove the users least likely to return, **average retention rises mechanically with zero change in anyone's behaviour.** The 61% figure is exactly what a pure composition effect predicts. It is therefore *consistent with both hypotheses and discriminates between neither.*

To distinguish them you would need same-cohort retention tracked over time, or retention measured only among users who were already retained pre-cull. Swiggy discloses neither.

> **Revised verdict:** Instamart has demonstrably improved the *composition* of its user base. It has not yet produced evidence that it has changed the *behaviour* of any given user. Every headline improvement — retention up, AOV up, CM up — is consistent with a portfolio-pruning story. Differentiation remains an unproven bet with real organisational commitment behind it.

This is a stronger, more defensible Fork C answer than the original, and it survives management's best counter-evidence.

## A4. FORK A IS CLOSED — retire it

Per the project's fork-adjudicability rule, **"hold vs. re-accelerate" is now answered by disclosure and must be retired.** Management has committed to re-acceleration:

- CM guidance next quarter: **0 to −100 bps** — deliberately spending margin on growth. CEO: *"we have earned the right and the flexibility to operate in 100 basis points contribution margin level."*
- **More stores in Q2FY27 than in the previous four quarters combined**, concentrated in the top 8 cities. A hard reversal of the "store additions are a derivative of growth" stance held all through FY26.
- *"Over the last four weeks, we've added more orders than in the previous six months."*
- Trailing four-week AOV growth 10% vs 1% in the preceding four weeks (cumulative, per CFO clarification).
- Consolidated cash breakeven guided within two quarters.
- **Capital Markets Day (6 Aug 2026):** ~₹10,000 Cr adjusted EBITDA by FY31; consolidated GOV to ~₹2.5 lakh Cr from ₹67,734 Cr in FY26; >30% GOV CAGR through FY31.
- QC EBITDA breakeven requires **₹60,000 Cr NOV run-rate — roughly 2.5x current scale.**

### The replacement fork (live, open, decision-relevant)

> **Swiggy is about to spend 0–100 bps of hard-won contribution margin to buy growth, on the thesis that its user base is now structurally healthier. If the retention gain is a composition artifact rather than a behaviour change, that spending will re-import precisely the low-value users it spent four quarters expelling — and the margin will not hold.**
>
> **Is the reset durable, or is Swiggy about to run the FY26 experiment in reverse?**

This is genuinely open, has an asymmetric cost, is answerable with the §5/§A3 analysis, and — importantly — is *falsifiable within two quarters*, which makes the memo's recommendation checkable by a panel. It is a better fork than the original.

## A5. New structural item — the IOCC conversion

Swiggy has proposed converting Instamart into an **Indian-Owned and Controlled Company (IOCC)**, letting it **directly own and sell inventory (1P)** alongside the marketplace. Management estimates **~+80 bps of contribution margin**. Subject to AGM approval **18 August 2026**; transition over 2–4 quarters.

Two consequences for the memo:

1. **It partially closes trap T-2 by convergence.** The Instamart-vs-Blinkit comparability problem existed largely because Blinkit had moved ~90% of NOV to 1P. Instamart is now following. Worth stating explicitly: *the two businesses are converging on model, which makes the FY26-vintage comparisons even less usable and future ones more usable.*
2. **It is a margin lever independent of differentiation.** If ~80 bps of the path to EBITDA comes from a legal restructuring, then the differentiated-assortment bet is carrying less of the profitability load than the narrative implies. Worth one paragraph.

## A6. Competitive datapoint (T4, use directionally)

Business Standard (4 Aug 2026) reports that **Instamart has caught up with Blinkit on net AOV — the two are now at nearly the same level**, while noting Eternal has pulled ahead over the past nine quarters. Useful as a single directional line; do not build on it. Replace with Eternal's own filings before publication.

## A7. Revised outstanding list

1. ~~Q4FY26 transcript~~ — **done**, plus the more valuable Q1FY27 transcript.
2. **Retrieve the Q1FY27 shareholder letter PDF.** Needed for: Instamart MTU (to recompute derived frequency), orders, AOV, NOV/GOV, and the day-adjusted growth figure. **Several A1 rows stay second-hand until this is done.**
3. **Capital Markets Day deck (6 Aug 2026)** — published one day ago; likely contains the FY31 bridge and possibly a refreshed cohort table.
4. **Eternal Q1FY27 shareholder letter** — for NOV-to-NOV comparison from primary sources.
5. **AGM outcome, 18 August 2026** — IOCC approval. Falls *after* likely drafting; state the memo's as-of date explicitly and note the pending vote.
6. **Primary research** — Bengaluru basket audit. Now sharper still: the audit should target **"Switch to Better" SKUs specifically** and test whether they are genuinely unavailable on Blinkit and Zepto. That converts the exhibit into a direct test of the exclusivity claim underpinning the entire differentiation thesis.

## A8. What this does to the memo's shape

The teardown is now **stronger and better-timed** than when the fork was locked:

- **The spine holds and got a longer runway.** Three flat GOV quarters with rising NOV — a pattern, not a blip.
- **Fork C's verdict survives its own stress test** and is now corroborated by the CEO's own reversal on Maxxsaver.
- **Fork A is replaced by a forward-looking, falsifiable question** — an upgrade on a retrospective one.
- **The memo lands at an unusually good moment:** written days after a Capital Markets Day, two quarters into a strategy reset, with a testable prediction the reader can check next quarter. That is exactly the posture a senior PM panel rewards.

**Recommended structural change:** the memo should carry an explicit **"as of 7 August 2026"** dateline and a short *What would change my mind* section keyed to Q2FY27 (does CM hold within the 0 to −100 bps band while order growth accelerates?). That converts an unavoidable timing risk into a demonstration of forecasting discipline.
