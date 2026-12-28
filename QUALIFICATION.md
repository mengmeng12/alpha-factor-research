# What qualifies a factor?

[Study results](VALIDATION.md) · [45 specifications and sources](SPECIFICATIONS.md) · [Research plan](PLAN.md)

**A research lead must survive four checks in both periods.** A place in the 100-candidate register records a hypothesis. Investment approval requires separate evidence. The thresholds below are project choices for version 2, set before running this batch. Earlier results influenced the redesign.

## Why there is no fixed IC cutoff

Rank IC measures how well a signal orders future returns across stocks. Its precision depends on the horizon, sample length and variation over time. For example, a mean monthly Rank IC of 0.02 over 96 independent months gives a t statistic of 3.92 with a standard deviation of 0.05, but only 1.31 with a standard deviation of 0.15. We estimate uncertainty with serial dependence and test multiple signals together.

| Public research | What we take from it |
| --- | --- |
| [Dimensional on investment criteria](https://www.dimensional.com/us-en/newsroom/gerard-oreilly-dives-deep-into-investment-philosophy-on-rational-reminder-podcast) | State the economic mechanism, test robustness and ask whether the effect is large enough to implement. |
| [Alphalens performance measures](https://quantopian.github.io/alphalens/alphalens.html) | Examine rank IC, quantile returns and turnover together. |
| [MSCI on signal decay](https://www.msci.com/research-and-insights/blog-post/which-factors-are-more-time-sensitive) | Separate lookback, execution lag and holding period. |
| [Harvey, Liu and Zhu on multiple testing](https://www.nber.org/papers/w20592) · [Holm adjustment](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html) | Control false discoveries across a family of attempted signals. |
| [Novy-Marx and Velikov on trading costs](https://academic.oup.com/rfs/article-abstract/29/1/104/1844518) | Compare returns after trading costs and account for turnover. |

## Study design

- **Universe.** A selected US equity sample from FRE 7241. Prices and trading volumes use course units. Point-in-time membership, corporate actions and delistings remain unverified. Raw observations and security-level outputs stay local.
- **Clock.** Use 1989 to initialize histories. Develop on 1990–2009. Review on 2010–2017, a period already seen in earlier experiments. Keep 2018–2025 sealed and exclude 2026 from tuning. Skip any signal whose exit crosses the split or lacks a complete calendar horizon.
- **Formation.** Compute at the last trading close of each month. Enter at the next session's close and exit at the first close following the next month-end. Score the simple return from entry to exit. Five-session IC is secondary and cannot rescue a failed monthly specification.
- **Eligibility.** Require 14 consecutive sessions through formation with an observed close, positive volume, no absolute daily move above 50% where measurable and no fifth or later consecutive identical close. Use additional history requirements in the [specifications](SPECIFICATIONS.md). Do not fill prices or discard extreme future labels.
- **Comparison.** Evaluate each signal on its available pairs. Match the signal, control and label on the same stocks for the incremental test. Raw means across signals can therefore reflect different coverage.

## Four required checks

Every row must pass separately in development and review. A failed or unavailable condition blocks promotion.

| Check | Rules within each period |
| --- | --- |
| Data coverage | At least 100 signal–return pairs for an IC observation. Valid IC in at least 80% of scheduled months. Median ratio of paired stocks to eligible stocks at least 50%. |
| Forecast | Positive mean monthly Rank IC. Positive annual mean Rank IC in at least 60% of observed years. Two-sided Holm-adjusted p below 0.05 for mean Rank IC. |
| Economics | Mean high-minus-low spread positive after 10 bp per dollar traded. At least 90% of scheduled months have a computable cost-adjusted spread. Also test 0, 5 and 20 bp. |
| Incremental information | Absolute mean rank correlation with the named control at most 0.80. Positive mean partial rank IC after conditioning on the control. Valid partial rank IC in at least 80% of scheduled months. |

### Calculations

1. Within each month, rank paired scores and future returns with average ranks for ties. Compute Pearson correlation of the two rank vectors. Weight valid months equally. Report raw Pearson IC and monthly ICIR (mean Rank IC divided by its sample standard deviation, without annualization).
2. Use a three-lag Bartlett HAC standard error for mean Rank IC. Missing months contribute zero centered influence at their scheduled positions. Use a two-sided normal approximation. Apply Holm separately to all 45 p-values in each period, counting unavailable tests as p = 1. The smallest raw p must be below 0.05 / 45, about 0.00111, to pass the first step.
3. Form equal-weight quintiles before observing returns. With N scores and k = floor(N/5), short ranks at or below k and buy ranks above N − k. Do not break cutoff ties arbitrarily. An empty leg makes the spread unavailable. Report monotonicity as a diagnostic.
4. Target one dollar long and one dollar short. Trading cost equals the one-way rate times the sum of absolute changes from drifted signed weights. Charge initial entry and final liquidation. A missing return on a held stock invalidates that month's spread. Missing prior drift also invalidates the next turnover estimate. Compare cost scenarios on the same priced months. Report spread per dollar of long notional, before borrow, financing, capacity and nonlinear impact.
5. Compute partial rank IC using the three pairwise rank correlations on the matched universe. For signal X, target Y and control Z, use (ρXY − ρXZ × ρYZ) / √[(1 − ρXZ²)(1 − ρYZ²)]. Leave unidentified estimates missing.

## From research to approval

Keep failed hypotheses and log parameter changes. Do not turn a negative result into a discovery by flipping its sign after testing. A useful execution or risk input can fail the standalone return forecast test.

Before approval, require verified historical data, independent replication, incremental portfolio tests against the full accepted set, realistic costs and capacity, and a frozen specification for the once-only holdout. This batch's Holm adjustment covers the 45 monthly hypotheses only. Earlier prototypes, adaptive revisions and secondary horizons require a broader trial log before any confirmatory claim.
