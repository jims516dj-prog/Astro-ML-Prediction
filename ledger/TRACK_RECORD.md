# Live track record

_Updated 2026-11-28T22:54:38+00:00 · 1720 settled · 195 pending · 2006/2006 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1720 | 0.2002 | 0.9514 | 55.7% | — |
| engine4 | 1720 | 0.2019 | 0.9617 | 54.9% | +0.00174 [+0.00003, +0.00452] |
| synthesis | 1720 | 0.2002 | 0.9514 | 55.7% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1720 | 32.0% | 32.1% | -0.1 ± 1.0 |
| chokoisky | 1720 | 35.7% | 36.1% | -0.4 ± 1.1 |
| frawley | 1689 | 39.0% | 37.2% | +1.8 ± 1.1 |
