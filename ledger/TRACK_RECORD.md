# Live track record

_Updated 2026-12-07T17:12:15+00:00 · 2341 settled · 111 pending · 2568/2568 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2341 | 0.2001 | 0.9591 | 55.2% | — |
| engine4 | 2341 | 0.2020 | 0.9786 | 54.5% | +0.00187 [+0.00012, +0.00401] |
| synthesis | 2341 | 0.2001 | 0.9591 | 55.2% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2341 | 32.6% | 32.8% | -0.2 ± 0.9 |
| chokoisky | 2341 | 36.5% | 36.0% | +0.5 ± 0.9 |
| frawley | 2302 | 40.1% | 38.6% | +1.5 ± 0.9 |
