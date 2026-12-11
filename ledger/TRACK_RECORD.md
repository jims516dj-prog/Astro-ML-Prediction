# Live track record

_Updated 2026-12-11T06:49:18+00:00 · 2516 settled · 135 pending · 2777/2777 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2516 | 0.1997 | 0.9596 | 55.2% | — |
| engine4 | 2516 | 0.2015 | 0.9778 | 54.5% | +0.00174 [+0.00007, +0.00352] |
| synthesis | 2516 | 0.1997 | 0.9596 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2516 | 32.6% | 32.9% | -0.3 ± 0.9 |
| chokoisky | 2516 | 36.1% | 35.7% | +0.4 ± 0.9 |
| frawley | 2474 | 40.1% | 39.1% | +1.0 ± 0.9 |
