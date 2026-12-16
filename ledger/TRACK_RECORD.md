# Live track record

_Updated 2026-12-16T16:03:41+00:00 · 2823 settled · 65 pending · 3018/3018 records verify · 0 excluded as committed after kickoff_

Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record carries a SHA-256 of its contents. Only these pre-registered forecasts count.

## Probabilistic forecasts (lower RPS / log loss is better)

| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |
|---|---|---|---|---|---|
| market | 2823 | 0.1988 | 0.9584 | 54.9% | — |
| engine4 | 2823 | 0.2003 | 0.9746 | 54.4% | +0.00155 [+0.00009, +0.00334] |
| synthesis | 2823 | 0.1988 | 0.9584 | 54.9% | +0.00000 [-0.00000, +0.00000] |

## Classical verdicts (hit rate vs what the odds implied for the same picks)

| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |
|---|---|---|---|---|
| rao | 2823 | 32.0% | 32.0% | -0.1 ± 0.8 |
| chokoisky | 2823 | 36.1% | 35.5% | +0.5 ± 0.8 |
| frawley | 2778 | 39.9% | 39.1% | +0.7 ± 0.8 |
