# Live track record

_Updated 2026-12-05T14:32:18+00:00 · 124 settled · 12 pending · 146/146 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 124 | 0.1713 | 0.8547 | 63.7% | — |
| engine4 | 124 | 0.1716 | 0.8540 | 63.7% | +0.00027 [-0.00057, +0.00145] |
| synthesis | 124 | 0.1713 | 0.8547 | 63.7% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 124 | 30.6% | 31.5% | -0.8 ± 3.6 |
| chokoisky | 124 | 33.9% | 40.2% | -6.3 ± 3.8 |
| frawley | 121 | 33.9% | 33.6% | +0.3 ± 3.7 |
