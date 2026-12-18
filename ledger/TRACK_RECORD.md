# Live track record

_Updated 2026-12-18T21:17:16+00:00 · 2896 settled · 238 pending · 3271/3271 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2896 | 0.1975 | 0.9533 | 55.3% | — |
| engine4 | 2896 | 0.1990 | 0.9691 | 54.8% | +0.00151 [+0.00010, +0.00312] |
| synthesis | 2896 | 0.1975 | 0.9533 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2896 | 31.5% | 31.8% | -0.3 ± 0.8 |
| chokoisky | 2896 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 2850 | 40.1% | 39.3% | +0.8 ± 0.8 |
