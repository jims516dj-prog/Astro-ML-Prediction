# Live track record

_Updated 2026-12-17T21:22:42+00:00 · 2849 settled · 75 pending · 3058/3058 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2849 | 0.1981 | 0.9553 | 55.2% | — |
| engine4 | 2849 | 0.1996 | 0.9713 | 54.6% | +0.00154 [+0.00008, +0.00321] |
| synthesis | 2849 | 0.1981 | 0.9553 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2849 | 31.7% | 31.9% | -0.2 ± 0.8 |
| chokoisky | 2849 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 2804 | 40.0% | 39.3% | +0.8 ± 0.8 |
