# Live track record

_Updated 2026-12-20T20:38:26+00:00 · 190 settled · 0 pending · 201/201 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 190 | 0.1624 | 0.8236 | 64.2% | — |
| engine4 | 190 | 0.1626 | 0.8232 | 64.2% | +0.00017 [-0.00029, +0.00094] |
| synthesis | 190 | 0.1624 | 0.8236 | 64.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 190 | 32.6% | 30.4% | +2.2 ± 2.9 |
| chokoisky | 190 | 35.8% | 39.0% | -3.2 ± 3.0 |
| frawley | 186 | 39.2% | 38.3% | +0.9 ± 3.0 |
