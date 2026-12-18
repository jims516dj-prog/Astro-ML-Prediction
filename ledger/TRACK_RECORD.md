# Live track record

_Updated 2026-12-18T09:24:39+00:00 · 2873 settled · 153 pending · 3160/3160 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2873 | 0.1976 | 0.9533 | 55.3% | — |
| engine4 | 2873 | 0.1991 | 0.9692 | 54.7% | +0.00152 [+0.00008, +0.00319] |
| synthesis | 2873 | 0.1976 | 0.9533 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2873 | 31.7% | 31.9% | -0.2 ± 0.8 |
| chokoisky | 2873 | 36.0% | 35.5% | +0.5 ± 0.8 |
| frawley | 2828 | 40.1% | 39.3% | +0.8 ± 0.8 |
