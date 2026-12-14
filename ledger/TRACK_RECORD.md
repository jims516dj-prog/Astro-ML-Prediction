# Live track record

_Updated 2026-12-14T22:50:03+00:00 · 2780 settled · 48 pending · 2956/2956 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2780 | 0.1989 | 0.9591 | 55.0% | — |
| engine4 | 2780 | 0.2005 | 0.9755 | 54.4% | +0.00157 [+0.00011, +0.00351] |
| synthesis | 2780 | 0.1989 | 0.9591 | 55.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2780 | 32.1% | 32.2% | -0.1 ± 0.8 |
| chokoisky | 2780 | 35.9% | 35.5% | +0.5 ± 0.8 |
| frawley | 2735 | 40.0% | 39.2% | +0.8 ± 0.9 |
