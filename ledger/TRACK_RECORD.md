# Live track record

_Updated 2026-12-15T05:03:35+00:00 · 2781 settled · 58 pending · 2968/2968 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2781 | 0.1990 | 0.9592 | 54.9% | — |
| engine4 | 2781 | 0.2006 | 0.9757 | 54.4% | +0.00157 [+0.00011, +0.00351] |
| synthesis | 2781 | 0.1990 | 0.9592 | 54.9% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2781 | 32.1% | 32.2% | -0.0 ± 0.8 |
| chokoisky | 2781 | 35.9% | 35.5% | +0.5 ± 0.8 |
| frawley | 2736 | 40.0% | 39.2% | +0.8 ± 0.9 |
