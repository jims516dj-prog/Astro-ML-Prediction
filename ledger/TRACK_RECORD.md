# Live track record

_Updated 2026-12-24T12:41:11+00:00 · 3282 settled · 102 pending · 3540/3540 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3282 | 0.1973 | 0.9535 | 54.9% | — |
| engine4 | 3282 | 0.1987 | 0.9700 | 54.4% | +0.00141 [+0.00014, +0.00296] |
| synthesis | 3282 | 0.1973 | 0.9535 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3282 | 31.0% | 31.4% | -0.4 ± 0.8 |
| chokoisky | 3282 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 3223 | 39.7% | 38.9% | +0.8 ± 0.8 |
