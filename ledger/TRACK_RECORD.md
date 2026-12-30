# Live track record

_Updated 2026-12-30T13:01:34+00:00 · 3938 settled · 124 pending · 4293/4293 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3938 | 0.1986 | 0.9603 | 54.4% | — |
| engine4 | 3938 | 0.2000 | 0.9858 | 54.0% | +0.00140 [+0.00030, +0.00270] |
| synthesis | 3938 | 0.1986 | 0.9603 | 54.4% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3938 | 30.2% | 30.5% | -0.2 ± 0.7 |
| chokoisky | 3938 | 35.6% | 35.1% | +0.4 ± 0.7 |
| frawley | 3870 | 39.6% | 38.9% | +0.7 ± 0.7 |
