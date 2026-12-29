# Live track record

_Updated 2026-12-29T22:46:45+00:00 · 3933 settled · 85 pending · 4243/4243 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3933 | 0.1984 | 0.9595 | 54.4% | — |
| engine4 | 3933 | 0.1998 | 0.9850 | 54.1% | +0.00140 [+0.00025, +0.00277] |
| synthesis | 3933 | 0.1984 | 0.9595 | 54.4% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3933 | 30.2% | 30.5% | -0.3 ± 0.7 |
| chokoisky | 3933 | 35.6% | 35.1% | +0.4 ± 0.7 |
| frawley | 3865 | 39.6% | 38.9% | +0.7 ± 0.7 |
