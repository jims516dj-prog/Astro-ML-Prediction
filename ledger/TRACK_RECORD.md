# Live track record

_Updated 2026-12-22T22:05:29+00:00 · 3205 settled · 45 pending · 3403/3403 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3205 | 0.1975 | 0.9546 | 54.8% | — |
| engine4 | 3205 | 0.1989 | 0.9699 | 54.3% | +0.00139 [+0.00011, +0.00301] |
| synthesis | 3205 | 0.1975 | 0.9546 | 54.8% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3205 | 31.3% | 31.5% | -0.2 ± 0.8 |
| chokoisky | 3205 | 35.9% | 35.4% | +0.5 ± 0.8 |
| frawley | 3147 | 39.8% | 39.0% | +0.8 ± 0.8 |
