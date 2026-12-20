# Live track record

_Updated 2026-12-20T00:20:52+00:00 · 180 settled · 10 pending · 201/201 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 180 | 0.1646 | 0.8364 | 63.9% | — |
| engine4 | 180 | 0.1647 | 0.8360 | 63.9% | +0.00018 [-0.00034, +0.00105] |
| synthesis | 180 | 0.1646 | 0.8364 | 63.9% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 180 | 32.2% | 30.5% | +1.7 ± 3.0 |
| chokoisky | 180 | 36.1% | 39.3% | -3.2 ± 3.1 |
| frawley | 176 | 39.8% | 37.8% | +1.9 ± 3.1 |
