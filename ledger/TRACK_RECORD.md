# Live track record

_Updated 2026-12-23T03:29:17+00:00 · 3206 settled · 83 pending · 3443/3443 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3206 | 0.1974 | 0.9543 | 54.8% | — |
| engine4 | 3206 | 0.1988 | 0.9697 | 54.3% | +0.00139 [+0.00010, +0.00301] |
| synthesis | 3206 | 0.1974 | 0.9543 | 54.8% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3206 | 31.3% | 31.4% | -0.2 ± 0.8 |
| chokoisky | 3206 | 35.9% | 35.4% | +0.5 ± 0.8 |
| frawley | 3148 | 39.7% | 39.0% | +0.8 ± 0.8 |
