# Live track record

_Updated 2026-12-22T08:38:26+00:00 · 3141 settled · 103 pending · 3393/3393 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3141 | 0.1975 | 0.9548 | 54.9% | — |
| engine4 | 3141 | 0.1989 | 0.9693 | 54.4% | +0.00139 [+0.00008, +0.00306] |
| synthesis | 3141 | 0.1975 | 0.9548 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3141 | 31.2% | 31.6% | -0.4 ± 0.8 |
| chokoisky | 3141 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 3086 | 39.7% | 38.9% | +0.8 ± 0.8 |
