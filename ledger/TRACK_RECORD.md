# Live track record

_Updated 2026-11-29T18:40:27+00:00 · 1823 settled · 98 pending · 2012/2012 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1823 | 0.2003 | 0.9544 | 55.3% | — |
| engine4 | 1823 | 0.2024 | 0.9751 | 54.5% | +0.00213 [+0.00017, +0.00442] |
| synthesis | 1823 | 0.2003 | 0.9544 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1823 | 32.1% | 31.9% | +0.2 ± 1.0 |
| chokoisky | 1823 | 35.8% | 36.0% | -0.2 ± 1.0 |
| frawley | 1789 | 39.4% | 37.5% | +1.9 ± 1.0 |
