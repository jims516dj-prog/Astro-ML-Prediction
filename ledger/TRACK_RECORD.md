# Live track record

_Updated 2027-01-01T13:49:24+00:00 · 4068 settled · 257 pending · 4578/4578 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 4068 | 0.1983 | 0.9608 | 54.3% | — |
| engine4 | 4068 | 0.1996 | 0.9855 | 54.0% | +0.00135 [+0.00032, +0.00261] |
| synthesis | 4068 | 0.1983 | 0.9608 | 54.3% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 4068 | 29.9% | 30.3% | -0.4 ± 0.7 |
| chokoisky | 4068 | 35.5% | 35.0% | +0.5 ± 0.7 |
| frawley | 3998 | 39.5% | 38.9% | +0.6 ± 0.7 |
