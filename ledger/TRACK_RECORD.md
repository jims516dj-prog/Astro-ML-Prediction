# Live track record

_Updated 2026-12-29T01:14:46+00:00 · 3832 settled · 187 pending · 4205/4205 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3832 | 0.1980 | 0.9577 | 54.6% | — |
| engine4 | 3832 | 0.1994 | 0.9793 | 54.2% | +0.00142 [+0.00030, +0.00294] |
| synthesis | 3832 | 0.1980 | 0.9577 | 54.6% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3832 | 30.3% | 30.6% | -0.4 ± 0.7 |
| chokoisky | 3832 | 35.7% | 35.3% | +0.4 ± 0.7 |
| frawley | 3766 | 39.5% | 38.7% | +0.8 ± 0.7 |
