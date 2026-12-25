# Live track record

_Updated 2026-12-25T12:31:26+00:00 · 3336 settled · 266 pending · 3760/3760 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3336 | 0.1972 | 0.9528 | 55.0% | — |
| engine4 | 3336 | 0.1988 | 0.9732 | 54.5% | +0.00158 [+0.00024, +0.00321] |
| synthesis | 3336 | 0.1972 | 0.9528 | 55.0% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3336 | 31.2% | 31.4% | -0.2 ± 0.7 |
| chokoisky | 3336 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 3277 | 39.8% | 39.0% | +0.9 ± 0.8 |
