# Live track record

_Updated 2026-12-08T02:37:46+00:00 · 135 settled · 3 pending · 149/149 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 135 | 0.1688 | 0.8390 | 64.4% | — |
| engine4 | 135 | 0.1690 | 0.8384 | 64.4% | +0.00024 [-0.00042, +0.00132] |
| synthesis | 135 | 0.1688 | 0.8390 | 64.4% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 135 | 31.9% | 31.4% | +0.5 ± 3.5 |
| chokoisky | 135 | 37.0% | 40.7% | -3.7 ± 3.6 |
| frawley | 132 | 35.6% | 33.9% | +1.7 ± 3.5 |
