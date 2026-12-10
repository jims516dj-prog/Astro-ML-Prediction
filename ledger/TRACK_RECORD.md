# Live track record

_Updated 2026-12-10T21:00:14+00:00 · 2493 settled · 59 pending · 2678/2678 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2493 | 0.1998 | 0.9600 | 55.2% | — |
| engine4 | 2493 | 0.2015 | 0.9783 | 54.5% | +0.00176 [+0.00009, +0.00359] |
| synthesis | 2493 | 0.1998 | 0.9600 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2493 | 32.5% | 32.7% | -0.2 ± 0.9 |
| chokoisky | 2493 | 36.1% | 35.7% | +0.3 ± 0.9 |
| frawley | 2451 | 40.0% | 39.0% | +1.1 ± 0.9 |
