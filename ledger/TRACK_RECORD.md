# Live track record

_Updated 2026-11-30T18:30:45+00:00 · 1869 settled · 107 pending · 2068/2068 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1869 | 0.1999 | 0.9523 | 55.7% | — |
| engine4 | 1869 | 0.2022 | 0.9769 | 54.8% | +0.00236 [+0.00014, +0.00499] |
| synthesis | 1869 | 0.1999 | 0.9523 | 55.7% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1869 | 31.8% | 32.0% | -0.1 ± 1.0 |
| chokoisky | 1869 | 36.0% | 36.1% | -0.0 ± 1.0 |
| frawley | 1835 | 39.8% | 37.6% | +2.2 ± 1.0 |
