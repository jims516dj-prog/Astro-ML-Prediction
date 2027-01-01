# Live track record

_Updated 2027-01-01T13:50:38+00:00 · 198 settled · 9 pending · 227/227 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 198 | 0.1625 | 0.8225 | 64.6% | — |
| engine4 | 198 | 0.1626 | 0.8217 | 65.2% | +0.00007 [-0.00063, +0.00080] |
| synthesis | 198 | 0.1625 | 0.8225 | 64.6% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 198 | 32.3% | 30.1% | +2.2 ± 2.8 |
| chokoisky | 198 | 36.4% | 39.0% | -2.7 ± 2.9 |
| frawley | 194 | 39.7% | 38.3% | +1.3 ± 2.9 |
