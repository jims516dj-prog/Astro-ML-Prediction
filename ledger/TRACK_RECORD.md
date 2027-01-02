# Live track record

_Updated 2027-01-02T12:25:13+00:00 · 4158 settled · 254 pending · 4670/4670 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 4158 | 0.1985 | 0.9614 | 54.3% | — |
| engine4 | 4158 | 0.1999 | 0.9856 | 54.0% | +0.00132 [+0.00025, +0.00259] |
| synthesis | 4158 | 0.1985 | 0.9614 | 54.3% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 4158 | 29.8% | 30.3% | -0.4 ± 0.7 |
| chokoisky | 4158 | 35.2% | 35.0% | +0.3 ± 0.7 |
| frawley | 4087 | 39.7% | 39.0% | +0.7 ± 0.7 |
