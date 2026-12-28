import numpy as np
import pandas as pd
import plotly.express as px
import pytest

from evaluate import evaluate, forward, rank_ic, split_dates
from factors import candidates, momentum
from french import development_panel, read_returns
from run import clean


@pytest.fixture
def p():
    return clean(px.data.stocks().set_index("date"))


def test_signal_and_execution_lag(p):
    pd.testing.assert_series_equal(momentum(p).iloc[12], p.iloc[11] / p.iloc[0] - 1,
                                   check_names=False)
    pd.testing.assert_series_equal(forward(p).iloc[12], p.iloc[14] / p.iloc[13] - 1,
                                   check_names=False)
    assert momentum(p).iloc[:12].isna().all().all()
    assert forward(p).tail(2).isna().all().all()


def test_known_rank_differences(p):
    # Six names in the first eligible week. Sum of squared rank gaps is 34.
    first = rank_ic(momentum(p), forward(p)).rank_ic.dropna()
    assert first.index[0] == pd.Timestamp("2018-03-26")
    assert first.iloc[0] == pytest.approx(1 - 6 * 34 / (6 * 35))


def test_future_prices_do_not_affect_history(p):
    changed = p.copy()
    changed.iloc[61:] *= np.arange(2, 8)
    before, after = candidates(p), candidates(changed)
    assert len(before) == 20
    for name in before:
        assert before[name].notna().any().any()
        pd.testing.assert_frame_equal(before[name].iloc[:61], after[name].iloc[:61])


def test_rank_after_pairwise_drop_and_ties():
    a = pd.DataFrame([[1, 2, 3, 4, 4], [1, 1, 1, 1, 1]])
    b = pd.DataFrame([[1, np.nan, 2, 3, 3], [1, 2, 3, 4, 5]])
    result = rank_ic(a, b)
    assert result.rank_ic[0] == pytest.approx(1)
    assert np.isnan(result.rank_ic[1])
    assert np.isnan(rank_ic(a, b, 5).rank_ic[0])


def test_purge_and_warmup(p):
    s = split_dates(p.index, p.index[53])
    assert list(s.iloc[50:54]) == ["development", "purged", "purged", "validation"]
    assert s.tail(2).eq("unlabeled").all()
    d, stats = evaluate(p, candidates(p), "2019-01-01", 4, p.index[20])
    assert stats.shape[0] == 40 and stats.n_dates.min() > 0
    assert d.loc[d.split.isin(["warmup", "purged", "unlabeled"]), "rank_ic"].isna().all()
    assert stats.loc[("F01_momentum", "development"), "n_dates"] == 31


def test_monotone_copy_has_identical_ic(p):
    score = momentum(p)
    pd.testing.assert_frame_equal(rank_ic(score, forward(p)), rank_ic(2 * score, forward(p)))


def test_cleaning(p):
    pd.testing.assert_frame_equal(clean(p.iloc[::-1]), p)
    with pytest.raises(ValueError):
        clean(pd.concat([p, p.head(1)]))
    for value in (0, -1, np.inf):
        with pytest.raises(ValueError):
            clean(p.replace(p.iloc[0, 0], value))


def test_gap_is_not_forward_filled(p):
    p.iloc[14, 0] = np.nan
    assert np.isnan(candidates(p)["F02_reversal"].iloc[15, 0])
    assert np.isnan(forward(p).iloc[12, 0])


def test_french_table_and_holdout():
    header = "," + ",".join(f"ind{i}" for i in range(49))
    table = header + "\n20171229" + ",1.50" * 49 + "\n20180102" + ",-99.99" * 49
    r = read_returns("preamble\n" + table + "\n\n" + table)
    assert r.shape == (2, 49) and r.iloc[1].isna().all()
    dev = development_panel(r)
    assert dev.shape == (1, 49) and dev.iloc[0, 0] == pytest.approx(1.015)
    with pytest.raises(ValueError):
        development_panel(r * np.nan)
