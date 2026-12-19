# Live track record

_Updated 2026-12-19T10:51:37+00:00 · 2923 settled · 223 pending · 3283/3283 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2923 | 0.1977 | 0.9537 | 55.3% | — |
| engine4 | 2923 | 0.1992 | 0.9693 | 54.7% | +0.00150 [+0.00007, +0.00325] |
| synthesis | 2923 | 0.1977 | 0.9537 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2923 | 31.5% | 31.7% | -0.2 ± 0.8 |
| chokoisky | 2923 | 36.1% | 35.5% | +0.6 ± 0.8 |
| frawley | 2876 | 40.1% | 39.2% | +0.9 ± 0.8 |
