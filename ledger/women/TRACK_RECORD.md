# Live track record

_Updated 2026-12-26T03:45:23+00:00 · 191 settled · 10 pending · 212/212 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 191 | 0.1628 | 0.8282 | 63.9% | — |
| engine4 | 191 | 0.1630 | 0.8275 | 63.9% | +0.00019 [-0.00027, +0.00098] |
| synthesis | 191 | 0.1628 | 0.8282 | 63.9% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 191 | 33.0% | 30.4% | +2.6 ± 2.9 |
| chokoisky | 191 | 35.6% | 38.8% | -3.2 ± 3.0 |
| frawley | 187 | 39.0% | 38.2% | +0.9 ± 3.0 |
