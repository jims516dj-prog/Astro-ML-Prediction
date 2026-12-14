# Live track record

_Updated 2026-12-14T21:02:23+00:00 · 2763 settled · 66 pending · 2956/2956 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2763 | 0.1988 | 0.9583 | 55.0% | — |
| engine4 | 2763 | 0.2004 | 0.9748 | 54.5% | +0.00158 [+0.00011, +0.00351] |
| synthesis | 2763 | 0.1988 | 0.9583 | 55.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2763 | 32.2% | 32.2% | +0.0 ± 0.8 |
| chokoisky | 2763 | 35.9% | 35.5% | +0.5 ± 0.8 |
| frawley | 2718 | 40.1% | 39.2% | +0.9 ± 0.9 |
