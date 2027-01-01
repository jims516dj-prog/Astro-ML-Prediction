# Live track record

_Updated 2027-01-01T22:49:21+00:00 · 4141 settled · 193 pending · 4592/4592 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 4141 | 0.1984 | 0.9606 | 54.4% | — |
| engine4 | 4141 | 0.1997 | 0.9848 | 54.1% | +0.00133 [+0.00031, +0.00257] |
| synthesis | 4141 | 0.1984 | 0.9606 | 54.4% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 4141 | 29.8% | 30.3% | -0.4 ± 0.7 |
| chokoisky | 4141 | 35.3% | 35.0% | +0.4 ± 0.7 |
| frawley | 4071 | 39.7% | 39.0% | +0.8 ± 0.7 |
