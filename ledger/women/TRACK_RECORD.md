# Live track record

_Updated 2026-11-30T17:04:55+00:00 · 108 settled · 11 pending · 129/129 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 108 | 0.1734 | 0.8867 | 63.0% | — |
| engine4 | 108 | 0.1737 | 0.8859 | 63.0% | +0.00030 [-0.00059, +0.00188] |
| synthesis | 108 | 0.1734 | 0.8867 | 63.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 108 | 28.7% | 29.6% | -0.9 ± 3.9 |
| chokoisky | 108 | 33.3% | 40.4% | -7.1 ± 4.0 |
| frawley | 105 | 33.3% | 34.2% | -0.9 ± 4.0 |
