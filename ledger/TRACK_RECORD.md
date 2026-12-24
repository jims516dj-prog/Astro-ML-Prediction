# Live track record

_Updated 2026-12-24T22:05:17+00:00 · 3329 settled · 168 pending · 3653/3653 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3329 | 0.1974 | 0.9533 | 54.9% | — |
| engine4 | 3329 | 0.1990 | 0.9738 | 54.4% | +0.00160 [+0.00028, +0.00318] |
| synthesis | 3329 | 0.1974 | 0.9533 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3329 | 31.2% | 31.5% | -0.2 ± 0.7 |
| chokoisky | 3329 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 3270 | 39.8% | 38.9% | +0.8 ± 0.8 |
