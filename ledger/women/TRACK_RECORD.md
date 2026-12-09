# Live track record

_Updated 2026-12-09T19:08:10+00:00 · 139 settled · 2 pending · 152/152 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 139 | 0.1664 | 0.8328 | 64.7% | — |
| engine4 | 139 | 0.1666 | 0.8322 | 64.7% | +0.00024 [-0.00042, +0.00137] |
| synthesis | 139 | 0.1664 | 0.8328 | 64.7% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 139 | 31.7% | 31.0% | +0.7 ± 3.4 |
| chokoisky | 139 | 37.4% | 41.2% | -3.8 ± 3.5 |
| frawley | 136 | 36.8% | 34.7% | +2.1 ± 3.4 |
