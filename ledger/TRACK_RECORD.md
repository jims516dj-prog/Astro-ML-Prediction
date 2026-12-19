# Live track record

_Updated 2026-12-19T15:58:07+00:00 · 2951 settled · 194 pending · 3283/3283 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2951 | 0.1979 | 0.9551 | 55.1% | — |
| engine4 | 2951 | 0.1994 | 0.9706 | 54.6% | +0.00148 [+0.00007, +0.00321] |
| synthesis | 2951 | 0.1979 | 0.9551 | 55.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2951 | 31.7% | 31.8% | -0.2 ± 0.8 |
| chokoisky | 2951 | 36.0% | 35.4% | +0.6 ± 0.8 |
| frawley | 2904 | 40.1% | 39.2% | +0.9 ± 0.8 |
