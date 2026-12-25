# Live track record

_Updated 2026-12-25T02:43:06+00:00 · 3331 settled · 250 pending · 3737/3737 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3331 | 0.1973 | 0.9532 | 55.0% | — |
| engine4 | 3331 | 0.1989 | 0.9736 | 54.5% | +0.00159 [+0.00028, +0.00314] |
| synthesis | 3331 | 0.1973 | 0.9532 | 55.0% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3331 | 31.2% | 31.5% | -0.2 ± 0.7 |
| chokoisky | 3331 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 3272 | 39.8% | 38.9% | +0.9 ± 0.8 |
