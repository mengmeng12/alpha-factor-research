# AlphaLab · Engineering 100 Alpha Factors

**Research question.** How many of 100 economically motivated candidate signals add out-of-sample information after controlling for overlap, turnover and trading costs?

**Next experiment.** While WRDS access is pending, use the FRE 7241 daily equity files to audit the inputs and test F01–F20. Develop additional daily price and volume signals only after this check. The six-stock Plotly example remains an offline code check. French 49 is an optional industry comparison.

## Allocation

The budget is 100 hypotheses. F01–F20 are implemented in [factors.py](factors.py) and defined in [FACTORS.md](FACTORS.md). All later IDs are proposals. The order of implementation follows data availability, so work can start on F91–F95 before accounting data arrives.

| IDs | Count | Research family | Development input | Formal research input |
| --- | ---: | --- | --- | --- |
| F01–F20 | 20 | Price paths, risk and exposure | FRE 7241 daily close | CRSP daily equity data |
| F21–F40 | 20 | Relative returns and conditional risk | FRE 7241 daily stock panel | CRSP and matched market benchmarks |
| F41–F60 | 20 | Profitability, investment and quality | Wait for WRDS | Compustat filings and dated CRSP/Compustat links (CCM) |
| F61–F70 | 10 | Valuation | Wait for WRDS | CRSP market equity, Compustat and CCM |
| F71–F80 | 10 | Earnings and expectations | Wait for WRDS | I/B/E/S, dated security links, Compustat and CRSP |
| F81–F90 | 10 | Intraday price and volume patterns | Wait for minute bars | NYSE TAQ trades aggregated to minutes |
| F91–F100 | 10 | Liquidity and trading frictions | FRE 7241 for F91–F95 only | CRSP daily for F91–F95, TAQ trades and quotes for F96–F100 |

**Exactly 20 slots** belong to intraday and liquidity research combined. Daily liquidity proxies count once, inside that allocation. Of the 100 candidates, 45 can be prototyped with the course panel if the inputs pass their checks. Confirm WRDS entitlements, table coverage and date ranges before scheduling the other 55.

## Candidate register

Read each row left to right in ID order. The names below specify research ideas. Before coding, record the formula, hypothesized direction, units, lookback, minimum observations, publication lag, required fields, missing-data rule and rationale. Keep a rejection log. Window changes, monotone transformations and negative controls do not earn new IDs.

| IDs | Candidate ideas in order |
| --- | --- |
| F01–F09 | Existing momentum, reversal, acceleration, moving-average distance, high proximity, range location, direction balance, path efficiency and risk-adjusted return |
| F10–F16 | Existing low volatility, downside risk, volatility compression, skewness, tail thickness, lottery avoidance and crash resilience |
| F17–F20 | Existing return autocorrelation, low beta, low correlation and relative strength |
| F21–F25 | Residual momentum, residual reversal, idiosyncratic volatility, residual downside semideviation, residual skewness |
| F26–F30 | Down-market beta, upside versus downside capture, beta instability, lagged market response, market co-crash frequency |
| F31–F35 | Peer return lead, peer spread convergence, peer breakout breadth, peer correlation breakdown, dispersion of peer-relative returns |
| F36–F40 | Time under water, drawdown recovery speed, volatility after losses versus gains, time since a large residual shock, concentration of squared returns |
| F41–F45 | Gross profits to assets, operating margin, cash return on assets, return on invested capital, operating margin improvement |
| F46–F50 | Accrual intensity, cash conversion of earnings, receivables growth relative to sales, inventory buildup, earnings stability |
| F51–F55 | Asset growth, capital expenditure acceleration, R&D intensity, working capital investment, capital expenditure to depreciation |
| F56–F60 | Interest coverage, net leverage change, cash buffer, short-term debt dependence, dilution from stock compensation |
| F61–F65 | Book to market, earnings yield, free cash flow yield, sales to enterprise value, EBITDA to enterprise value |
| F66–F70 | Dividend yield, net repurchase yield, tangible asset backing, valuation relative to industry, valuation relative to own history |
| F71–F75 | Standardized earnings surprise, revenue surprise, post-announcement drift, consecutive earnings beats, dispersion-scaled forecast miss |
| F76–F80 | EPS revision breadth, consensus growth forecast change, analyst disagreement, forecast staleness, recommendation changes |
| F81–F85 | Opening continuation, midday reversal, closing pressure, overnight gap recovery, close relative to session VWAP |
| F86–F90 | Intraday realized variance, intraday skewness, downside variance share, volume concentration by time of day, price response to abnormal minute volume |
| F91–F95 | Amihud illiquidity, abnormal dollar volume, frequency of zero returns on active days, high–low spread estimate, Roll spread estimate |
| F96–F100 | Relative quoted spread, effective spread, displayed depth imbalance, signed trade imbalance, five-minute price impact |

Use a lagged market model with a leave-one-out benchmark for residuals. Define peers with past data only, exclude the stock itself and freeze the assignment before scoring. Compare F21–F40 with their closest raw-price counterparts. Treat unavailable data or an unidentified estimator as missing. If two proposals collapse to the same ranking, document it and replace one with a distinct hypothesis before counting both.

## Phase 1 · FRE 7241 before WRDS

1. **Audit the inputs.** Inspect the local course files below. Record file hashes, extraction date, time zone, units, price adjustment evidence, first and last valid observations, coverage by year and missingness by stock. A panel with 1,000 ticker columns does not establish historical S&P 500 membership. Treat it as a selected sample.
2. **Build a reproducible daily panel.** Use a local R export and pandas import. Align to the US trading calendar, retain gaps and reject duplicate keys. Check splits, dividends, stale fills, nonpositive prices, negative volume and inconsistent highs/lows. Quarantine suspect windows. Do not forward-fill prices or convert missing returns to zero. If adjustment or membership is unresolved, label results exploratory.
3. **Test the first 20.** Export only 1989–2017 for development, including the warm-up year. The runner accepts a wide CSV with an ISO `date` column and one price column per security. Supply a validated adjusted series for research. Recompute returns from prices and compare against the supplied returns on matched observations. Check one F01 rank IC by hand and test invariance to future observations. Use a separate output directory per run.
4. **Expand only after checks pass.** Report yearly coverage, paired counts, mean IC, IC dispersion and an actual weak or negative result if observed. Add a deliberately redundant control outside the 100. Check F18–F19 against leave-one-out benchmarks. Then prototype F21–F40 and F91–F95. The latter require extending the price-only runner to accept OHLCV. Do not approximate minute signals from daily bars.

| Local input | Role | Main risk to verify |
| --- | --- | --- |
| `sp500.RData` → `sp500env` | Per-symbol daily OHLCV, primary audit source | Field units, corporate actions and missing sessions |
| `sp500_prices.RData` → `pricestock` | Wide close matrix for cross-checking and initial calculations | Lecture code carries observations forward. Compare with per-symbol records before use. |
| `sp500_returns.RData` → `retstock` | Cross-check of return alignment and conventions | Verify simple versus log returns and missing-value treatment |

**Exit criteria.** Produce a local coverage report and a manifest for each run. Before expanding, require a matched F01 hand check, no future-data leakage and no unexplained price jumps on the eligible sample. If a field fails these checks, restrict the experiment to verified fields and log exclusions.

## Phase 2 · After WRDS approval

- **US equity universe.** Build the eligible universe as of each date from CRSP. Use permanent security identifiers and dated exchange and share-type filters. Account for distributions, ticker changes, splits and delisting returns exactly once for the chosen schema. Re-run the course prototypes on CRSP, reporting differences in sample composition and results separately.
- **Accounting and forecasts.** Join Compustat using valid CCM link intervals. Align each observation to its actual public availability, respect revisions and lag after-hours releases. Use dated analyst estimates available before announcements and match the fiscal period and share basis. Verify the I/B/E/S module and linking coverage. Mark blocked signals as pending if required history is unavailable.
- **Intraday and liquidity.** Use a pilot universe chosen with lagged liquidity, then expand after checking data quality. Normalize timestamps to New York sessions, account for early closes, separate auctions, remove invalid trades and stale or crossed quotes, and document trade signing. Build daily scores from completed sessions. Use prevailing quotes for effective spreads and exclude trades whose five-minute impact horizon extends beyond the signal cutoff. Distinguish trade VWAP from a bar-based proxy. Quote-based measures require quotes.
- **Secondary sources.** Keep [French 49](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) as a separate value-weighted industry test and use French factors for benchmark regressions. Existing EODHD minute bars are optional for schema checks only, subject to permitted use and date restrictions. No new EODHD subscription is required. The 2021–2026 cache overlaps or postdates the holdout. Use metadata only during development. Bloomberg is optional for spot checks.

## Evaluation and safeguards

- **Time split.** Use 1989 for warm-up, 1990–2009 for development, 2010–2017 for validation and 2018–2025 for one sealed final test. Enforce the cutoff before computing features, fitting models or exposing data to agents. Do not use 2026 for tuning. The unrelated offline Plotly fixture is a code check only. For short-history sources such as TAQ, specify chronological development and validation windows within the available pre-2018 sample before viewing results. If insufficient, defer evaluation and pre-register a separate future test.
- **Timing.** Observe through close t, use the close of t+1 as an execution proxy and score the return to t+2. For intraday features, aggregate to the same daily decision time. Purge labels that reach the next split, retain earlier history for features, drop incomplete pairs and log coverage. Match eligible stocks and dates across comparisons.
- **Economic tests.** Separate rank IC from tradable P&L. Construct equal-weight top and bottom quintiles, use drift-adjusted turnover and run one-way costs of 0, 5, 10 and 20 bp. Check liquidity, subperiods, execution lags and multiple testing. Freeze the full specification before the final test.
- **Redundancy.** Compare daily rank correlations and spanning regressions of long-short returns on baselines. Report intercepts with HAC intervals, exposures and turnover. Run joint and single-family exclusions and assess survival after costs.
- **Weak signals.** Compare zero prediction, equal weights, OLS, Ridge and Lasso using purged expanding windows and train-only transformations. Compare prediction error, IC and net returns at matched risk. Evaluate sparse and diffuse simulations first.
- **Agent extension.** Expose only validated research functions. Compare random search, independent proposals and parent-history retrieval under identical trial and dollar budgets. Save parents, arguments, results and failures. Deny holdout access and replay recorded cases when changing models.
- **Reproducibility.** Record source vintage and hash, code revision, universe, split dates and coverage. Keep data, credentials, local paths and generated runs out of Git. Publish code, tests, instructions and reviewed summaries only. Revised data alone cannot establish historical availability.

## Reading order

1. Cliff Asness, [Our Model Goes to Six and Saves Value From Redundancy Along the Way](https://www.aqr.com/Insights/Perspectives/Our-Model-Goes-to-Six-and-Saves-Value-From-Redundancy-Along-the-Way) (AQR, 2014). Revisit spanning when measurement changes.
2. Zhouyu Shen and Dacheng Xiu, [Can Machines Learn Weak Signals?](https://arxiv.org/abs/2612.17677) (2026). Test how shrinkage interacts with signal strength.
3. Taian Guo et al., [AlphaPROBE](https://arxiv.org/abs/2602.11917) (2026). Study factor retrieval and ancestry-aware generation. [Authors' code](https://github.com/gta0804/AlphaPROBE).

Engineering inspiration: [Optiver talk](https://talks.tomv.uk/transcripts/aGIUg8zKI8A) at 07:20 and 19:37. Use a fixed test set, trace inputs and replay historical states.
