# Live track record

_Updated 2026-11-30T17:03:27+00:00 · 1868 settled · 105 pending · 2065/2065 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1868 | 0.1999 | 0.9524 | 55.7% | — |
| engine4 | 1868 | 0.2022 | 0.9770 | 54.8% | +0.00236 [+0.00014, +0.00499] |
| synthesis | 1868 | 0.1999 | 0.9524 | 55.7% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1868 | 31.8% | 31.9% | -0.1 ± 1.0 |
| chokoisky | 1868 | 36.0% | 36.1% | -0.0 ± 1.0 |
| frawley | 1834 | 39.8% | 37.6% | +2.2 ± 1.0 |
