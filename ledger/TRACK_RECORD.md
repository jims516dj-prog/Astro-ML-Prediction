# Live track record

_Updated 2026-12-13T19:27:47+00:00 · 2733 settled · 76 pending · 2936/2936 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2733 | 0.1994 | 0.9594 | 55.0% | — |
| engine4 | 2733 | 0.2010 | 0.9761 | 54.4% | +0.00160 [+0.00010, +0.00338] |
| synthesis | 2733 | 0.1994 | 0.9594 | 55.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2733 | 32.5% | 32.4% | +0.1 ± 0.8 |
| chokoisky | 2733 | 36.0% | 35.4% | +0.6 ± 0.8 |
| frawley | 2688 | 40.0% | 39.1% | +0.9 ± 0.9 |
