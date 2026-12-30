# Live track record

_Updated 2026-12-30T02:48:41+00:00 · 195 settled · 3 pending · 217/217 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 195 | 0.1632 | 0.8263 | 64.1% | — |
| engine4 | 195 | 0.1632 | 0.8254 | 64.6% | +0.00007 [-0.00056, +0.00094] |
| synthesis | 195 | 0.1632 | 0.8263 | 64.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 195 | 32.8% | 30.3% | +2.6 ± 2.8 |
| chokoisky | 195 | 35.9% | 38.9% | -3.0 ± 2.9 |
| frawley | 191 | 39.3% | 38.2% | +1.0 ± 2.9 |
