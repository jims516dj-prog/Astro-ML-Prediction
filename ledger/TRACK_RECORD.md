# Live track record

_Updated 2026-12-06T02:07:47+00:00 · 2227 settled · 167 pending · 2509/2509 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2227 | 0.2010 | 0.9591 | 55.3% | — |
| engine4 | 2227 | 0.2030 | 0.9797 | 54.6% | +0.00197 [+0.00009, +0.00420] |
| synthesis | 2227 | 0.2010 | 0.9591 | 55.3% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2227 | 32.4% | 32.5% | -0.2 ± 0.9 |
| chokoisky | 2227 | 36.7% | 36.2% | +0.6 ± 0.9 |
| frawley | 2189 | 40.2% | 38.6% | +1.6 ± 1.0 |
