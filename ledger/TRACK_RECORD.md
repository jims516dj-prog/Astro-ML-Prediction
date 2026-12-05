# Live track record

_Updated 2026-12-05T16:38:08+00:00 · 2134 settled · 256 pending · 2500/2500 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2134 | 0.2003 | 0.9540 | 55.8% | — |
| engine4 | 2134 | 0.2023 | 0.9755 | 55.0% | +0.00205 [+0.00017, +0.00424] |
| synthesis | 2134 | 0.2003 | 0.9540 | 55.8% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2134 | 32.5% | 32.5% | +0.0 ± 0.9 |
| chokoisky | 2134 | 36.9% | 36.3% | +0.6 ± 1.0 |
| frawley | 2097 | 40.2% | 38.3% | +1.8 ± 1.0 |
