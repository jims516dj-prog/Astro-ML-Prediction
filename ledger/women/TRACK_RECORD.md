# Live track record

_Updated 2026-12-16T01:18:42+00:00 · 163 settled · 8 pending · 182/182 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 163 | 0.1694 | 0.8650 | 62.0% | — |
| engine4 | 163 | 0.1696 | 0.8645 | 62.0% | +0.00020 [-0.00036, +0.00113] |
| synthesis | 163 | 0.1694 | 0.8650 | 62.0% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 163 | 32.5% | 30.9% | +1.6 ± 3.2 |
| chokoisky | 163 | 36.8% | 40.1% | -3.3 ± 3.3 |
| frawley | 160 | 38.8% | 36.6% | +2.1 ± 3.2 |
