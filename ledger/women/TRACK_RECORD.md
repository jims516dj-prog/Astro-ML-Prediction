# Live track record

_Updated 2026-12-19T10:51:46+00:00 · 174 settled · 13 pending · 198/198 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 174 | 0.1680 | 0.8524 | 62.6% | — |
| engine4 | 174 | 0.1682 | 0.8519 | 62.6% | +0.00019 [-0.00035, +0.00110] |
| synthesis | 174 | 0.1680 | 0.8524 | 62.6% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 174 | 31.6% | 30.0% | +1.6 ± 3.0 |
| chokoisky | 174 | 35.1% | 38.8% | -3.7 ± 3.1 |
| frawley | 170 | 40.0% | 38.1% | +1.9 ± 3.1 |
