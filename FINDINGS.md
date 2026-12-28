# Findings

_Generated 2026-12-28T10:23:26 · lattice L-2026.2 · 110,926 matches · 2,587 astrological primitives_

## Headline

Across 70,519 out-of-sample matches (seasons 2020/21–2024/25), no combination of 2,587 astrological primitives improved on the market-based control model (ΔRPS -0.000001, 95% CI -0.000008 to +0.000008). No rule reached Provisional status.

## Walk-forward (seasons 2020/21–2024/25, out of sample)

ΔRPS is model minus market-based control model (M0); negative is better. 95% CI from a matchday block bootstrap.

| Model | RPS | Log loss | Accuracy | ΔRPS vs M0 [95% CI] |
|---|---|---|---|---|
| Market odds (de-vigged) | 0.20379 | 1.00024 | 50.46% | |
| M0 market + controls | 0.20412 | 1.00177 | 50.33% | 0 |
| M1 classical engines re-weighted | 0.20417 | 1.00197 | 50.36% | +0.000042 [+0.000009, +0.000073] |
| Engine 4 (Emergent Codex) | 0.20412 | 1.00177 | 50.34% | -0.000001 [-0.000008, +0.000008] |
| Engine 4, coin-flip frame (negative control) | 0.20439 | 1.00266 | 50.21% | +0.000132 [+0.000071, +0.000201] |

Note: M0 (market + calendar/scheduling controls) is itself slightly *worse* than the raw de-vigged odds (RPS 0.20412 vs 0.20379): the ~90 control covariates add a little noise. Engine 4 is benchmarked against M0 so that astrology is never credited with calendar effects. Since it does not beat M0, it falls further short of the raw market. The app therefore shows raw market probabilities whenever the Engine 4 gate is closed.

Per fold, inner validation chose: 2020/21: FAV, 4 primitives; 2021/22: FAV, 43 primitives; 2022/23: FAV, 0 primitives; 2023/24: FAV, 0 primitives; 2024/25: FAV, 1 primitives; 2025/26: FAV, 0 primitives; 2026/27: FAV, 0 primitives

## Raw accuracy of the classical engines (pre-vault, favourite frame)

| System | Accuracy | Picks favourite | Picks draw | n |
|---|---|---|---|---|
| Rao | 33.5% | 35.5% | 18.7% | 110,926 |
| Chokoisky | 33.8% | 36.7% | 15.4% | 110,926 |
| Frawley | 38.4% | 54.6% | 5.3% | 109,020 |
| Always favourite | 50.5% | 100.0% | 0.0% | 110,926 |
| Market (most likely outcome) | 50.5% | 99.9% | 0.1% | 110,926 |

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
| chokoisky.sublord | 71,989 | 35.0% | 35.4% | -0.43 | 0.008 | 0.673 | not supported |
| rao.fans | 36,144 | 36.6% | 36.0% | +0.57 | 0.013 | 1.000 | not supported |
| chokoisky.d1_cusp.Sa | 10,224 | 39.9% | 39.2% | +0.98 | 0.023 | 1.000 | not supported |
| rao.score | 44,812 | 36.7% | 36.2% | +0.46 | 0.026 | 1.000 | not supported |
| chokoisky.d1_cusp.Ra | 7,806 | 36.4% | 37.3% | -1.03 | 0.037 | 1.000 | not supported |
| frawley.fortuna_antiscion_cusp1 | 1,659 | 53.2% | 50.9% | +2.01 | 0.061 | 1.000 | not supported |
| chokoisky.d1_cusp.Ve | 9,416 | 38.5% | 37.8% | +0.80 | 0.072 | 1.000 | not supported |
| chokoisky.d9_cusp.Sa | 3,071 | 38.2% | 37.3% | +1.36 | 0.081 | 1.000 | not supported |
| chokoisky.victory_house | 90,149 | 33.3% | 33.1% | +0.25 | 0.083 | 1.000 | not supported |
| frawley.body.inside_enemy_house | 5,417 | 34.0% | 33.3% | +0.97 | 0.099 | 1.000 | not supported |

## Codex

Version v9. Gate: closed (walk-forward ΔRPS vs market model: 95% CI does not exclude zero; placebo skies not yet run).

Vault (one-shot, 8,288 matches from 2025/26 onward, accessed 2026-10-27T20:54:03): ΔRPS +0.000000 [+0.000000, +0.000000].

| Status | Rule | Effect (pp) | q | Stability | Leagues | Placebo pct |
|---|---|---|---|---|---|---|
| — | The final model kept no primitive. | | | | | |

### Strongest single primitives (exploratory)

| Primitive | z | BH q | Placebo sd of z | Placebo pct |
|---|---|---|---|---|
| lord of the 10th (team1) in the 6th house (Campanus, lahiri) | +3.67 | 0.507 | — | — |
| lord of the 7th (team2) in the 12th house (Campanus, lahiri) | -3.47 | 0.507 | — | — |
| lord of the 10th (team1) in the 6th house (Placidus, lahiri) | +3.40 | 0.507 | — | — |
| lord of the 10th (team1) in the 7th house (Placidus, lahiri) | -3.23 | 0.507 | — | — |
| lord of the 10th (team1) in the 7th house (Equal, lahiri) | -3.19 | 0.507 | — | — |
| lord of the 10th (team1) in the 11th house (Campanus, lahiri) | +3.19 | 0.507 | — | — |
| lord of the 10th (team1) in the 6th house (Regiomontanus, lahiri) | +3.17 | 0.507 | — | — |
| lord of the 7th (team2) in the 12th house (Placidus, lahiri) | -3.16 | 0.507 | — | — |
| Venus sextile Uranus | -3.07 | 0.510 | — | — |
| lord of the 10th (team1) in the 7th house (Regiomontanus, lahiri) | -3.07 | 0.510 | — | — |
| Uranus in the 11th house (Campanus) | -3.07 | 0.510 | — | — |
| lord of the 7th (team2) in the 12th house (Regiomontanus, lahiri) | -2.97 | 0.638 | — | — |
