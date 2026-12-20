# Live track record

_Updated 2026-12-20T16:14:14+00:00 · 188 settled · 2 pending · 201/201 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 188 | 0.1627 | 0.8267 | 64.4% | — |
| engine4 | 188 | 0.1629 | 0.8263 | 64.4% | +0.00018 [-0.00030, +0.00095] |
| synthesis | 188 | 0.1627 | 0.8267 | 64.4% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 188 | 32.4% | 30.6% | +1.9 ± 2.9 |
| chokoisky | 188 | 35.6% | 39.2% | -3.5 ± 3.0 |
| frawley | 184 | 39.7% | 38.5% | +1.2 ± 3.0 |
