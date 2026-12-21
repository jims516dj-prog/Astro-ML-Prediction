# Live track record

_Updated 2026-12-21T15:04:50+00:00 · 3111 settled · 48 pending · 3302/3302 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3111 | 0.1976 | 0.9552 | 54.9% | — |
| engine4 | 3111 | 0.1990 | 0.9699 | 54.4% | +0.00141 [+0.00008, +0.00309] |
| synthesis | 3111 | 0.1976 | 0.9552 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3111 | 31.4% | 31.7% | -0.3 ± 0.8 |
| chokoisky | 3111 | 36.1% | 35.5% | +0.7 ± 0.8 |
| frawley | 3058 | 39.8% | 39.0% | +0.8 ± 0.8 |
