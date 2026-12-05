# Live track record

_Updated 2026-12-05T14:31:32+00:00 · 2105 settled · 279 pending · 2494/2494 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2105 | 0.1996 | 0.9517 | 55.9% | — |
| engine4 | 2105 | 0.2016 | 0.9734 | 55.1% | +0.00208 [+0.00017, +0.00429] |
| synthesis | 2105 | 0.1996 | 0.9517 | 55.9% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2105 | 32.3% | 32.4% | -0.2 ± 0.9 |
| chokoisky | 2105 | 37.1% | 36.3% | +0.8 ± 1.0 |
| frawley | 2068 | 40.0% | 38.2% | +1.8 ± 1.0 |
