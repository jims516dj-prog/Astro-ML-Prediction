# Live track record

_Updated 2026-12-09T19:06:41+00:00 · 2443 settled · 75 pending · 2643/2643 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2443 | 0.1999 | 0.9590 | 55.2% | — |
| engine4 | 2443 | 0.2017 | 0.9777 | 54.5% | +0.00179 [+0.00007, +0.00370] |
| synthesis | 2443 | 0.1999 | 0.9590 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2443 | 32.3% | 32.5% | -0.3 ± 0.9 |
| chokoisky | 2443 | 36.3% | 35.9% | +0.5 ± 0.9 |
| frawley | 2401 | 40.0% | 38.8% | +1.2 ± 0.9 |
