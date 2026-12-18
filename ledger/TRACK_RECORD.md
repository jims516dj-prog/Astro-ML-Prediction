# Live track record

_Updated 2026-12-18T11:26:07+00:00 · 2874 settled · 154 pending · 3162/3162 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2874 | 0.1976 | 0.9532 | 55.3% | — |
| engine4 | 2874 | 0.1991 | 0.9691 | 54.7% | +0.00152 [+0.00010, +0.00312] |
| synthesis | 2874 | 0.1976 | 0.9532 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2874 | 31.7% | 31.9% | -0.2 ± 0.8 |
| chokoisky | 2874 | 36.0% | 35.5% | +0.5 ± 0.8 |
| frawley | 2829 | 40.1% | 39.3% | +0.8 ± 0.8 |
