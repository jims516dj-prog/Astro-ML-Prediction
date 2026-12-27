# Live track record

_Updated 2026-12-27T12:01:02+00:00 · 3646 settled · 215 pending · 4029/4029 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3646 | 0.1971 | 0.9539 | 54.9% | — |
| engine4 | 3646 | 0.1986 | 0.9766 | 54.5% | +0.00151 [+0.00033, +0.00297] |
| synthesis | 3646 | 0.1971 | 0.9539 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3646 | 30.3% | 30.7% | -0.4 ± 0.7 |
| chokoisky | 3646 | 35.8% | 35.4% | +0.4 ± 0.7 |
| frawley | 3581 | 39.7% | 38.9% | +0.8 ± 0.7 |
