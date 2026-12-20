# Live track record

_Updated 2026-12-20T20:38:15+00:00 · 3104 settled · 47 pending · 3294/3294 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3104 | 0.1977 | 0.9550 | 54.9% | — |
| engine4 | 3104 | 0.1991 | 0.9697 | 54.4% | +0.00141 [+0.00009, +0.00309] |
| synthesis | 3104 | 0.1977 | 0.9550 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3104 | 31.3% | 31.6% | -0.3 ± 0.8 |
| chokoisky | 3104 | 36.2% | 35.5% | +0.7 ± 0.8 |
| frawley | 3052 | 39.8% | 39.0% | +0.8 ± 0.8 |
