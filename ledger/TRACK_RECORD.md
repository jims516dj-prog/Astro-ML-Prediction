# Live track record

_Updated 2026-12-13T20:00:59+00:00 · 2738 settled · 71 pending · 2936/2936 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2738 | 0.1993 | 0.9588 | 55.0% | — |
| engine4 | 2738 | 0.2009 | 0.9755 | 54.5% | +0.00160 [+0.00010, +0.00337] |
| synthesis | 2738 | 0.1993 | 0.9588 | 55.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2738 | 32.4% | 32.4% | +0.0 ± 0.8 |
| chokoisky | 2738 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 2693 | 40.0% | 39.1% | +0.9 ± 0.9 |
