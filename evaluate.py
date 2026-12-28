"""Cross-sectional rank IC with an execution lag and purged split."""
import pandas as pd


def forward(prices):
    return prices.shift(-2) / prices.shift(-1) - 1


def rank_ic(scores, target, min_assets=4):
    """Rank only the paired sample. Constant cross-sections have undefined IC."""
    if not scores.index.equals(target.index) or not scores.columns.equals(target.columns):
        raise ValueError("Panel axes must match")
    valid = scores.notna() & target.notna()
    x = scores.where(valid).rank(axis=1)
    y = target.where(valid).rank(axis=1)
    n = valid.sum(axis=1)
    ic = x.corrwith(y, axis=1).where(n >= min_assets)
    return pd.DataFrame({"n_pairs": n, "rank_ic": ic})


def split_dates(index, boundary):
    boundary = pd.Timestamp(boundary)
    end = index.to_series().shift(-2)
    split = pd.Series("purged", index=index)
    split.loc[end < boundary] = "development"
    split.loc[(index >= boundary) & end.notna()] = "validation"
    split.loc[end.isna()] = "unlabeled"
    return split


def evaluate(prices, factors, boundary, min_assets, start=None):
    labels = forward(prices)
    split = split_dates(prices.index, boundary)
    if start is not None:
        split.loc[prices.index < pd.Timestamp(start)] = "warmup"
    rows = []
    for name, scores in factors.items():
        table = rank_ic(scores, labels, min_assets)
        table["factor"] = name
        table["split"] = split
        table.loc[~split.isin(["development", "validation"]), "rank_ic"] = float("nan")
        rows.append(table)
    daily = pd.concat(rows).rename_axis("date").reset_index()
    used = daily[daily.split.isin(["development", "validation"])]
    if used.split.nunique() != 2:
        raise ValueError("Choose a boundary inside the sample with room for labels")
    summary = used.groupby(["factor", "split"]).agg(
        n_dates=("rank_ic", "count"), mean_ic=("rank_ic", "mean"),
        sd_ic=("rank_ic", "std"), mean_pairs=("n_pairs", "mean"),
    )
    if (summary.groupby(level="split").n_dates.sum() == 0).any():
        raise ValueError("Insufficient valid cross-sections in one split")
    return daily, summary
