# Live track record

_Updated 2026-12-31T03:55:51+00:00 · 196 settled · 4 pending · 219/219 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 196 | 0.1631 | 0.8256 | 64.3% | — |
| engine4 | 196 | 0.1632 | 0.8247 | 64.8% | +0.00007 [-0.00066, +0.00090] |
| synthesis | 196 | 0.1631 | 0.8256 | 64.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 196 | 32.7% | 30.2% | +2.4 ± 2.8 |
| chokoisky | 196 | 36.2% | 39.0% | -2.8 ± 2.9 |
| frawley | 192 | 39.6% | 38.3% | +1.3 ± 2.9 |
