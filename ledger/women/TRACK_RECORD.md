# Live track record

_Updated 2026-12-13T19:28:24+00:00 · 161 settled · 1 pending · 173/173 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 161 | 0.1705 | 0.8661 | 62.1% | — |
| engine4 | 161 | 0.1707 | 0.8656 | 62.1% | +0.00020 [-0.00032, +0.00112] |
| synthesis | 161 | 0.1705 | 0.8661 | 62.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 161 | 32.9% | 31.0% | +1.9 ± 3.2 |
| chokoisky | 161 | 36.6% | 39.8% | -3.2 ± 3.3 |
| frawley | 158 | 38.6% | 36.3% | +2.3 ± 3.3 |
