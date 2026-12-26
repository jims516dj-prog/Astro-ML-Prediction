# Live track record

_Updated 2026-12-26T11:54:47+00:00 · 3411 settled · 349 pending · 3922/3922 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3411 | 0.1966 | 0.9512 | 55.1% | — |
| engine4 | 3411 | 0.1981 | 0.9708 | 54.6% | +0.00151 [+0.00023, +0.00308] |
| synthesis | 3411 | 0.1966 | 0.9512 | 55.1% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3411 | 30.8% | 31.2% | -0.4 ± 0.7 |
| chokoisky | 3411 | 35.9% | 35.5% | +0.4 ± 0.8 |
| frawley | 3349 | 40.0% | 39.2% | +0.9 ± 0.8 |
