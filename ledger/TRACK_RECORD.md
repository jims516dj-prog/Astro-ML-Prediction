# Live track record

_Updated 2026-12-14T03:57:08+00:00 · 2759 settled · 58 pending · 2944/2944 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2759 | 0.1990 | 0.9584 | 55.1% | — |
| engine4 | 2759 | 0.2006 | 0.9750 | 54.5% | +0.00159 [+0.00010, +0.00335] |
| synthesis | 2759 | 0.1990 | 0.9584 | 55.1% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2759 | 32.3% | 32.3% | +0.0 ± 0.8 |
| chokoisky | 2759 | 36.0% | 35.5% | +0.5 ± 0.8 |
| frawley | 2714 | 40.1% | 39.1% | +0.9 ± 0.9 |
