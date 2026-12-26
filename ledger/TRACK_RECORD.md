# Live track record

_Updated 2026-12-26T20:59:24+00:00 · 3634 settled · 133 pending · 3935/3935 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3634 | 0.1971 | 0.9539 | 54.9% | — |
| engine4 | 3634 | 0.1986 | 0.9766 | 54.5% | +0.00151 [+0.00032, +0.00301] |
| synthesis | 3634 | 0.1971 | 0.9539 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3634 | 30.4% | 30.8% | -0.4 ± 0.7 |
| chokoisky | 3634 | 35.8% | 35.4% | +0.3 ± 0.7 |
| frawley | 3569 | 39.7% | 38.9% | +0.8 ± 0.7 |
