"""Run the pilot with packaged weekly data or a local wide panel."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform

import numpy as np
import pandas as pd
import plotly
import plotly.express as px

from evaluate import evaluate, forward
from factors import candidates, momentum


def clean(frame):
    p = frame.copy()
    p.index = pd.to_datetime(p.index, errors="raise")
    p.columns = p.columns.str.strip()
    if (p.index.hasnans or not p.index.is_unique or not p.columns.is_unique
            or p.columns.empty or "" in p.columns):
        raise ValueError("Require unique dates and asset names")
    p = p.sort_index().astype(float)
    if np.isinf(p.values).any() or (p <= 0).any().any():
        raise ValueError("Prices must be finite and positive or missing")
    return p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prices", type=Path, help="CSV with date and one price per asset")
    parser.add_argument("--split", help="first validation date, YYYY-MM-DD")
    parser.add_argument("--min-assets", type=int, default=4)
    parser.add_argument("--start", help="first signal date after optional warm-up")
    parser.add_argument("--all", action="store_true", help="evaluate all 20 candidates")
    parser.add_argument("--out", type=Path, default=Path("runs/pilot"))
    args = parser.parse_args()
    if args.prices and not args.split:
        parser.error("Specify --split for custom data")
    if args.min_assets < 3:
        parser.error("Use at least 3 paired assets")
    if args.prices:
        raw = pd.read_csv(args.prices, index_col="date")
        source = args.prices.name
    else:
        raw = px.data.stocks().set_index("date")
        source = "plotly.express.data.stocks weekly demo"
    prices = clean(raw)
    boundary = args.split or "2019-01-01"
    signals = candidates(prices) if args.all else {"F01_momentum": momentum(prices)}
    daily, summary = evaluate(prices, signals, boundary, args.min_assets, args.start)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    summary.to_csv(out / "summary.csv")
    daily.to_csv(out / "ic.csv", index=False)
    # Retain the first valid F01 cross-section for a pencil-and-paper check.
    first = daily.loc[(daily.factor == "F01_momentum") & daily.rank_ic.notna(), "date"]
    audit_path = out / "first_cross_section.csv"
    if len(first):
        t = first.iloc[0]
        audit = pd.DataFrame({"lag12": prices.shift(12).loc[t],
                              "lag1": prices.shift(1).loc[t],
                              "score": signals["F01_momentum"].loc[t],
                              "entry": prices.shift(-1).loc[t],
                              "exit": prices.shift(-2).loc[t],
                              "target": forward(prices).loc[t]}).dropna()
        audit["score_rank"] = audit.score.rank()
        audit["target_rank"] = audit.target.rank()
        audit["date"] = t
        audit.to_csv(audit_path, index_label="asset")
    elif audit_path.exists():
        audit_path.unlink()
    files = ["run.py", "evaluate.py", "factors.py"]
    manifest = dict(source=source, start=args.start, split=boundary, min_assets=args.min_assets,
                    first=str(prices.index.min()), last=str(prices.index.max()),
                    shape=prices.shape, factors=list(signals),
                    python=platform.python_version(), pandas=pd.__version__,
                    numpy=np.__version__, plotly=plotly.__version__,
                    prices_sha256=sha256(prices.to_csv().encode()).hexdigest(),
                    code_sha256={f: sha256(Path(__file__).with_name(f).read_bytes()).hexdigest()
                                 for f in files})
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(source, prices.shape)
    print(summary.round(4).to_string())


if __name__ == "__main__":
    main()
