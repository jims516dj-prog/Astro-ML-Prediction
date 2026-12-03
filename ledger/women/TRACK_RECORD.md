# Live track record

_Updated 2026-12-03T13:34:24+00:00 · 122 settled · 2 pending · 134/134 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 122 | 0.1738 | 0.8663 | 63.1% | — |
| engine4 | 122 | 0.1741 | 0.8656 | 63.1% | +0.00027 [-0.00050, +0.00161] |
| synthesis | 122 | 0.1738 | 0.8663 | 63.1% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 122 | 30.3% | 31.1% | -0.8 ± 3.7 |
| chokoisky | 122 | 33.6% | 40.2% | -6.6 ± 3.8 |
| frawley | 119 | 33.6% | 33.3% | +0.4 ± 3.7 |
