# Live track record

_Updated 2026-12-19T20:23:44+00:00 · 179 settled · 11 pending · 201/201 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 179 | 0.1655 | 0.8409 | 63.7% | — |
| engine4 | 179 | 0.1657 | 0.8405 | 63.7% | +0.00018 [-0.00034, +0.00105] |
| synthesis | 179 | 0.1655 | 0.8409 | 63.7% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 179 | 31.8% | 30.2% | +1.7 ± 3.0 |
| chokoisky | 179 | 35.8% | 39.0% | -3.2 ± 3.1 |
| frawley | 175 | 40.0% | 38.0% | +2.0 ± 3.1 |
