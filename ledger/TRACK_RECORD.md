# Live track record

_Updated 2026-12-08T02:37:36+00:00 · 2373 settled · 103 pending · 2596/2596 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2373 | 0.1999 | 0.9572 | 55.3% | — |
| engine4 | 2373 | 0.2017 | 0.9765 | 54.6% | +0.00184 [+0.00012, +0.00393] |
| synthesis | 2373 | 0.1999 | 0.9572 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2373 | 32.5% | 32.7% | -0.2 ± 0.9 |
| chokoisky | 2373 | 36.5% | 36.0% | +0.5 ± 0.9 |
| frawley | 2333 | 40.1% | 38.6% | +1.5 ± 0.9 |
