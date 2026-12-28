# Monthly factor validation · v2

[Qualification rules](QUALIFICATION.md) · [Formulas, controls and literature](SPECIFICATIONS.md) · [Roadmap](PLAN.md)

**One of 45 signals cleared all four checks in development. None cleared them in review.** F02, five-day reversal, was the development survivor. Its review Rank IC was positive, but its evidence weakened and its mean spread turned slightly negative after 10 bp one-way costs. These results apply to this sample and protocol.

The sample is a selected course equity panel. Historical membership and adjustments remain uncertain. Development covers 238 formations from January 1990 through October 2009. Review covers 94 from January 2010 through October 2017. The November and December formations at each endpoint lack an exit inside the period. The review years were previously examined. The 2018–2025 holdout remains sealed.

## How many passed each check?

Counts are independent, so a signal can pass the cost test and fail the forecast test.

| Check | Development | Review |
| --- | ---: | ---: |
| Coverage | 45 | 45 |
| Forecast | 2 | 0 |
| After costs | 14 | 7 |
| Incremental information | 22 | 12 |
| **All four** | 1 | 0 |

## Why a high IC can still fail

F91, the Amihud proxy, had the highest mean review Rank IC (+0.03388). Its raw two-sided p was 0.00261, rising to 0.11739 after Holm adjustment. No review signal cleared the multiple-testing requirement. The apparent profitability of less liquid stocks needs realistic impact and capacity estimates.

F33 and F93 have frequent tied ranks. With average ranks, a quintile may have no members. Only 13.8% of review months were priced for F33, and none were priced for F93. A missing spread is not a zero return. Both fail the 90% requirement.

## Results by signal

IC is mean monthly Spearman correlation. Adjusted p and the four check results refer to review. Net is the monthly high-minus-low spread in bp after 10 bp per dollar traded, per dollar of long notional. Results on thin coverage are descriptive only. The last column lists unmet checks, with **D** for data, **F** for forecast, **C** for costs and **I** for incremental information.

| ID | Signal | Dev IC | Review IC | Adjusted p | Net bp | Failed |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| F01 | Momentum | 0.02045 | 0.02036 | 1.00000 | 17.93 | F |
| F02 | Reversal | 0.02893 | 0.01524 | 1.00000 | -0.29 | F, C |
| F03 | Acceleration | -0.00614 | -0.00634 | 1.00000 | -25.95 | F, C, I |
| F04 | Moving-average distance | -0.01590 | -0.01531 | 1.00000 | -52.44 | F, C, I |
| F05 | 52-week high | -0.01051 | -0.00276 | 1.00000 | -73.47 | F, C, I |
| F06 | Range position | -0.00647 | 0.00115 | 1.00000 | -41.26 | F, C, I |
| F07 | Direction balance | 0.01785 | 0.00745 | 1.00000 | -37.27 | F, C, I |
| F08 | Path efficiency | -0.00434 | -0.00340 | 1.00000 | -35.55 | F, C, I |
| F09 | Risk-scaled momentum | 0.02067 | 0.01655 | 1.00000 | -1.36 | F, C, I |
| F10 | Low volatility | -0.01677 | -0.00883 | 1.00000 | -94.79 | F, C |
| F11 | Downside risk | -0.01423 | -0.00539 | 1.00000 | -90.12 | F, C, I |
| F12 | Volatility compression | 0.00401 | 0.00027 | 1.00000 | -27.91 | F, C |
| F13 | Low skewness | 0.00246 | -0.00363 | 1.00000 | -34.30 | F, C, I |
| F14 | Low kurtosis | -0.00488 | -0.00212 | 1.00000 | -37.35 | F, C, I |
| F15 | Lottery avoidance | -0.00281 | -0.00060 | 1.00000 | -76.66 | F, C |
| F16 | Crash resilience | -0.01228 | -0.00480 | 1.00000 | -79.14 | F, C, I |
| F17 | Autocorrelation | 0.00275 | 0.00509 | 1.00000 | -6.73 | F, C |
| F18 | Low beta | -0.01503 | -0.01244 | 1.00000 | -83.71 | F, C, I |
| F19 | Low correlation | 0.00295 | -0.01224 | 1.00000 | 7.64 | F, I |
| F20 | Relative strength | 0.00602 | 0.00930 | 1.00000 | -8.90 | F, C, I |
| F21 | Residual momentum | 0.00324 | 0.00979 | 1.00000 | 5.28 | F |
| F22 | Residual reversal | 0.02815 | 0.00617 | 1.00000 | -25.45 | F, C, I |
| F23 | Low idiosyncratic volatility | -0.01239 | -0.00387 | 1.00000 | -94.11 | F, C, I |
| F24 | Residual downside | -0.01749 | -0.00584 | 1.00000 | -93.54 | F, C, I |
| F25 | Residual skewness | 0.00518 | -0.00638 | 1.00000 | -36.53 | F, C, I |
| F26 | Downside beta | -0.01763 | -0.01608 | 1.00000 | -81.23 | F, C, I |
| F27 | Asymmetric capture | 0.01978 | 0.01449 | 1.00000 | 9.46 | F |
| F28 | Beta stability | -0.00627 | -0.00298 | 1.00000 | -72.02 | F, C |
| F29 | Delayed response | -0.00151 | 0.00289 | 1.00000 | 22.45 | F, I |
| F30 | Co-crash avoidance | -0.00112 | -0.01352 | 1.00000 | -11.36 | F, C, I |
| F31 | Peer lead | 0.01231 | -0.00090 | 1.00000 | -18.82 | F, C, I |
| F32 | Peer convergence | 0.01728 | 0.01383 | 1.00000 | 8.89 | F |
| F33 | Peer breakout breadth | -0.00556 | -0.01525 | 1.00000 | -94.83 | F, C, I |
| F34 | Correlation breakdown | 0.00371 | 0.00078 | 1.00000 | -22.84 | F, C, I |
| F35 | Peer-relative stability | -0.01149 | -0.00656 | 1.00000 | -91.08 | F, C, I |
| F36 | Time under water | 0.00912 | 0.00292 | 1.00000 | -41.82 | F, C |
| F37 | Drawdown recovery | -0.01112 | -0.01808 | 1.00000 | -80.83 | F, C, I |
| F38 | Volatility asymmetry | 0.00112 | -0.00924 | 1.00000 | -29.91 | F, C, I |
| F39 | Shock age | 0.00184 | -0.00552 | 1.00000 | -34.90 | F, C, I |
| F40 | Return concentration | -0.00384 | -0.00399 | 1.00000 | -29.97 | F, C, I |
| F91 | Amihud illiquidity | 0.01953 | 0.03388 | 0.11739 | 121.27 | F |
| F92 | Abnormal traded value | 0.00784 | -0.00747 | 1.00000 | -52.29 | F, C, I |
| F93 | Price updating | -0.00236 | -0.00575 | 1.00000 | — | F, C, I |
| F94 | High–low spread | -0.00976 | -0.00326 | 1.00000 | -96.66 | F, C, I |
| F95 | Roll spread | -0.00446 | -0.01142 | 1.00000 | -103.49 | F, C, I |

## Case study · F15 and the short leg

The earlier daily pilot ranked stocks by the negative of their largest daily return in the past 12 sessions. Its 2010–2017 mean Rank IC was +0.00928, yet the equal-weight high-minus-low spread averaged −2.01 bp per day on paired observations. Large gains occurred more often in the short basket. Returns above 5% contributed −26.18 bp to the spread, offset by +20.45 bp from returns below −5% and +3.72 bp from the middle. These are contributions divided by full basket size. Future returns are used only for attribution.

The monthly F15 uses 21 sessions and a different exit date. Its review Rank IC was −0.00060. A different holding period, score window and eligible sample preclude attributing the change to one design choice.

## Scope and verification

The study checked 14,940 scheduled factor-months, including missing observations, against an independent ranking calculation on saved scores. It also reconciled 90 HAC standard errors and adjusted p-values and checked cost arithmetic. These checks establish numerical consistency within the experiment. Historical data quality, independent replication and tradability remain open.

This publication contains methods and aggregate diagnostics only. The public pilot does not reproduce the private monthly study. No course data, security-level outputs or trading recommendations are included.
