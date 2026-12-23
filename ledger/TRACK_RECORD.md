# Live track record

_Updated 2026-12-23T12:32:04+00:00 · 3212 settled · 101 pending · 3467/3467 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3212 | 0.1975 | 0.9544 | 54.8% | — |
| engine4 | 3212 | 0.1989 | 0.9697 | 54.3% | +0.00140 [+0.00012, +0.00306] |
| synthesis | 3212 | 0.1975 | 0.9544 | 54.8% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3212 | 31.3% | 31.4% | -0.2 ± 0.8 |
| chokoisky | 3212 | 35.8% | 35.4% | +0.4 ± 0.8 |
| frawley | 3154 | 39.7% | 39.0% | +0.7 ± 0.8 |
