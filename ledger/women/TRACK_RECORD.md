# Live track record

_Updated 2026-12-08T22:32:34+00:00 · 138 settled · 3 pending · 152/152 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 138 | 0.1665 | 0.8290 | 65.2% | — |
| engine4 | 138 | 0.1667 | 0.8284 | 65.2% | +0.00024 [-0.00044, +0.00153] |
| synthesis | 138 | 0.1665 | 0.8290 | 65.2% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 138 | 31.2% | 31.0% | +0.2 ± 3.4 |
| chokoisky | 138 | 37.7% | 41.1% | -3.4 ± 3.5 |
| frawley | 135 | 37.0% | 34.7% | +2.3 ± 3.4 |
