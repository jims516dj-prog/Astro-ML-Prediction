# Live track record

_Updated 2026-12-27T03:18:45+00:00 · 3638 settled · 171 pending · 3977/3977 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3638 | 0.1971 | 0.9537 | 54.9% | — |
| engine4 | 3638 | 0.1986 | 0.9764 | 54.5% | +0.00150 [+0.00032, +0.00300] |
| synthesis | 3638 | 0.1971 | 0.9537 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3638 | 30.3% | 30.7% | -0.4 ± 0.7 |
| chokoisky | 3638 | 35.7% | 35.4% | +0.3 ± 0.7 |
| frawley | 3573 | 39.8% | 38.9% | +0.8 ± 0.7 |
