# Live track record

_Updated 2026-12-19T20:23:05+00:00 · 3013 settled · 137 pending · 3289/3289 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3013 | 0.1983 | 0.9558 | 55.0% | — |
| engine4 | 3013 | 0.1997 | 0.9710 | 54.5% | +0.00145 [+0.00007, +0.00315] |
| synthesis | 3013 | 0.1983 | 0.9558 | 55.0% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3013 | 31.8% | 31.7% | +0.0 ± 0.8 |
| chokoisky | 3013 | 36.3% | 35.5% | +0.8 ± 0.8 |
| frawley | 2962 | 40.1% | 39.0% | +1.1 ± 0.8 |
