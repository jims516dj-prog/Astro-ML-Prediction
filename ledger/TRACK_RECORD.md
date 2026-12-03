# Live track record

_Updated 2026-12-03T13:34:15+00:00 · 2024 settled · 79 pending · 2206/2206 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2024 | 0.1999 | 0.9526 | 55.8% | — |
| engine4 | 2024 | 0.2020 | 0.9752 | 55.0% | +0.00216 [+0.00011, +0.00455] |
| synthesis | 2024 | 0.1999 | 0.9526 | 55.8% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2024 | 32.3% | 32.4% | -0.1 ± 1.0 |
| chokoisky | 2024 | 36.7% | 36.4% | +0.3 ± 1.0 |
| frawley | 1989 | 40.1% | 38.1% | +2.0 ± 1.0 |
