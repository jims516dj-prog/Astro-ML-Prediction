# Live track record

_Updated 2026-11-29T23:16:40+00:00 · 106 settled · 3 pending · 119/119 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 106 | 0.1666 | 0.8680 | 64.2% | — |
| engine4 | 106 | 0.1670 | 0.8682 | 64.2% | +0.00038 [-0.00037, +0.00185] |
| synthesis | 106 | 0.1666 | 0.8680 | 64.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 106 | 27.4% | 29.8% | -2.4 ± 3.9 |
| chokoisky | 106 | 33.0% | 40.1% | -7.1 ± 4.1 |
| frawley | 103 | 32.0% | 34.5% | -2.5 ± 4.0 |
