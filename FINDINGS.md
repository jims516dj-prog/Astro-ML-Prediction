# Findings

_Generated 2026-12-14T18:01:18 · lattice L-2026.2 · 109,958 matches · 2,575 astrological primitives_

## Headline

Across 69,551 out-of-sample matches (seasons 2020/21–2024/25), no combination of 2,575 astrological primitives improved on the market-based control model (ΔRPS +0.000000, 95% CI +0.000000 to +0.000000). No rule reached Provisional status.

## Walk-forward (seasons 2020/21–2024/25, out of sample)

ΔRPS is model minus market-based control model (M0); negative is better. 95% CI from a matchday block bootstrap.

| Model | RPS | Log loss | Accuracy | ΔRPS vs M0 [95% CI] |
|---|---|---|---|---|
| Market odds (de-vigged) | 0.20394 | 1.00096 | 50.42% | |
| M0 market + controls | 0.20428 | 1.00251 | 50.29% | 0 |
| M1 classical engines re-weighted | 0.20432 | 1.00270 | 50.31% | +0.000042 [+0.000008, +0.000071] |
| Engine 4 (Emergent Codex) | 0.20428 | 1.00251 | 50.29% | +0.000000 [+0.000000, +0.000000] |
| Engine 4, coin-flip frame (negative control) | 0.20442 | 1.00300 | 50.20% | +0.000000 [+0.000000, +0.000000] |

Note: M0 (market + calendar/scheduling controls) is itself slightly *worse* than the raw de-vigged odds (RPS 0.20428 vs 0.20394): the ~90 control covariates add a little noise. Engine 4 is benchmarked against M0 so that astrology is never credited with calendar effects. Since it does not beat M0, it falls further short of the raw market. The app therefore shows raw market probabilities whenever the Engine 4 gate is closed.

Per fold, inner validation chose: 2020/21: FAV, 0 primitives; 2021/22: FAV, 0 primitives; 2022/23: FAV, 0 primitives; 2023/24: FAV, 0 primitives; 2024/25: FAV, 0 primitives; 2025/26: FAV, 0 primitives; 2026/27: FAV, 0 primitives

## Raw accuracy of the classical engines (pre-vault, favourite frame)

| System | Accuracy | Picks favourite | Picks draw | n |
|---|---|---|---|---|
| Rao | 33.6% | 35.8% | 18.7% | 109,958 |
| Chokoisky | 33.7% | 36.7% | 15.4% | 109,958 |
| Frawley | 38.5% | 54.7% | 5.3% | 108,072 |
| Always favourite | 50.4% | 100.0% | 0.0% | 109,958 |
| Market (most likely outcome) | 50.4% | 99.9% | 0.1% | 109,958 |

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

Verdicts: not supported: 86

Ten strongest doctrines by raw p-value (still subject to Holm correction across all of them):

| Doctrine | Matches | Hit rate | Market expected | Effect (pp) | p | p (Holm) | Verdict |
|---|---|---|---|---|---|---|---|
| rao.fans | 36,028 | 36.7% | 36.1% | +0.57 | 0.012 | 1.000 | not supported |
| chokoisky.sublord | 71,393 | 35.0% | 35.4% | -0.37 | 0.022 | 1.000 | not supported |
| chokoisky.d1_cusp.Sa | 10,163 | 40.0% | 39.2% | +0.97 | 0.025 | 1.000 | not supported |
| rao.score | 44,569 | 36.7% | 36.2% | +0.42 | 0.042 | 1.000 | not supported |
| chokoisky.d1_cusp.Ra | 7,759 | 36.3% | 37.2% | -1.00 | 0.042 | 1.000 | not supported |
| chokoisky.d9_cusp.Sa | 3,034 | 38.4% | 37.4% | +1.36 | 0.084 | 1.000 | not supported |
| frawley.fortuna_antiscion_cusp1 | 1,660 | 53.1% | 50.9% | +1.82 | 0.089 | 1.000 | not supported |
| chokoisky.d1_cusp.Ju | 9,877 | 37.0% | 37.6% | -0.74 | 0.090 | 1.000 | not supported |
| chokoisky.d1_cusp.Ve | 9,355 | 38.5% | 37.8% | +0.75 | 0.095 | 1.000 | not supported |
| frawley.body.inside_enemy_house | 5,350 | 34.1% | 33.4% | +0.96 | 0.107 | 1.000 | not supported |

## Codex

Version v7. Gate: closed (walk-forward ΔRPS vs market model: 95% CI does not exclude zero; placebo skies not yet run).

Vault (one-shot, 8,288 matches from 2025/26 onward, accessed 2026-10-27T20:54:03): ΔRPS +0.000000 [+0.000000, +0.000000].

| Status | Rule | Effect (pp) | q | Stability | Leagues | Placebo pct |
|---|---|---|---|---|---|---|
| — | The final model kept no primitive. | | | | | |

### Strongest single primitives (exploratory)

| Primitive | z | BH q | Placebo sd of z | Placebo pct |
|---|---|---|---|---|
| lord of the 10th (team1) in the 6th house (Campanus, lahiri) | +3.51 | 0.527 | — | — |
| lord of the 7th (team2) in the 12th house (Campanus, lahiri) | -3.45 | 0.527 | — | — |
| lord of the 10th (team1) in the 11th house (Campanus, lahiri) | +3.39 | 0.527 | — | — |
| lord of the 10th (team1) in the 6th house (Placidus, lahiri) | +3.35 | 0.527 | — | — |
| lord of the 10th (team1) in the 7th house (Equal, lahiri) | -3.23 | 0.599 | — | — |
| lord of the 7th (team2) in the 12th house (Placidus, lahiri) | -3.16 | 0.599 | — | — |
| lord of the 10th (team1) in the 7th house (Placidus, lahiri) | -3.15 | 0.599 | — | — |
| Venus sextile Uranus | -3.07 | 0.657 | — | — |
| lord of the 10th (team1) in the 6th house (Regiomontanus, lahiri) | +3.05 | 0.657 | — | — |
| lord of the 10th (team1) in the 7th house (Regiomontanus, lahiri) | -2.99 | 0.679 | — | — |
| lord of the 7th (team2) in the 12th house (Regiomontanus, lahiri) | -2.97 | 0.679 | — | — |
| Uranus in the 11th house (Campanus) | -2.95 | 0.679 | — | — |
