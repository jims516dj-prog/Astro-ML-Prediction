# Live track record

_Updated 2026-12-05T23:19:41+00:00 · 134 settled · 2 pending · 146/146 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 134 | 0.1696 | 0.8425 | 64.2% | — |
| engine4 | 134 | 0.1699 | 0.8419 | 64.2% | +0.00025 [-0.00042, +0.00134] |
| synthesis | 134 | 0.1696 | 0.8425 | 64.2% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 134 | 32.1% | 31.5% | +0.6 ± 3.5 |
| chokoisky | 134 | 37.3% | 40.9% | -3.6 ± 3.6 |
| frawley | 131 | 35.9% | 34.1% | +1.8 ± 3.5 |
