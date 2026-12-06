# Live track record

_Updated 2026-12-06T14:35:11+00:00 · 2248 settled · 146 pending · 2509/2509 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2248 | 0.2007 | 0.9596 | 55.2% | — |
| engine4 | 2248 | 0.2027 | 0.9800 | 54.5% | +0.00195 [+0.00009, +0.00413] |
| synthesis | 2248 | 0.2007 | 0.9596 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2248 | 32.3% | 32.5% | -0.2 ± 0.9 |
| chokoisky | 2248 | 36.6% | 36.1% | +0.4 ± 0.9 |
| frawley | 2210 | 40.2% | 38.6% | +1.5 ± 0.9 |
