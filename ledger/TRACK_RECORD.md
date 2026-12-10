# Live track record

_Updated 2026-12-10T22:37:28+00:00 · 2511 settled · 41 pending · 2678/2678 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2511 | 0.1998 | 0.9600 | 55.1% | — |
| engine4 | 2511 | 0.2016 | 0.9782 | 54.5% | +0.00174 [+0.00009, +0.00357] |
| synthesis | 2511 | 0.1998 | 0.9600 | 55.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2511 | 32.6% | 32.9% | -0.3 ± 0.9 |
| chokoisky | 2511 | 36.2% | 35.7% | +0.4 ± 0.9 |
| frawley | 2469 | 40.1% | 39.1% | +1.0 ± 0.9 |
