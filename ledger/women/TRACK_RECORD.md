# Live track record

_Updated 2026-12-19T00:37:54+00:00 · 171 settled · 16 pending · 198/198 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 171 | 0.1668 | 0.8514 | 62.6% | — |
| engine4 | 171 | 0.1670 | 0.8509 | 62.6% | +0.00019 [-0.00035, +0.00106] |
| synthesis | 171 | 0.1668 | 0.8514 | 62.6% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 171 | 31.6% | 30.0% | +1.5 ± 3.1 |
| chokoisky | 171 | 35.7% | 38.9% | -3.2 ± 3.2 |
| frawley | 167 | 40.1% | 38.1% | +2.1 ± 3.2 |
