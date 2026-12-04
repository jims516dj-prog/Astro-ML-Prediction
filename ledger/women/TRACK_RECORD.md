# Live track record

_Updated 2026-12-04T19:47:35+00:00 · 123 settled · 10 pending · 143/143 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 123 | 0.1727 | 0.8615 | 63.4% | — |
| engine4 | 123 | 0.1729 | 0.8608 | 63.4% | +0.00027 [-0.00058, +0.00145] |
| synthesis | 123 | 0.1727 | 0.8615 | 63.4% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 123 | 30.1% | 30.9% | -0.8 ± 3.7 |
| chokoisky | 123 | 34.1% | 40.5% | -6.3 ± 3.8 |
| frawley | 120 | 33.3% | 33.1% | +0.3 ± 3.7 |
