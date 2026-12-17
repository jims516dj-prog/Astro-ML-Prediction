# Live track record

_Updated 2026-12-17T04:11:34+00:00 · 2842 settled · 74 pending · 3050/3050 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2842 | 0.1983 | 0.9558 | 55.2% | — |
| engine4 | 2842 | 0.1999 | 0.9719 | 54.6% | +0.00154 [+0.00009, +0.00330] |
| synthesis | 2842 | 0.1983 | 0.9558 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2842 | 31.8% | 31.9% | -0.1 ± 0.8 |
| chokoisky | 2842 | 36.0% | 35.5% | +0.6 ± 0.8 |
| frawley | 2797 | 40.1% | 39.3% | +0.8 ± 0.8 |
