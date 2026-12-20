# Live track record

_Updated 2026-12-20T10:56:30+00:00 · 182 settled · 8 pending · 201/201 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 182 | 0.1641 | 0.8334 | 64.3% | — |
| engine4 | 182 | 0.1643 | 0.8329 | 64.3% | +0.00018 [-0.00032, +0.00100] |
| synthesis | 182 | 0.1641 | 0.8334 | 64.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 182 | 32.4% | 30.8% | +1.6 ± 3.0 |
| chokoisky | 182 | 35.7% | 39.1% | -3.4 ± 3.1 |
| frawley | 178 | 39.9% | 38.0% | +1.9 ± 3.1 |
