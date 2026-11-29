# Live track record

_Updated 2026-11-29T14:22:46+00:00 · 105 settled · 2 pending · 117/117 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 105 | 0.1669 | 0.8639 | 64.8% | — |
| engine4 | 105 | 0.1673 | 0.8644 | 64.8% | +0.00042 [-0.00027, +0.00186] |
| synthesis | 105 | 0.1669 | 0.8639 | 64.8% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 105 | 27.6% | 29.6% | -2.0 ± 3.9 |
| chokoisky | 105 | 33.3% | 40.1% | -6.8 ± 4.1 |
| frawley | 102 | 32.4% | 34.6% | -2.2 ± 4.0 |
