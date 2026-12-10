# Live track record

_Updated 2026-12-10T21:01:19+00:00 · 141 settled · 5 pending · 157/157 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 141 | 0.1664 | 0.8362 | 64.5% | — |
| engine4 | 141 | 0.1666 | 0.8357 | 64.5% | +0.00023 [-0.00046, +0.00125] |
| synthesis | 141 | 0.1664 | 0.8362 | 64.5% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 141 | 31.9% | 30.9% | +1.0 ± 3.4 |
| chokoisky | 141 | 37.6% | 41.2% | -3.6 ± 3.5 |
| frawley | 138 | 37.0% | 34.8% | +2.2 ± 3.4 |
