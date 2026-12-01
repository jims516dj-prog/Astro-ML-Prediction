# Live track record

_Updated 2026-12-01T11:24:07+00:00 · 110 settled · 12 pending · 132/132 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 110 | 0.1712 | 0.8772 | 63.6% | — |
| engine4 | 110 | 0.1715 | 0.8764 | 63.6% | +0.00030 [-0.00057, +0.00183] |
| synthesis | 110 | 0.1712 | 0.8772 | 63.6% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 110 | 28.2% | 29.3% | -1.2 ± 3.9 |
| chokoisky | 110 | 33.6% | 40.4% | -6.7 ± 4.0 |
| frawley | 107 | 32.7% | 33.9% | -1.2 ± 3.9 |
