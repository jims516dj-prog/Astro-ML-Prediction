# Live track record

_Updated 2027-01-02T12:25:47+00:00 · 202 settled · 6 pending · 228/228 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 202 | 0.1631 | 0.8257 | 64.9% | — |
| engine4 | 202 | 0.1632 | 0.8249 | 65.3% | +0.00006 [-0.00068, +0.00085] |
| synthesis | 202 | 0.1631 | 0.8257 | 64.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 202 | 31.7% | 30.1% | +1.6 ± 2.8 |
| chokoisky | 202 | 36.6% | 39.0% | -2.3 ± 2.9 |
| frawley | 198 | 39.9% | 38.4% | +1.5 ± 2.9 |
