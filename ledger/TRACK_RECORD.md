# Live track record

_Updated 2026-12-24T01:16:00+00:00 · 3276 settled · 83 pending · 3515/3515 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3276 | 0.1975 | 0.9544 | 54.9% | — |
| engine4 | 3276 | 0.1989 | 0.9710 | 54.3% | +0.00142 [+0.00015, +0.00305] |
| synthesis | 3276 | 0.1975 | 0.9544 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3276 | 31.1% | 31.5% | -0.4 ± 0.8 |
| chokoisky | 3276 | 36.0% | 35.5% | +0.5 ± 0.8 |
| frawley | 3217 | 39.6% | 38.9% | +0.7 ± 0.8 |
