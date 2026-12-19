# Live track record

_Updated 2026-12-19T15:58:18+00:00 · 178 settled · 9 pending · 198/198 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 178 | 0.1661 | 0.8436 | 63.5% | — |
| engine4 | 178 | 0.1663 | 0.8431 | 63.5% | +0.00018 [-0.00034, +0.00105] |
| synthesis | 178 | 0.1661 | 0.8436 | 63.5% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 178 | 32.0% | 30.3% | +1.7 ± 3.0 |
| chokoisky | 178 | 35.4% | 38.8% | -3.4 ± 3.1 |
| frawley | 174 | 40.2% | 38.2% | +2.0 ± 3.1 |
