# Live track record

_Updated 2026-12-11T22:06:52+00:00 · 2547 settled · 239 pending · 2912/2912 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2547 | 0.1997 | 0.9601 | 55.1% | — |
| engine4 | 2547 | 0.2014 | 0.9781 | 54.5% | +0.00172 [+0.00007, +0.00350] |
| synthesis | 2547 | 0.1997 | 0.9601 | 55.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2547 | 32.9% | 33.0% | -0.2 ± 0.9 |
| chokoisky | 2547 | 36.0% | 35.6% | +0.4 ± 0.9 |
| frawley | 2504 | 40.0% | 39.1% | +0.9 ± 0.9 |
