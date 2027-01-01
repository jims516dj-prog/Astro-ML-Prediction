# Live track record

_Updated 2027-01-01T06:44:32+00:00 · 197 settled · 10 pending · 227/227 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 197 | 0.1630 | 0.8245 | 64.5% | — |
| engine4 | 197 | 0.1630 | 0.8237 | 65.0% | +0.00007 [-0.00060, +0.00093] |
| synthesis | 197 | 0.1630 | 0.8245 | 64.5% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 197 | 32.5% | 30.2% | +2.3 ± 2.8 |
| chokoisky | 197 | 36.0% | 38.9% | -2.9 ± 2.9 |
| frawley | 193 | 39.4% | 38.2% | +1.2 ± 2.9 |
