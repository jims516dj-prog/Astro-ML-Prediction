# Live track record

_Updated 2026-12-05T23:19:27+00:00 · 2223 settled · 168 pending · 2506/2506 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2223 | 0.2009 | 0.9588 | 55.3% | — |
| engine4 | 2223 | 0.2029 | 0.9794 | 54.6% | +0.00197 [+0.00016, +0.00409] |
| synthesis | 2223 | 0.2009 | 0.9588 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2223 | 32.3% | 32.5% | -0.2 ± 0.9 |
| chokoisky | 2223 | 36.7% | 36.2% | +0.5 ± 0.9 |
| frawley | 2185 | 40.1% | 38.6% | +1.5 ± 1.0 |
