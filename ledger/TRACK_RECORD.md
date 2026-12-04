# Live track record

_Updated 2026-12-04T19:47:24+00:00 · 2060 settled · 289 pending · 2457/2457 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2060 | 0.1995 | 0.9512 | 55.9% | — |
| engine4 | 2060 | 0.2016 | 0.9733 | 55.1% | +0.00212 [+0.00012, +0.00446] |
| synthesis | 2060 | 0.1995 | 0.9512 | 55.9% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2060 | 32.0% | 32.2% | -0.2 ± 1.0 |
| chokoisky | 2060 | 36.8% | 36.3% | +0.4 ± 1.0 |
| frawley | 2025 | 39.9% | 38.1% | +1.8 ± 1.0 |
