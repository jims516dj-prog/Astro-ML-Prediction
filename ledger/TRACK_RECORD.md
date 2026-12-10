# Live track record

_Updated 2026-12-10T04:38:38+00:00 · 2470 settled · 77 pending · 2673/2673 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2470 | 0.2002 | 0.9608 | 55.1% | — |
| engine4 | 2470 | 0.2020 | 0.9793 | 54.4% | +0.00177 [+0.00009, +0.00362] |
| synthesis | 2470 | 0.2002 | 0.9608 | 55.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2470 | 32.3% | 32.7% | -0.3 ± 0.9 |
| chokoisky | 2470 | 36.2% | 35.8% | +0.4 ± 0.9 |
| frawley | 2428 | 40.1% | 38.9% | +1.1 ± 0.9 |
