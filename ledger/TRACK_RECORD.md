# Live track record

_Updated 2026-12-19T00:37:42+00:00 · 2909 settled · 233 pending · 3279/3279 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2909 | 0.1976 | 0.9533 | 55.3% | — |
| engine4 | 2909 | 0.1991 | 0.9690 | 54.7% | +0.00150 [+0.00010, +0.00308] |
| synthesis | 2909 | 0.1976 | 0.9533 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2909 | 31.6% | 31.8% | -0.2 ± 0.8 |
| chokoisky | 2909 | 36.1% | 35.4% | +0.6 ± 0.8 |
| frawley | 2863 | 40.1% | 39.2% | +0.9 ± 0.8 |
