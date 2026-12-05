# Live track record

_Updated 2026-12-05T16:38:22+00:00 · 125 settled · 11 pending · 146/146 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 125 | 0.1728 | 0.8581 | 63.2% | — |
| engine4 | 125 | 0.1730 | 0.8574 | 63.2% | +0.00026 [-0.00045, +0.00150] |
| synthesis | 125 | 0.1728 | 0.8581 | 63.2% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 125 | 31.2% | 31.4% | -0.2 ± 3.6 |
| chokoisky | 125 | 34.4% | 40.1% | -5.7 ± 3.7 |
| frawley | 122 | 34.4% | 33.5% | +0.9 ± 3.6 |
