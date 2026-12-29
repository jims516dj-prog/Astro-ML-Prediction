# Live track record

_Updated 2026-12-29T13:43:23+00:00 · 3840 settled · 192 pending · 4237/4237 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3840 | 0.1981 | 0.9579 | 54.6% | — |
| engine4 | 3840 | 0.1995 | 0.9795 | 54.2% | +0.00141 [+0.00024, +0.00279] |
| synthesis | 3840 | 0.1981 | 0.9579 | 54.6% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3840 | 30.2% | 30.6% | -0.4 ± 0.7 |
| chokoisky | 3840 | 35.7% | 35.2% | +0.5 ± 0.7 |
| frawley | 3774 | 39.5% | 38.7% | +0.8 ± 0.7 |
