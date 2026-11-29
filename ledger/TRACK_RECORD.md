# Live track record

_Updated 2026-11-29T23:16:31+00:00 · 1851 settled · 72 pending · 2014/2014 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1851 | 0.2001 | 0.9527 | 55.5% | — |
| engine4 | 1851 | 0.2023 | 0.9766 | 54.7% | +0.00225 [+0.00017, +0.00466] |
| synthesis | 1851 | 0.2001 | 0.9527 | 55.5% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1851 | 31.9% | 32.0% | -0.1 ± 1.0 |
| chokoisky | 1851 | 35.9% | 36.0% | -0.1 ± 1.0 |
| frawley | 1817 | 39.6% | 37.6% | +2.1 ± 1.0 |
