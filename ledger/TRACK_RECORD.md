# Live track record

_Updated 2026-12-02T00:58:27+00:00 · 1958 settled · 86 pending · 2145/2145 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1958 | 0.1998 | 0.9530 | 55.6% | — |
| engine4 | 1958 | 0.2021 | 0.9763 | 54.7% | +0.00224 [+0.00010, +0.00476] |
| synthesis | 1958 | 0.1998 | 0.9530 | 55.6% | +0.00000 [+0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1958 | 32.7% | 32.7% | +0.0 ± 1.0 |
| chokoisky | 1958 | 36.3% | 36.3% | -0.0 ± 1.0 |
| frawley | 1923 | 39.8% | 38.0% | +1.8 ± 1.0 |
