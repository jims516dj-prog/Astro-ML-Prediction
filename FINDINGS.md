# Findings

_Generated 2026-12-07T12:04:18 · lattice L-2026.2 · 109,527 matches · 2,575 astrological primitives_

## Headline

Across 69,120 out-of-sample matches (seasons 2020/21–2024/25), no combination of 2,575 astrological primitives improved on the market-based control model (ΔRPS +0.000000, 95% CI +0.000000 to +0.000000). No rule reached Provisional status.

## Walk-forward (seasons 2020/21–2024/25, out of sample)

ΔRPS is model minus market-based control model (M0); negative is better. 95% CI from a matchday block bootstrap.

| Model | RPS | Log loss | Accuracy | ΔRPS vs M0 [95% CI] |
|---|---|---|---|---|
| Market odds (de-vigged) | 0.20401 | 1.00125 | 50.40% | |
| M0 market + controls | 0.20435 | 1.00281 | 50.26% | 0 |
| M1 classical engines re-weighted | 0.20439 | 1.00301 | 50.28% | +0.000042 [+0.000011, +0.000075] |
| Engine 4 (Emergent Codex) | 0.20435 | 1.00281 | 50.26% | +0.000000 [+0.000000, +0.000000] |
| Engine 4, coin-flip frame (negative control) | 0.20449 | 1.00330 | 50.18% | +0.000000 [+0.000000, +0.000000] |

Note: M0 (market + calendar/scheduling controls) is itself slightly *worse* than the raw de-vigged odds (RPS 0.20435 vs 0.20401): the ~90 control covariates add a little noise. Engine 4 is benchmarked against M0 so that astrology is never credited with calendar effects. Since it does not beat M0, it falls further short of the raw market. The app therefore shows raw market probabilities whenever the Engine 4 gate is closed.

Per fold, inner validation chose: 2020/21: FAV, 0 primitives; 2021/22: FAV, 0 primitives; 2022/23: FAV, 0 primitives; 2023/24: FAV, 0 primitives; 2024/25: FAV, 0 primitives; 2025/26: FAV, 0 primitives; 2026/27: FAV, 0 primitives

## Raw accuracy of the classical engines (pre-vault, favourite frame)

| System | Accuracy | Picks favourite | Picks draw | n |
|---|---|---|---|---|
| Rao | 33.6% | 35.8% | 18.8% | 109,527 |
| Chokoisky | 33.7% | 36.7% | 15.4% | 109,527 |
| Frawley | 38.5% | 54.6% | 5.4% | 107,647 |
| Always favourite | 50.4% | 100.0% | 0.0% | 109,527 |
| Market (most likely outcome) | 50.4% | 99.9% | 0.1% | 109,527 |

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
| rao.fans | 35,999 | 36.7% | 36.1% | +0.57 | 0.012 | 1.000 | not supported |
| chokoisky.sublord | 71,092 | 35.0% | 35.4% | -0.38 | 0.021 | 1.000 | not supported |
| chokoisky.d1_cusp.Sa | 10,095 | 40.0% | 39.2% | +0.94 | 0.029 | 1.000 | not supported |
| chokoisky.d1_cusp.Ra | 7,739 | 36.2% | 37.2% | -1.05 | 0.034 | 1.000 | not supported |
| rao.score | 44,411 | 36.8% | 36.3% | +0.41 | 0.047 | 1.000 | not supported |
| frawley.fortuna_antiscion_cusp1 | 1,644 | 53.2% | 50.8% | +1.87 | 0.083 | 1.000 | not supported |
| frawley.body.inside_enemy_house | 5,303 | 34.2% | 33.5% | +1.00 | 0.092 | 1.000 | not supported |
| chokoisky.d1_cusp.Ju | 9,857 | 37.0% | 37.7% | -0.73 | 0.097 | 1.000 | not supported |
| chokoisky.d9_cusp.Sa | 3,015 | 38.2% | 37.3% | +1.29 | 0.101 | 1.000 | not supported |
| chokoisky.victory_house | 89,075 | 33.3% | 33.1% | +0.23 | 0.108 | 1.000 | not supported |

## Codex

Version v6. Gate: closed (walk-forward ΔRPS vs market model: 95% CI does not exclude zero; placebo skies not yet run).

Vault (one-shot, 8,288 matches from 2025/26 onward, accessed 2026-10-27T20:54:03): ΔRPS +0.000000 [+0.000000, +0.000000].

| Status | Rule | Effect (pp) | q | Stability | Leagues | Placebo pct |
|---|---|---|---|---|---|---|
| — | The final model kept no primitive. | | | | | |

### Strongest single primitives (exploratory)

| Primitive | z | BH q | Placebo sd of z | Placebo pct |
|---|---|---|---|---|
| lord of the 10th (team1) in the 6th house (Campanus, lahiri) | +3.53 | 0.624 | — | — |
| lord of the 7th (team2) in the 12th house (Campanus, lahiri) | -3.43 | 0.624 | — | — |
| lord of the 10th (team1) in the 6th house (Placidus, lahiri) | +3.34 | 0.624 | — | — |
| lord of the 10th (team1) in the 11th house (Campanus, lahiri) | +3.25 | 0.624 | — | — |
| lord of the 10th (team1) in the 7th house (Equal, lahiri) | -3.23 | 0.624 | — | — |
| lord of the 10th (team1) in the 7th house (Placidus, lahiri) | -3.15 | 0.624 | — | — |
| lord of the 7th (team2) in the 12th house (Placidus, lahiri) | -3.14 | 0.624 | — | — |
| Venus sextile Uranus | -3.06 | 0.670 | — | — |
| lord of the 10th (team1) in the 6th house (Regiomontanus, lahiri) | +3.03 | 0.670 | — | — |
| lord of the 10th (team1) in the 7th house (Regiomontanus, lahiri) | -2.99 | 0.670 | — | — |
| lord of the 7th (team2) in the 12th house (Regiomontanus, lahiri) | -2.95 | 0.670 | — | — |
| Uranus in the 11th house (Campanus) | -2.93 | 0.670 | — | — |
