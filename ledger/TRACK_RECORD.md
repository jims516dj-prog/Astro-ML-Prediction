# Live track record

_Updated 2026-12-31T13:20:10+00:00 · 4016 settled · 123 pending · 4384/4384 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 4016 | 0.1984 | 0.9612 | 54.3% | — |
| engine4 | 4016 | 0.1998 | 0.9862 | 54.0% | +0.00137 [+0.00027, +0.00268] |
| synthesis | 4016 | 0.1984 | 0.9612 | 54.3% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 4016 | 30.1% | 30.4% | -0.3 ± 0.7 |
| chokoisky | 4016 | 35.6% | 35.1% | +0.5 ± 0.7 |
| frawley | 3946 | 39.5% | 38.9% | +0.7 ± 0.7 |
