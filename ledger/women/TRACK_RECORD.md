# Live track record

_Updated 2026-12-11T22:08:14+00:00 · 146 settled · 6 pending · 163/163 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 146 | 0.1661 | 0.8293 | 65.1% | — |
| engine4 | 146 | 0.1663 | 0.8288 | 65.1% | +0.00023 [-0.00039, +0.00116] |
| synthesis | 146 | 0.1661 | 0.8293 | 65.1% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 146 | 33.6% | 31.7% | +1.8 ± 3.3 |
| chokoisky | 146 | 37.0% | 40.8% | -3.8 ± 3.4 |
| frawley | 143 | 39.2% | 35.6% | +3.5 ± 3.4 |
