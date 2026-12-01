# Live track record

_Updated 2026-12-01T11:23:57+00:00 · 1909 settled · 121 pending · 2127/2127 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1909 | 0.2000 | 0.9546 | 55.4% | — |
| engine4 | 1909 | 0.2023 | 0.9786 | 54.6% | +0.00229 [+0.00011, +0.00483] |
| synthesis | 1909 | 0.2000 | 0.9546 | 55.4% | +0.00000 [+0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1909 | 32.0% | 32.1% | -0.1 ± 1.0 |
| chokoisky | 1909 | 35.9% | 36.1% | -0.1 ± 1.0 |
| frawley | 1875 | 39.8% | 37.7% | +2.0 ± 1.0 |
