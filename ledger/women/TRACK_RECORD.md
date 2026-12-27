# Live track record

_Updated 2026-12-27T12:01:38+00:00 · 193 settled · 10 pending · 214/214 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 193 | 0.1629 | 0.8268 | 63.7% | — |
| engine4 | 193 | 0.1629 | 0.8257 | 64.2% | -0.00005 [-0.00076, +0.00072] |
| synthesis | 193 | 0.1629 | 0.8268 | 63.7% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 193 | 33.2% | 30.3% | +2.8 ± 2.9 |
| chokoisky | 193 | 35.8% | 38.9% | -3.2 ± 3.0 |
| frawley | 189 | 39.7% | 38.3% | +1.4 ± 3.0 |
