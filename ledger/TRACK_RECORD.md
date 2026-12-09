# Live track record

_Updated 2026-12-09T05:39:48+00:00 · 2441 settled · 74 pending · 2638/2638 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2441 | 0.1999 | 0.9590 | 55.2% | — |
| engine4 | 2441 | 0.2017 | 0.9777 | 54.5% | +0.00179 [+0.00007, +0.00370] |
| synthesis | 2441 | 0.1999 | 0.9590 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2441 | 32.3% | 32.5% | -0.3 ± 0.9 |
| chokoisky | 2441 | 36.4% | 35.9% | +0.5 ± 0.9 |
| frawley | 2399 | 40.0% | 38.8% | +1.2 ± 0.9 |
