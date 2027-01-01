# Live track record

_Updated 2027-01-01T18:48:17+00:00 · 199 settled · 8 pending · 227/227 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 199 | 0.1623 | 0.8214 | 64.8% | — |
| engine4 | 199 | 0.1624 | 0.8205 | 65.3% | +0.00006 [-0.00063, +0.00080] |
| synthesis | 199 | 0.1623 | 0.8214 | 64.8% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 199 | 32.2% | 30.1% | +2.1 ± 2.8 |
| chokoisky | 199 | 36.2% | 38.9% | -2.8 ± 2.9 |
| frawley | 195 | 40.0% | 38.4% | +1.6 ± 2.9 |
