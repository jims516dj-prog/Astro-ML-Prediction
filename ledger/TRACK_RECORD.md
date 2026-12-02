# Live track record

_Updated 2026-12-02T09:10:56+00:00 · 1961 settled · 89 pending · 2151/2151 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1961 | 0.2001 | 0.9536 | 55.5% | — |
| engine4 | 1961 | 0.2024 | 0.9769 | 54.7% | +0.00223 [+0.00013, +0.00445] |
| synthesis | 1961 | 0.2001 | 0.9536 | 55.5% | +0.00000 [+0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1961 | 32.7% | 32.7% | -0.0 ± 1.0 |
| chokoisky | 1961 | 36.3% | 36.3% | -0.0 ± 1.0 |
| frawley | 1926 | 39.8% | 38.0% | +1.7 ± 1.0 |
