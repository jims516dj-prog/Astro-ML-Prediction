# Live track record

_Updated 2026-12-23T22:01:36+00:00 · 3272 settled · 54 pending · 3482/3482 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3272 | 0.1976 | 0.9549 | 54.8% | — |
| engine4 | 3272 | 0.1990 | 0.9715 | 54.3% | +0.00143 [+0.00015, +0.00306] |
| synthesis | 3272 | 0.1976 | 0.9549 | 54.8% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3272 | 31.1% | 31.4% | -0.4 ± 0.8 |
| chokoisky | 3272 | 36.0% | 35.4% | +0.5 ± 0.8 |
| frawley | 3213 | 39.6% | 38.9% | +0.7 ± 0.8 |
