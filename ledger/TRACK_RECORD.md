# Live track record

_Updated 2026-12-15T21:57:03+00:00 · 2815 settled · 42 pending · 2987/2987 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2815 | 0.1989 | 0.9590 | 54.9% | — |
| engine4 | 2815 | 0.2004 | 0.9753 | 54.4% | +0.00155 [+0.00014, +0.00336] |
| synthesis | 2815 | 0.1989 | 0.9590 | 54.9% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2815 | 32.0% | 32.1% | -0.1 ± 0.8 |
| chokoisky | 2815 | 36.0% | 35.5% | +0.5 ± 0.8 |
| frawley | 2770 | 39.9% | 39.1% | +0.8 ± 0.9 |
