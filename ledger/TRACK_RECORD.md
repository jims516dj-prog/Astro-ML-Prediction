# Live track record

_Updated 2027-01-01T06:44:03+00:00 · 4056 settled · 260 pending · 4566/4566 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 4056 | 0.1983 | 0.9607 | 54.3% | — |
| engine4 | 4056 | 0.1996 | 0.9854 | 54.0% | +0.00136 [+0.00032, +0.00262] |
| synthesis | 4056 | 0.1983 | 0.9607 | 54.3% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 4056 | 29.9% | 30.3% | -0.4 ± 0.7 |
| chokoisky | 4056 | 35.5% | 35.0% | +0.5 ± 0.7 |
| frawley | 3986 | 39.5% | 38.8% | +0.6 ± 0.7 |
