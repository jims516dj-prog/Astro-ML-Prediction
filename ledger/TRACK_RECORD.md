# Live track record

_Updated 2026-12-28T14:33:00+00:00 · 3741 settled · 229 pending · 4152/4152 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3741 | 0.1973 | 0.9554 | 54.7% | — |
| engine4 | 3741 | 0.1987 | 0.9774 | 54.3% | +0.00144 [+0.00028, +0.00295] |
| synthesis | 3741 | 0.1973 | 0.9554 | 54.7% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3741 | 30.4% | 30.7% | -0.3 ± 0.7 |
| chokoisky | 3741 | 35.7% | 35.3% | +0.4 ± 0.7 |
| frawley | 3676 | 39.7% | 38.9% | +0.9 ± 0.7 |
