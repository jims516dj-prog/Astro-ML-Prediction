# Live track record

_Updated 2026-12-06T23:28:10+00:00 · 2328 settled · 74 pending · 2518/2518 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2328 | 0.2003 | 0.9592 | 55.2% | — |
| engine4 | 2328 | 0.2022 | 0.9788 | 54.6% | +0.00188 [+0.00009, +0.00392] |
| synthesis | 2328 | 0.2003 | 0.9592 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2328 | 32.6% | 32.9% | -0.2 ± 0.9 |
| chokoisky | 2328 | 36.6% | 36.0% | +0.5 ± 0.9 |
| frawley | 2289 | 40.2% | 38.6% | +1.6 ± 0.9 |
