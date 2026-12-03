# Live track record

_Updated 2026-12-03T05:19:35+00:00 · 2019 settled · 81 pending · 2202/2202 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2019 | 0.2001 | 0.9537 | 55.8% | — |
| engine4 | 2019 | 0.2022 | 0.9763 | 55.0% | +0.00217 [+0.00011, +0.00456] |
| synthesis | 2019 | 0.2001 | 0.9537 | 55.8% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2019 | 32.3% | 32.4% | -0.1 ± 1.0 |
| chokoisky | 2019 | 36.7% | 36.4% | +0.3 ± 1.0 |
| frawley | 1984 | 40.1% | 38.1% | +1.9 ± 1.0 |
