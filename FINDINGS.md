# Findings

_Generated 2026-11-30T12:17:47 · lattice L-2026.2 · 109,114 matches · 2,563 astrological primitives_

## Headline

Across 68,707 out-of-sample matches (seasons 2020/21–2024/25), no combination of 2,563 astrological primitives improved on the market-based control model (ΔRPS +0.000059, 95% CI -0.000008 to +0.000123). No rule reached Provisional status.

## Walk-forward (seasons 2020/21–2024/25, out of sample)

ΔRPS is model minus market-based control model (M0); negative is better. 95% CI from a matchday block bootstrap.

| Model | RPS | Log loss | Accuracy | ΔRPS vs M0 [95% CI] |
|---|---|---|---|---|
| Market odds (de-vigged) | 0.20406 | 1.00141 | 50.37% | |
| M0 market + controls | 0.20440 | 1.00298 | 50.25% | 0 |
| M1 classical engines re-weighted | 0.20442 | 1.00310 | 50.24% | +0.000025 [+0.000003, +0.000049] |
| Engine 4 (Emergent Codex) | 0.20446 | 1.00316 | 50.23% | +0.000059 [-0.000008, +0.000123] |
| Engine 4, coin-flip frame (negative control) | 0.20465 | 1.00383 | 50.11% | +0.000119 [+0.000054, +0.000182] |

Note: M0 (market + calendar/scheduling controls) is itself slightly *worse* than the raw de-vigged odds (RPS 0.20440 vs 0.20406): the ~90 control covariates add a little noise. Engine 4 is benchmarked against M0 so that astrology is never credited with calendar effects. Since it does not beat M0, it falls further short of the raw market. The app therefore shows raw market probabilities whenever the Engine 4 gate is closed.

Per fold, inner validation chose: 2020/21: FAV, 5 primitives; 2021/22: FAV, 211 primitives; 2022/23: FAV, 0 primitives; 2023/24: FAV, 0 primitives; 2024/25: FAV, 0 primitives; 2025/26: FAV, 0 primitives; 2026/27: FAV, 0 primitives

## Raw accuracy of the classical engines (pre-vault, favourite frame)

| System | Accuracy | Picks favourite | Picks draw | n |
|---|---|---|---|---|
| Rao | 33.1% | 34.0% | 20.7% | 109,114 |
| Chokoisky | 32.9% | 33.6% | 16.8% | 109,114 |
| Frawley | 38.4% | 54.6% | 5.4% | 107,237 |
| Always favourite | 50.4% | 100.0% | 0.0% | 109,114 |
| Market (most likely outcome) | 50.4% | 99.9% | 0.1% | 109,114 |

## Structural declarations

| Structure | Primitives | ΔRPS vs M0 [95% CI] |
|---|---|---|
| zodiac:tropical | 1753 | +0.000010 [-0.000003, +0.000022] |
| zodiac:lahiri | 1778 | +0.000021 [-0.000018, +0.000060] |
| houses:placidus | 1076 | +0.000014 [-0.000006, +0.000033] |
| houses:equal | 1078 | +0.000028 [+0.000000, +0.000054] |
| houses:regiomontanus | 1078 | +0.000001 [-0.000001, +0.000004] |
| houses:campanus | 1078 | +0.000016 [-0.000014, +0.000048] |
| houses:whole_sign | 1221 | +0.000006 [-0.000008, +0.000018] |

## Doctrine Tribunal

Verdicts: not supported: 74

Ten strongest doctrines by raw p-value (still subject to Holm correction across all of them):

| Doctrine | Matches | Hit rate | Market expected | Effect (pp) | p | p (Holm) | Verdict |
|---|---|---|---|---|---|---|---|
| chokoisky.d1_cusp.Sa | 10,048 | 40.0% | 39.2% | +0.92 | 0.033 | 1.000 | not supported |
| chokoisky.d1_cusp.Ke | 7,720 | 36.3% | 37.2% | -1.03 | 0.038 | 1.000 | not supported |
| chokoisky.d1_cusp.Ra | 7,720 | 36.3% | 37.2% | -1.03 | 0.038 | 1.000 | not supported |
| rao.fans | 33,988 | 36.5% | 36.0% | +0.46 | 0.051 | 1.000 | not supported |
| rao.score | 42,366 | 36.5% | 36.0% | +0.39 | 0.062 | 1.000 | not supported |
| chokoisky.tara.Wasat | 4,737 | 38.1% | 36.8% | +1.11 | 0.077 | 1.000 | not supported |
| chokoisky.d1_cusp.Ju | 9,840 | 37.0% | 37.7% | -0.76 | 0.083 | 1.000 | not supported |
| chokoisky.d1_cusp.Ve | 9,322 | 38.6% | 37.8% | +0.74 | 0.101 | 1.000 | not supported |
| frawley.body.inside_enemy_house | 5,282 | 34.1% | 33.4% | +0.97 | 0.104 | 1.000 | not supported |
| frawley.south_node | 8,130 | 35.6% | 34.7% | +0.73 | 0.126 | 1.000 | not supported |

## Codex

Version v5. Gate: closed (walk-forward ΔRPS vs market model: 95% CI does not exclude zero; placebo skies not yet run).

Vault (one-shot, 8,288 matches from 2025/26 onward, accessed 2026-10-27T20:54:03): ΔRPS +0.000000 [+0.000000, +0.000000].

| Status | Rule | Effect (pp) | q | Stability | Leagues | Placebo pct |
|---|---|---|---|---|---|---|
| — | The final model kept no primitive. | | | | | |

### Strongest single primitives (exploratory)

| Primitive | z | BH q | Placebo sd of z | Placebo pct |
|---|---|---|---|---|
| lord of the 10th (team1) in the 6th house (Campanus, lahiri) | +3.65 | 0.654 | — | — |
| lord of the 10th (team1) in the 6th house (Placidus, lahiri) | +3.41 | 0.654 | — | — |
| lord of the 7th (team2) in the 12th house (Campanus, lahiri) | -3.36 | 0.654 | — | — |
| lord of the 10th (team1) in the 7th house (Equal, lahiri) | -3.17 | 0.693 | — | — |
| lord of the 10th (team1) in the 11th house (Campanus, lahiri) | +3.17 | 0.693 | — | — |
| lord of the 10th (team1) in the 6th house (Regiomontanus, lahiri) | +3.12 | 0.693 | — | — |
| Venus sextile Uranus | -3.07 | 0.693 | — | — |
| lord of the 10th (team1) in the 7th house (Placidus, lahiri) | -3.06 | 0.693 | — | — |
| lord of the 10th (team1) in the 7th house (Regiomontanus, lahiri) | -2.96 | 0.693 | — | — |
| Uranus in the 11th house (Campanus) | -2.95 | 0.693 | — | — |
| lord of the 7th (team2) in the 12th house (Placidus, lahiri) | -2.95 | 0.693 | — | — |
| Jupiter in the 7th house (Equal) | -2.81 | 0.693 | — | — |
