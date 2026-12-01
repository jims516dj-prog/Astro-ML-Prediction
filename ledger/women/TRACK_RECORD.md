# Live track record

_Updated 2026-12-01T05:23:29+00:00 · 109 settled · 13 pending · 132/132 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 109 | 0.1725 | 0.8828 | 63.3% | — |
| engine4 | 109 | 0.1728 | 0.8821 | 63.3% | +0.00030 [-0.00058, +0.00188] |
| synthesis | 109 | 0.1725 | 0.8828 | 63.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 109 | 28.4% | 29.5% | -1.1 ± 3.9 |
| chokoisky | 109 | 33.9% | 40.6% | -6.7 ± 4.0 |
| frawley | 106 | 33.0% | 34.1% | -1.1 ± 4.0 |
