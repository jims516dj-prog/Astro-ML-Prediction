# Live track record

_Updated 2026-12-31T22:46:13+00:00 · 4055 settled · 201 pending · 4504/4504 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 4055 | 0.1982 | 0.9606 | 54.3% | — |
| engine4 | 4055 | 0.1996 | 0.9854 | 54.0% | +0.00136 [+0.00027, +0.00268] |
| synthesis | 4055 | 0.1982 | 0.9606 | 54.3% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 4055 | 29.9% | 30.3% | -0.4 ± 0.7 |
| chokoisky | 4055 | 35.5% | 35.0% | +0.5 ± 0.7 |
| frawley | 3985 | 39.4% | 38.8% | +0.6 ± 0.7 |
