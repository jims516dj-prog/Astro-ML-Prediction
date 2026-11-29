# Live track record

_Updated 2026-11-29T14:22:05+00:00 · 1763 settled · 158 pending · 2012/2012 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 1763 | 0.2006 | 0.9527 | 55.5% | — |
| engine4 | 1763 | 0.2019 | 0.9618 | 54.7% | +0.00132 [-0.00013, +0.00334] |
| synthesis | 1763 | 0.2006 | 0.9527 | 55.5% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 1763 | 32.2% | 32.1% | +0.1 ± 1.0 |
| chokoisky | 1763 | 35.8% | 36.1% | -0.3 ± 1.1 |
| frawley | 1731 | 39.2% | 37.3% | +1.9 ± 1.1 |
