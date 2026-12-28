# Live track record

_Updated 2026-12-28T00:23:41+00:00 · 3727 settled · 225 pending · 4127/4127 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3727 | 0.1974 | 0.9558 | 54.7% | — |
| engine4 | 3727 | 0.1989 | 0.9780 | 54.3% | +0.00145 [+0.00029, +0.00292] |
| synthesis | 3727 | 0.1974 | 0.9558 | 54.7% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3727 | 30.4% | 30.7% | -0.3 ± 0.7 |
| chokoisky | 3727 | 35.8% | 35.3% | +0.5 ± 0.7 |
| frawley | 3662 | 39.6% | 38.8% | +0.8 ± 0.7 |
