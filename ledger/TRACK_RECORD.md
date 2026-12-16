# Live track record

_Updated 2026-12-16T01:13:28+00:00 · 2817 settled · 62 pending · 3009/3009 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2817 | 0.1987 | 0.9584 | 55.0% | — |
| engine4 | 2817 | 0.2003 | 0.9746 | 54.4% | +0.00155 [+0.00014, +0.00336] |
| synthesis | 2817 | 0.1987 | 0.9584 | 55.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2817 | 31.9% | 32.1% | -0.1 ± 0.8 |
| chokoisky | 2817 | 36.0% | 35.5% | +0.5 ± 0.8 |
| frawley | 2772 | 39.9% | 39.1% | +0.8 ± 0.9 |
