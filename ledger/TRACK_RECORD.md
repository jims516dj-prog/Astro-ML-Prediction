# Live track record

_Updated 2026-12-04T09:13:28+00:00 · 2046 settled · 175 pending · 2324/2324 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2046 | 0.1993 | 0.9509 | 56.0% | — |
| engine4 | 2046 | 0.2014 | 0.9732 | 55.2% | +0.00214 [+0.00012, +0.00450] |
| synthesis | 2046 | 0.1993 | 0.9509 | 56.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2046 | 32.0% | 32.2% | -0.2 ± 1.0 |
| chokoisky | 2046 | 36.7% | 36.3% | +0.3 ± 1.0 |
| frawley | 2011 | 40.0% | 38.1% | +1.9 ± 1.0 |
