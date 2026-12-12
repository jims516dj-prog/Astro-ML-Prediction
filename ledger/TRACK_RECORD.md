# Live track record

_Updated 2026-12-12T04:36:55+00:00 · 2552 settled · 244 pending · 2922/2922 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2552 | 0.1997 | 0.9604 | 55.1% | — |
| engine4 | 2552 | 0.2014 | 0.9783 | 54.5% | +0.00172 [+0.00012, +0.00359] |
| synthesis | 2552 | 0.1997 | 0.9604 | 55.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2552 | 32.8% | 33.0% | -0.2 ± 0.9 |
| chokoisky | 2552 | 36.1% | 35.6% | +0.5 ± 0.9 |
| frawley | 2509 | 40.0% | 39.2% | +0.8 ± 0.9 |
