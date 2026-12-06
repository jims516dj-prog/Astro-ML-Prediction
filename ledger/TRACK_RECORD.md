# Live track record

_Updated 2026-12-06T22:00:03+00:00 · 2319 settled · 83 pending · 2518/2518 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2319 | 0.2002 | 0.9596 | 55.2% | — |
| engine4 | 2319 | 0.2021 | 0.9793 | 54.5% | +0.00189 [+0.00009, +0.00392] |
| synthesis | 2319 | 0.2002 | 0.9596 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2319 | 32.5% | 32.8% | -0.3 ± 0.9 |
| chokoisky | 2319 | 36.6% | 36.1% | +0.5 ± 0.9 |
| frawley | 2280 | 40.1% | 38.5% | +1.5 ± 0.9 |
