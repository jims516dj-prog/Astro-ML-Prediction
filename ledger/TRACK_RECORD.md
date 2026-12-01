# Live track record

_Updated 2026-12-01T07:47:56+00:00 · 1881 settled · 141 pending · 2119/2119 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1881 | 0.1998 | 0.9530 | 55.7% | — |
| engine4 | 1881 | 0.2021 | 0.9774 | 54.8% | +0.00235 [+0.00014, +0.00499] |
| synthesis | 1881 | 0.1998 | 0.9530 | 55.7% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1881 | 31.9% | 32.1% | -0.2 ± 1.0 |
| chokoisky | 1881 | 35.9% | 36.1% | -0.2 ± 1.0 |
| frawley | 1847 | 39.8% | 37.6% | +2.2 ± 1.0 |
