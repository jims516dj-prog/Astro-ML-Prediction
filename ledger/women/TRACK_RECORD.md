# Live track record

_Updated 2026-12-12T04:37:08+00:00 · 147 settled · 10 pending · 168/168 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 147 | 0.1667 | 0.8362 | 64.6% | — |
| engine4 | 147 | 0.1670 | 0.8356 | 64.6% | +0.00022 [-0.00037, +0.00131] |
| synthesis | 147 | 0.1667 | 0.8362 | 64.6% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 147 | 34.0% | 31.6% | +2.4 ± 3.3 |
| chokoisky | 147 | 36.7% | 41.0% | -4.3 ± 3.4 |
| frawley | 144 | 38.9% | 35.9% | +3.0 ± 3.4 |
