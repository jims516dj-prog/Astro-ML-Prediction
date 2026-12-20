# Live track record

_Updated 2026-12-20T00:20:42+00:00 · 3042 settled · 112 pending · 3293/3293 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 3042 | 0.1981 | 0.9565 | 54.9% | — |
| engine4 | 3042 | 0.1996 | 0.9716 | 54.3% | +0.00144 [+0.00007, +0.00312] |
| synthesis | 3042 | 0.1981 | 0.9565 | 54.9% | -0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 3042 | 31.6% | 31.8% | -0.1 ± 0.8 |
| chokoisky | 3042 | 36.2% | 35.5% | +0.7 ± 0.8 |
| frawley | 2991 | 40.0% | 39.0% | +1.0 ± 0.8 |
