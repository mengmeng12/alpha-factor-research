# Batch 01 · Price paths and market exposure

All scores are dimensionless. A positive direction means we hypothesize that higher scores predict higher returns. Windows include t unless a lag is shown. Let P be the price, r the simple one-bar return, m the equal-weight return of available assets including the asset itself, and lag(k) the value k observations ago. The default window is 12 bars. Standard deviations use the sample convention. [Source](factors.py)

| ID | Score | Hypothesis |
| --- | --- | --- |
| F01 | lag(1) P / lag(12) P − 1 | Intermediate moves persist after skipping the latest bar. |
| F02 | −r | Recent price pressure reverses. |
| F03 | Latest six-bar return minus the preceding six-bar return | Trends strengthen before prices fully adjust. |
| F04 | P / mean(P) − 1 | Prices above their moving average continue to rise. |
| F05 | P / max(P) − 1 | Proximity to a recent high captures persistent demand. |
| F06 | (P − min(P)) / (max(P) − min(P)) | Closes near the top of the range indicate buying pressure. |
| F07 | mean(sign(r)) | Frequent gains carry information beyond their size. |
| F08 | sum(r) / sum(abs(r)) | Directional paths contain less offsetting noise. |
| F09 | mean(r) / sd(r) | More stable average gains persist. |
| F10 | −sd(r) | Low realized risk may be underpriced. |
| F11 | −sqrt(mean(min(r, 0)²)) | Smaller downside shocks may signal resilience. |
| F12 | −sd₄(r) / sd(r) | Falling relative volatility indicates stabilization. |
| F13 | sample skewness(r) | Asymmetric gains may capture positive news. |
| F14 | −excess kurtosis(r) | Less extreme returns may signal stability. |
| F15 | −max(r) | Exceptional winners may attract excess demand. |
| F16 | min(r) | A milder worst return may predict resilience. |
| F17 | corr(r, lag(1) r) | Persistence may proxy for gradual repricing. |
| F18 | −cov(r,m) / var(m) | Lower systematic exposure may be rewarded. |
| F19 | −corr(r,m) | Less synchronized names may diversify market shocks. |
| F20 | mean(cross-sectional percentile rank of r) | Consistent relative winners may persist. |

These are candidates, with deliberate overlap across families. A relationship between persistence and expected return in F17 is especially speculative. Small windows and self-inclusion make market estimates noisy. Check F18–F19 against a leave-one-out benchmark in the larger panel. Undefined ratios remain missing. For F01 and F03 only the specified endpoints enter each return. Rolling estimates require full windows.
