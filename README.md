# AlphaLab · Engineering 100 Alpha Factors

**How much new information does the next factor add?** This repository follows candidate signals from explicit formulas through cross-sectional evaluation, redundancy tests and, eventually, budget-constrained automated discovery.

**Monthly study** · Of 45 price, risk and liquidity candidates, one passed all four development checks and none passed all four in the previously examined review period. The final holdout remains sealed.

[Qualification criteria](QUALIFICATION.md) · [Results for all 45 signals](VALIDATION.md) · [Monthly formulas and sources](SPECIFICATIONS.md)

**Public code** · The six-stock weekly pilot demonstrates the first 20 signals. The local monthly study uses revised specifications and a larger course panel.

[First notebook](01_momentum.ipynb) · [Factor catalog](FACTORS.md) · [Research plan and references](PLAN.md)

## Reproduce the pilot

Use Python 3.11–3.13. After installing the pinned dependencies, the pilot works offline.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python run.py
python run.py --all --out runs/batch01
```

For an interactive walkthrough, open the notebook in a Jupyter environment with these dependencies. For a personal panel, use a CSV with a unique ISO date column named `date` and one positive adjusted price series per column. Supply a complete observation calendar and use blank cells for gaps. The code sorts dates and never fills missing prices.

```bash
python run.py --prices data/prices.csv --split 2010-01-01 --min-assets 20 --all --out runs/custom
```

Each output directory contains `manifest.json` with input and code fingerprints, `ic.csv` with paired coverage and IC by date, and `summary.csv` with split statistics. The first valid F01 observation is saved as `first_cross_section.csv` when available. Choose a fresh output directory to preserve previous runs.

## A worked example

F01 measures the price move from t−12 through t−1. At t, rank assets by this score. Allow one bar for execution, then compare the ranks with returns from t+1 through t+2. The IC is the Pearson correlation of the two cross-sectional rank vectors, with average ranks for ties. Require at least four paired assets in the demo. Constant vectors have undefined IC.

The bundled Plotly stocks panel contains 105 weekly observations across six technology names in 2018–2019. Two signal dates whose targets enter validation are purged. The last two observations lack completed targets.

| F01 sample | Valid weeks | Mean rank IC | Weekly IC standard deviation |
| --- | ---: | ---: | ---: |
| Development through 2018 | 39 | 0.0681 | 0.5013 |
| Validation from 2019 | 50 | 0.0914 | 0.4995 |

These figures check the calculation on a small, selected universe. A positive sample mean alone gives little evidence of predictive power. This exercise excludes trading costs, delisted securities and historical universe selection. Repeated inspection makes this a development exercise. The research holdout stays separate.

## Next experiment · FRE 7241 daily equities

Use the course OHLCV records to check the supplied price and return matrices for missing sessions, forward fills and corporate actions. Treat the sample as exploratory until historical membership and adjustments are verified. Keep course data local. The current runner needs a prepared wide price CSV. It does not read RData or enforce an end date.

For the first daily run, prepare a panel restricted to 1989–2017 before invoking the runner. The first year provides warm-up observations. The example below uses a provisional minimum of 100 paired stocks. Record the coverage before interpreting any IC.

```bash
python run.py --prices data/fre7241_prices_through_2017.csv --start 1990-01-01 --split 2010-01-01 --min-assets 100 --all --out runs/fre7241_batch01
```

The [100-factor plan](PLAN.md#allocation) reserves F81–F90 for intraday signals and F91–F100 for liquidity. F91–F95 can use daily OHLCV after the input layer is extended. The current `--all` flag evaluates F01–F20 only. CRSP, Compustat, I/B/E/S and NYSE TAQ are planned research sources subject to access. Keep the 2018–2025 holdout sealed.

## Optional comparison · 49 industries

Use the **49 Industry Portfolios [Daily]** CSV ZIP in the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). Keep the original archive and its download date locally. The importer reads the first value-weighted table, converts percent returns to decimals, checks gaps, builds wealth indices and excludes observations after 2017 from the exported panel. This is a different universe and bar frequency. The same 12 bars now cover 12 trading observations.

```bash
python french.py data/49_Industry_Portfolios_daily_CSV.zip
python run.py --prices data/industries.csv --start 1990-01-01 --split 2010-01-01 --min-assets 40 --all --out runs/industry
```

The importer has been tested on a miniature fixture. A full archive run is pending. Summary statistics use each signal's valid dates. Match dates and eligible assets before comparing candidate performance. See the [plan](PLAN.md) for the sealed test, economic costs and model comparisons.
