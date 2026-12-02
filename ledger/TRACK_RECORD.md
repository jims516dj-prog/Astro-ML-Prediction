# Live track record

_Updated 2026-12-02T16:06:19+00:00 · 1965 settled · 96 pending · 2163/2163 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1965 | 0.2001 | 0.9542 | 55.5% | — |
| engine4 | 1965 | 0.2024 | 0.9775 | 54.7% | +0.00223 [+0.00013, +0.00444] |
| synthesis | 1965 | 0.2001 | 0.9542 | 55.5% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1965 | 32.7% | 32.7% | -0.1 ± 1.0 |
| chokoisky | 1965 | 36.2% | 36.3% | -0.1 ± 1.0 |
| frawley | 1930 | 39.7% | 38.0% | +1.7 ± 1.0 |
