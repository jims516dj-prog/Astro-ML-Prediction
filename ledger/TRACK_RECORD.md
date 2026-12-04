# Live track record

_Updated 2026-12-04T01:24:07+00:00 · 2044 settled · 173 pending · 2320/2320 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2044 | 0.1993 | 0.9503 | 56.0% | — |
| engine4 | 2044 | 0.2015 | 0.9727 | 55.2% | +0.00214 [+0.00011, +0.00451] |
| synthesis | 2044 | 0.1993 | 0.9503 | 56.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2044 | 32.0% | 32.3% | -0.2 ± 1.0 |
| chokoisky | 2044 | 36.6% | 36.3% | +0.3 ± 1.0 |
| frawley | 2009 | 40.0% | 38.1% | +1.9 ± 1.0 |
