# Live track record

_Updated 2026-12-20T16:14:04+00:00 · 3073 settled · 80 pending · 3294/3294 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3073 | 0.1982 | 0.9567 | 54.8% | — |
| engine4 | 3073 | 0.1996 | 0.9716 | 54.3% | +0.00142 [+0.00009, +0.00312] |
| synthesis | 3073 | 0.1982 | 0.9567 | 54.8% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3073 | 31.5% | 31.7% | -0.2 ± 0.8 |
| chokoisky | 3073 | 36.1% | 35.5% | +0.7 ± 0.8 |
| frawley | 3021 | 40.0% | 39.0% | +0.9 ± 0.8 |
