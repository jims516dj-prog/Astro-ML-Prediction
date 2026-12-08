# Live track record

_Updated 2026-12-08T22:31:49+00:00 · 2438 settled · 37 pending · 2598/2598 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2438 | 0.1997 | 0.9584 | 55.3% | — |
| engine4 | 2438 | 0.2015 | 0.9771 | 54.6% | +0.00180 [+0.00006, +0.00374] |
| synthesis | 2438 | 0.1997 | 0.9584 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2438 | 32.2% | 32.6% | -0.3 ± 0.9 |
| chokoisky | 2438 | 36.4% | 35.9% | +0.5 ± 0.9 |
| frawley | 2396 | 40.1% | 38.8% | +1.2 ± 0.9 |
