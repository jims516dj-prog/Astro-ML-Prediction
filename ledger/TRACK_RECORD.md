# Live track record

_Updated 2026-12-20T10:56:19+00:00 · 3043 settled · 109 pending · 3293/3293 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3043 | 0.1981 | 0.9567 | 54.8% | — |
| engine4 | 3043 | 0.1995 | 0.9717 | 54.3% | +0.00144 [+0.00009, +0.00312] |
| synthesis | 3043 | 0.1981 | 0.9567 | 54.8% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3043 | 31.6% | 31.8% | -0.1 ± 0.8 |
| chokoisky | 3043 | 36.2% | 35.5% | +0.7 ± 0.8 |
| frawley | 2992 | 39.9% | 39.0% | +0.9 ± 0.8 |
