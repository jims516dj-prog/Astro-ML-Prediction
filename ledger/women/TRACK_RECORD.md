# Live track record

_Updated 2026-12-14T03:57:19+00:00 · 162 settled · 0 pending · 173/173 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 162 | 0.1703 | 0.8689 | 61.7% | — |
| engine4 | 162 | 0.1705 | 0.8683 | 61.7% | +0.00020 [-0.00032, +0.00111] |
| synthesis | 162 | 0.1703 | 0.8689 | 61.7% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 162 | 32.7% | 31.0% | +1.7 ± 3.2 |
| chokoisky | 162 | 36.4% | 39.9% | -3.4 ± 3.3 |
| frawley | 159 | 38.4% | 36.3% | +2.0 ± 3.3 |
