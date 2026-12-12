# Live track record

_Updated 2026-12-12T21:18:31+00:00 · 152 settled · 10 pending · 173/173 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 152 | 0.1674 | 0.8435 | 63.8% | — |
| engine4 | 152 | 0.1676 | 0.8429 | 63.8% | +0.00022 [-0.00036, +0.00126] |
| synthesis | 152 | 0.1674 | 0.8435 | 63.8% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 152 | 33.6% | 31.4% | +2.1 ± 3.3 |
| chokoisky | 152 | 37.5% | 40.5% | -3.0 ± 3.4 |
| frawley | 149 | 38.9% | 36.4% | +2.5 ± 3.3 |
