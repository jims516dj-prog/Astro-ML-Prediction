# Live track record

_Updated 2026-12-06T22:21:58+00:00 · 2323 settled · 79 pending · 2518/2518 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2323 | 0.2002 | 0.9592 | 55.2% | — |
| engine4 | 2323 | 0.2020 | 0.9789 | 54.5% | +0.00188 [+0.00009, +0.00392] |
| synthesis | 2323 | 0.2002 | 0.9592 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2323 | 32.6% | 32.8% | -0.3 ± 0.9 |
| chokoisky | 2323 | 36.5% | 36.0% | +0.5 ± 0.9 |
| frawley | 2284 | 40.1% | 38.6% | +1.6 ± 0.9 |
