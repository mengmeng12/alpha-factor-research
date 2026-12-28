"""One row per observation, one column per asset. Higher scores rank first."""
import numpy as np
import pandas as pd


def momentum(prices: pd.DataFrame) -> pd.DataFrame:
    """F01. Return over the last 12 bars, ignoring the latest one-bar move."""
    return prices.shift(1) / prices.shift(12) - 1


def candidates(p: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """All lookbacks are in input bars. Each calculation is backward-looking."""
    r = p.pct_change(fill_method=None)
    w = r.rolling(12)
    high, low = p.rolling(12).max(), p.rolling(12).min()
    mean, sd = w.mean(), w.std()
    market = r.mean(axis=1)
    beta = w.cov(market).div(market.rolling(12).var(), axis=0)
    past = r.shift(1)
    signed = np.sign(r)
    # A gap breaks the window. Never impute a missing return as zero.
    scores = {
        "F01_momentum": momentum(p),
        "F02_reversal": -r,
        "F03_acceleration": (p / p.shift(6) - 1) - (p.shift(6) / p.shift(12) - 1),
        "F04_ma_distance": p / p.rolling(12).mean() - 1,
        "F05_high_proximity": p / high - 1,
        "F06_range_location": (p - low) / (high - low),
        "F07_direction_balance": signed.rolling(12).mean(),
        "F08_path_efficiency": w.sum() / r.abs().rolling(12).sum(),
        "F09_risk_adjusted": mean / sd,
        "F10_low_vol": -sd,
        "F11_downside": -np.sqrt(r.clip(upper=0).pow(2).rolling(12).mean()),
        "F12_vol_compression": -r.rolling(4).std() / sd,
        "F13_skew": w.skew(),
        "F14_thin_tails": -w.kurt(),
        "F15_lottery_avoidance": -w.max(),
        "F16_crash_resilience": w.min(),
        "F17_autocorrelation": w.corr(past),
        "F18_low_beta": -beta,
        "F19_low_correlation": -w.corr(market),
        "F20_relative_strength": r.rank(axis=1, pct=True).rolling(12).mean(),
    }
    return {k: v.replace([np.inf, -np.inf], np.nan).where(p.notna())
            for k, v in scores.items()}
