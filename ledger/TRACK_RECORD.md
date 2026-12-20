# Live track record

_Updated 2026-12-20T18:01:01+00:00 · 3083 settled · 70 pending · 3294/3294 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3083 | 0.1979 | 0.9559 | 54.9% | — |
| engine4 | 3083 | 0.1993 | 0.9707 | 54.4% | +0.00142 [+0.00009, +0.00311] |
| synthesis | 3083 | 0.1979 | 0.9559 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3083 | 31.4% | 31.7% | -0.2 ± 0.8 |
| chokoisky | 3083 | 36.1% | 35.4% | +0.7 ± 0.8 |
| frawley | 3031 | 40.0% | 39.0% | +0.9 ± 0.8 |
