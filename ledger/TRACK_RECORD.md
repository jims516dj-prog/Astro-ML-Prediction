# Live track record

_Updated 2026-12-25T22:01:33+00:00 · 3403 settled · 215 pending · 3779/3779 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3403 | 0.1963 | 0.9504 | 55.1% | — |
| engine4 | 3403 | 0.1978 | 0.9701 | 54.7% | +0.00152 [+0.00020, +0.00314] |
| synthesis | 3403 | 0.1963 | 0.9504 | 55.1% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3403 | 30.9% | 31.2% | -0.4 ± 0.7 |
| chokoisky | 3403 | 35.9% | 35.5% | +0.4 ± 0.8 |
| frawley | 3341 | 40.0% | 39.1% | +0.9 ± 0.8 |
