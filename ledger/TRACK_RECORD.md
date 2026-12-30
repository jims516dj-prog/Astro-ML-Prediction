# Live track record

_Updated 2026-12-30T22:50:16+00:00 · 4010 settled · 54 pending · 4304/4304 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 4010 | 0.1985 | 0.9614 | 54.3% | — |
| engine4 | 4010 | 0.1999 | 0.9864 | 54.0% | +0.00137 [+0.00029, +0.00267] |
| synthesis | 4010 | 0.1985 | 0.9614 | 54.3% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 4010 | 30.1% | 30.4% | -0.3 ± 0.7 |
| chokoisky | 4010 | 35.6% | 35.1% | +0.5 ± 0.7 |
| frawley | 3940 | 39.6% | 38.9% | +0.7 ± 0.7 |
