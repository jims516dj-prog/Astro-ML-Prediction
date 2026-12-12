# Live track record

_Updated 2026-12-12T20:55:18+00:00 · 2649 settled · 152 pending · 2928/2928 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2649 | 0.1993 | 0.9594 | 55.1% | — |
| engine4 | 2649 | 0.2010 | 0.9766 | 54.5% | +0.00165 [+0.00011, +0.00338] |
| synthesis | 2649 | 0.1993 | 0.9594 | 55.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2649 | 32.6% | 32.7% | -0.1 ± 0.8 |
| chokoisky | 2649 | 36.1% | 35.5% | +0.6 ± 0.9 |
| frawley | 2605 | 40.0% | 39.1% | +0.9 ± 0.9 |
