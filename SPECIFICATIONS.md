# Monthly signal specifications · v2

[Qualification rules](QUALIFICATION.md) · [Aggregate results](VALIDATION.md) · [Earlier pilot formulas](FACTORS.md)

These are the specifications used for a separate local monthly study. The weekly demonstration in this repository uses the original formulas. **Proxy** retains the core statistic. **Adapted** changes a measure or its inputs. **Inspired** identifies a related paper or economic mechanism only. The citations do not establish the exact signs, parameters or performance of these implementations.

## Conventions

- Use trading sessions. P is today's course close and Pk is the close k sessions ago. R(a,b) = Pb / Pa − 1. A 252–21 window covers 231 daily returns ending 21 sessions ago. A positive score orientation predicts a higher future return. Use simple returns except where specified.
- Apply the [eligibility screen](QUALIFICATION.md#study-design) at formation. Mask bad closes before computing features, without filling gaps. Use full windows unless noted. SD is sample standard deviation. Downside deviation is the root mean square of returns clipped above at zero. Skewness and excess kurtosis use standardized population central moments.
- Each day's market return is the equal-weight return of the other eligible stocks. Estimate residuals using an intercept and market slope fit over the prior 126 sessions with at least 100 pairs. Daily return percentiles use the eligible universe, including the stock itself.
- Select ten other eligible stocks by highest correlation over 126 complete sessions ending 21 days before formation. Freeze that list, take the equally weighted return of at least eight available peers each day and leave smaller baskets missing. These are statistical peers. Industry classifications are unavailable.
- Traded value uses the course close-times-volume field, with unverified dollar units. F91–F95 use daily bars and cannot establish realized execution costs. Unidentified ratios remain missing.
- **Control** identifies the comparison signal used for the matched partial rank IC. It is a single comparison, not a complete portfolio attribution.

## F01–F20 · Price paths and risk

| ID | Signal | Score | Control | Link to prior work |
| --- | --- | --- | --- | --- |
| F01 | Momentum | R(252,21). Skip the most recent month. | F20 | Proxy · [Kenneth French · Daily Mom](https://mba.tuck.dartmouth.edu/pages/Faculty/ken.french/Data_Library/det_mom_factor_daily.html) and [Jegadeesh & Titman · Buying Winners](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1540-6261.1993.tb04702.x) |
| F02 | Reversal | −R(5,0). Test temporary price pressure. | F01 | Adapted · [Lehmann · Fads, Martingales, and Market Efficiency](https://www.nber.org/papers/w2533) |
| F03 | Acceleration | ln(P21/P84) − ln(P84/P147). Compare two earlier quarters. | F01 | Adapted · [Evolution of Historical Prices in Momentum Investing](https://ideas.repec.org/a/eee/finmar/v37y2018icp120-135.html) |
| F04 | Moving-average distance | P/mean₅₀(P) − 1. Continuous trend score. | F01 | Adapted · [Han et al. · A New Anomaly](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/new-anomaly-the-crosssectional-profitability-of-technical-analysis/B9E41049F2E55B4F274D46E72ECA8E29) |
| F05 | 52-week high | P/max₂₅₂(P) − 1. Proximity to a price anchor. | F01 | Proxy · [George & Hwang · 52-Week High](https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.2004.00695.x) |
| F06 | Range position | (P − low)/(high − low) over 252 closes. | F05 | Adapted · [Buy Low and Sell High · 52-Week Range](https://onlinelibrary.wiley.com/doi/full/10.1111/irfi.12263) |
| F07 | Direction balance | Mean sign of returns in the 252–21 window. | F01 | Inspired · [Da et al. · Frog in the Pan](https://academic.oup.com/rfs/article-abstract/27/7/2171/1578455) |
| F08 | Path efficiency | Sum of log returns divided by sum of absolute log returns, 126 days. | F01 | Inspired · [Da et al. · Frog in the Pan](https://academic.oup.com/rfs/article-abstract/27/7/2171/1578455) |
| F09 | Risk-scaled momentum | R(252,21) / (daily SD × √252) over the same interval. | F01 | Adapted · [Barroso & Santa-Clara · Momentum Has Its Moments](https://www.sciencedirect.com/science/article/pii/S0304405X14002566) |
| F10 | Low volatility | −SD of 252 returns, minimum 225. | F18 | Adapted · [Blitz & van Vliet · The Volatility Effect](https://efalken.com/LowVolClassics/BlitzvanVliet2007.pdf#page=3) |
| F11 | Downside risk | Negative downside deviation over 126 returns, minimum 110. | F10 | Inspired · [Ang et al. · Downside Risk](https://www.nber.org/papers/w11824) |
| F12 | Volatility compression | −SD₂₁/SD₁₂₆, minimum 18 and 110 returns respectively. | F10 | Inspired · [Moreira & Muir · Volatility Managed Portfolios](https://www.nber.org/papers/w22208) |
| F13 | Low skewness | −Skewness over 126 returns, minimum 110. Reverses the pilot orientation. | F15 | Adapted · [Amaya et al. · Does Realized Skewness Predict the Cross-Section?](https://www.sciencedirect.com/science/article/abs/pii/S0304405X15001257) |
| F14 | Low kurtosis | −Excess kurtosis over 126 returns, minimum 110. | F10 | Inspired · [Amaya et al. · Does Realized Skewness Predict the Cross-Section?](https://www.sciencedirect.com/science/article/abs/pii/S0304405X15001257) |
| F15 | Lottery avoidance | −Maximum daily return over 21 sessions. Test the MAX anomaly. | F10 | Proxy · [Bali et al. · Maxing Out](https://www.nber.org/papers/w14804) |
| F16 | Crash resilience | Minimum daily return over 63 sessions, minimum 55. | F11 | Inspired · [Bali et al. · Maxing Out](https://www.nber.org/papers/w14804) |
| F17 | Autocorrelation | Correlation of returns with their one-day lag, 63 pairs. | F02 | Inspired · [Lo & MacKinlay · Contrarian Profits](https://www.nber.org/papers/w2977) |
| F18 | Low beta | −Market beta over 252 sessions, minimum 200 pairs. No leverage scaling. | F10 | Adapted · [Frazzini & Pedersen · Betting Against Beta](https://www.aqr.com/Insights/Research/Journal-Article/Betting-Against-Beta) |
| F19 | Low correlation | −Market correlation over 252 sessions, minimum 200 pairs. | F18 | Adapted · [Betting Against Correlation](https://www.sciencedirect.com/science/article/pii/S0304405X1930176X) |
| F20 | Relative strength | Mean daily cross-sectional return percentile over 126–21, minimum 90. | F01 | Inspired · [Kenneth French · Daily Mom](https://mba.tuck.dartmouth.edu/pages/Faculty/ken.french/Data_Library/det_mom_factor_daily.html) |

## F21–F30 · Residuals and conditional exposure

| ID | Signal | Score | Control | Link to prior work |
| --- | --- | --- | --- | --- |
| F21 | Residual momentum | Mean residual divided by residual SD over 252–21, minimum 200. | F01 | Adapted · [Blitz et al. · Residual Momentum](https://www.sciencedirect.com/science/article/pii/S0927539811000041) |
| F22 | Residual reversal | −Sum of five daily residuals. | F02 | Adapted · [Da et al. · Decomposing Short-Term Return Reversal](https://www.newyorkfed.org/research/staff_reports/sr513.html) |
| F23 | Low idiosyncratic volatility | −Residual SD over 63 days, minimum 50. | F10 | Adapted · [Ang et al. · The Cross-Section of Volatility and Expected Returns](https://www.nber.org/papers/w10852) |
| F24 | Residual downside | Negative residual downside deviation over 126 days, minimum 100. | F11 | Inspired · [Ang et al. · Downside Risk](https://www.nber.org/papers/w11824) |
| F25 | Residual skewness | −Historical residual skewness over 126 days, minimum 100. | F13 | Adapted · [Boyer et al. · Expected Idiosyncratic Skewness](https://academic.oup.com/rfs/article-abstract/23/1/169/1578688?login=false) |
| F26 | Downside beta | −Beta on negative market days over 252 sessions, minimum 90 down days. | F18 | Adapted · [Ang et al. · Downside Risk](https://www.nber.org/papers/w11824) |
| F27 | Asymmetric capture | Up capture minus down capture over 252 days. Divide conditional mean stock return by conditional mean market return for each sign, minimum 90 per side. | F18 | Inspired · [Ang et al. · Downside Risk](https://www.nber.org/papers/w11824) |
| F28 | Beta stability | −SD of four consecutive 63-day betas, minimum 50 pairs per block. | F18 | Inspired · [Bali, Engle & Tang · Conditional Beta](https://www.econstor.eu/bitstream/10419/108622/1/erf_wp_1305.pdf#page=6) |
| F29 | Delayed response | Partial correlation of stock return and lagged market return controlling for current market return, 252 sessions, minimum 190 triples. | F18 | Adapted · [Hou & Moskowitz · Price Delay](https://ideas.repec.org/a/oup/rfinst/v18y2005i3p981-1020.html) |
| F30 | Co-crash avoidance | −Fraction of market bottom-decile days when the stock is also in its own bottom decile, 252 days, minimum 200 pairs. | F16 | Adapted · [Systematic Tail Risk](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/systematic-tail-risk/091C69BE13715A37AE28B5DE5E128C7C) |

## F31–F40 · Peers and drawdowns

| ID | Signal | Score | Control | Link to prior work |
| --- | --- | --- | --- | --- |
| F31 | Peer lead | Compound peer returns over 20 sessions through yesterday. | F01 | Adapted · [Moskowitz & Grinblatt · Industry Momentum](https://www.aqr.com/Insights/Research/Journal-Article/Do-Industries-Explain-Momentum) |
| F32 | Peer convergence | Sum of peer minus stock returns over 21 sessions. | F02 | Adapted · [Gatev et al. · Pairs Trading](https://www.nber.org/papers/w7032) |
| F33 | Peer breakout breadth | Fraction of peers at their 63-close high, including ties. Require eight peers with full histories. | F05 | Inspired · [George & Hwang · 52-Week High](https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.2004.00695.x) |
| F34 | Correlation breakdown | 21-day minus five-day correlation with the peer basket. | F19 | Inspired · [Gatev et al. · Pairs Trading](https://www.nber.org/papers/w7032) |
| F35 | Peer-relative stability | −SD of stock minus peer returns over 21 days. | F10 | Inspired · [Ang et al. · The Cross-Section of Volatility and Expected Returns](https://www.nber.org/papers/w10852) |
| F36 | Time under water | −Sessions since the most recent high among 252 closes, divided by 252. | F05 | Inspired · [The Temporal Dimension of Drawdown](https://cdar.econ.berkeley.edu/publications/2015-04-temporal-dimension-drawdown.html) |
| F37 | Drawdown recovery | Fraction of worst drawdown recovered by formation, divided by sessions since the first deepest trough, floored at one session. Use 252 closes. | F36 | Inspired · [The Temporal Dimension of Drawdown](https://cdar.econ.berkeley.edu/publications/2015-04-temporal-dimension-drawdown.html) |
| F38 | Volatility asymmetry | −Ratio of return SD following losses to SD following gains over 126 sessions, minimum 35 per sign. | F11 | Inspired · [Ang et al. · Downside Risk](https://www.nber.org/papers/w11824) |
| F39 | Shock age | Sessions since absolute residual reached 2.5 times prior 63-day residual SD (minimum 50), capped at 126 and divided by 126. Require 126 valid standardized residuals. | F15 | Inspired · [Stock Price Jumps and Cross-Sectional Return Predictability](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/stock-price-jumps-and-crosssectional-return-predictability/D4C3FCC3539FF3FB0ED10318BEA7B5FF) |
| F40 | Return concentration | −Sum of fourth powers of 63 returns divided by squared sum of squares. | F14 | Inspired · [Stock Price Jumps and Cross-Sectional Return Predictability](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/stock-price-jumps-and-crosssectional-return-predictability/D4C3FCC3539FF3FB0ED10318BEA7B5FF) |

## F91–F95 · Daily liquidity proxies

| ID | Signal | Score | Control | Link to prior work |
| --- | --- | --- | --- | --- |
| F91 | Amihud illiquidity | 10⁶ × mean absolute return divided by same-day traded value, averaging daily ratios over 21 days, minimum 18. | F10 | Adapted · [Amihud · Illiquidity and Stock Returns](https://www.sciencedirect.com/science/article/pii/S1386418101000246) |
| F92 | Abnormal traded value | Log ratio of five-day mean traded value to preceding 63-day mean. | F02 | Adapted · [Gervais et al. · The High Volume Return Premium](https://sites.duke.edu/sgervais/research/gervais-kaniel-mingelgrin-2001/) |
| F93 | Price updating | −Fraction of zero returns in 63 active sessions, minimum 55 valid. The stale-price screen affects this proxy. | F10 | Inspired · [Lesmond et al. · A New Estimate of Transaction Costs](https://academic.oup.com/rfs/article-abstract/12/5/1113/1565408) |
| F94 | High–low spread | −Mean two-session Corwin–Schultz spread across 21 pairs, minimum 18. Floor negative alpha at zero and omit overnight adjustment. | F10 | Adapted · [Corwin & Schultz · High–Low Spread](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1540-6261.2012.01729.x) |
| F95 | Roll spread | −2√(−lag-one covariance of close changes)/P using 63 pairs. Nonnegative covariance is unidentified. | F10 | Proxy · [Roll · Implicit Bid–Ask Spread](https://authors.library.caltech.edu/records/afwsc-6bb61) |


For F94, B is the sum of squared daily log high-to-low ratios for two adjacent sessions. G is the squared log ratio of the highest high to the lowest low across both days. Set c = 3 − 2√2 and α = max(0, (√(2B) − √B)/c − √(G/c)). The two-day spread estimate is 2 tanh(α/2).
