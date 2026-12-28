# AlphaLab research plan

**Question.** How many of 100 economically motivated candidate signals contribute incremental, out-of-sample information after accounting for overlap and costs?

## Milestones and acceptance criteria

1. **Pilot.** Start with trailing 12-bar momentum skipping the most recent bar. Inspect one cross-section by hand, compute forward ranks and daily or weekly IC, purge labels crossing the split and verify invariance to future price changes. Use a small offline weekly panel for code checks only.
2. **First 20.** Register each formula, rationale, direction, units and lookback. Save data fingerprints, code versions, per-date coverage and split metrics. Include a negative result and a known redundant control. Validate on a fixed vintage of [French 49 industry portfolio returns](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). Report industry and individual-equity experiments separately.
3. **From 20 to 100.** Expand in batches of 20 with distinct mechanisms. Target market sensitivity and residual risk, volume and liquidity, fundamentals and quality, then valuation and interactions. Require point-in-time filings, universe membership, corporate actions and delisting treatment for the equity sample. Track rejected proposals. Do not count parameter sweeps or monotone copies as independent discoveries.
4. **Redundancy.** Compare daily rank correlations with regressions of long-short returns on the baseline portfolios. Report intercepts with HAC intervals, exposure changes and turnover under alternative constructions. Run joint and single-family exclusions. Test whether the signal survives costs.
5. **Weak signals.** Compare zero prediction, equal weights, OLS, Ridge and Lasso. Tune using purged, expanding-window validation with train-only transformations. Compare prediction error, IC and net returns at matched risk. Evaluate sparse and diffuse simulated signals before interpreting historical differences.
6. **Agent extension.** Offer only validated research functions as tools. Compare random search, independent proposals and parent-history retrieval under identical trial and dollar budgets. Store parents, tool arguments, outcomes and failures. Block access to the final holdout. Replay recorded cases when changing models.

## Research protocol

- First industrial pilot uses daily value-weighted industry returns. Fix the period before inspecting results. Proposed development 1990–2009, validation 2010–2017 and sealed test 2018–2025, with earlier history for warm-up. Store source date and hash. Revised data cannot establish historical data availability.
- Observe through close t. Trade proxy at close t+1. Score the return to t+2. Drop incomplete pairs and log coverage. Delete development labels ending on or after a boundary. Retain past observations for future features.
- Distinguish information coefficients from tradable P&L. Before performance claims, add equal-weight top and bottom quintiles, drift-adjusted turnover and one-way cost scenarios of 0, 5, 10 and 20 bp. Check subperiod stability, alternative lags and multiple testing. Reserve the final test for one frozen specification.
- Keep the first version small. Inputs and results stay local. Commit source, tests, run instructions and a reviewed summary. No trading or API keys are required.

## Reading order

1. Cliff Asness, [Our Model Goes to Six and Saves Value From Redundancy Along the Way](https://www.aqr.com/Insights/Perspectives/Our-Model-Goes-to-Six-and-Saves-Value-From-Redundancy-Along-the-Way) (AQR, 2014). Revisit spanning when measurement changes.
2. Zhouyu Shen and Dacheng Xiu, [Can Machines Learn Weak Signals?](https://arxiv.org/abs/2612.17677) (2026). Test how shrinkage interacts with signal strength.
3. Taian Guo et al., [AlphaPROBE](https://arxiv.org/abs/2602.11917) (2026). Study factor retrieval and ancestry-aware generation. [Authors' code](https://github.com/gta0804/AlphaPROBE).

Engineering inspiration: [Optiver talk](https://talks.tomv.uk/transcripts/aGIUg8zKI8A) at 07:20 and 19:37. Use a fixed test set, trace inputs and replay historical states.
