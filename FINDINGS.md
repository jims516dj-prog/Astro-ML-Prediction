# Findings

_Generated 2026-12-21T09:40:59 · lattice L-2026.2 · 110,309 matches · 2,579 astrological primitives_

## Headline

Across 69,902 out-of-sample matches (seasons 2020/21–2024/25), no combination of 2,579 astrological primitives improved on the market-based control model (ΔRPS +0.000059, 95% CI -0.000006 to +0.000126). No rule reached Provisional status.

## Walk-forward (seasons 2020/21–2024/25, out of sample)

ΔRPS is model minus market-based control model (M0); negative is better. 95% CI from a matchday block bootstrap.

| Model | RPS | Log loss | Accuracy | ΔRPS vs M0 [95% CI] |
|---|---|---|---|---|
| Market odds (de-vigged) | 0.20385 | 1.00059 | 50.44% | |
| M0 market + controls | 0.20419 | 1.00214 | 50.29% | 0 |
| M1 classical engines re-weighted | 0.20423 | 1.00234 | 50.32% | +0.000042 [+0.000009, +0.000074] |
| Engine 4 (Emergent Codex) | 0.20425 | 1.00231 | 50.27% | +0.000059 [-0.000006, +0.000126] |
| Engine 4, coin-flip frame (negative control) | 0.20432 | 1.00262 | 50.21% | +0.000000 [+0.000000, +0.000000] |

Note: M0 (market + calendar/scheduling controls) is itself slightly *worse* than the raw de-vigged odds (RPS 0.20419 vs 0.20385): the ~90 control covariates add a little noise. Engine 4 is benchmarked against M0 so that astrology is never credited with calendar effects. Since it does not beat M0, it falls further short of the raw market. The app therefore shows raw market probabilities whenever the Engine 4 gate is closed.

Per fold, inner validation chose: 2020/21: FAV, 4 primitives; 2021/22: FAV, 209 primitives; 2022/23: FAV, 0 primitives; 2023/24: FAV, 0 primitives; 2024/25: FAV, 0 primitives; 2025/26: FAV, 0 primitives; 2026/27: FAV, 0 primitives

## Raw accuracy of the classical engines (pre-vault, favourite frame)

| System | Accuracy | Picks favourite | Picks draw | n |
|---|---|---|---|---|
| Rao | 33.6% | 35.7% | 18.7% | 110,309 |
| Chokoisky | 33.7% | 36.7% | 15.4% | 110,309 |
| Frawley | 38.5% | 54.6% | 5.3% | 108,415 |
| Always favourite | 50.4% | 100.0% | 0.0% | 110,309 |
| Market (most likely outcome) | 50.5% | 99.9% | 0.1% | 110,309 |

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
| rao.fans | 36,134 | 36.7% | 36.0% | +0.58 | 0.011 | 0.962 | not supported |
| chokoisky.sublord | 71,637 | 35.1% | 35.4% | -0.37 | 0.022 | 1.000 | not supported |
| chokoisky.d1_cusp.Sa | 10,179 | 40.0% | 39.2% | +0.95 | 0.028 | 1.000 | not supported |
| rao.score | 44,700 | 36.7% | 36.2% | +0.43 | 0.036 | 1.000 | not supported |
| chokoisky.d1_cusp.Ra | 7,777 | 36.3% | 37.2% | -1.00 | 0.042 | 1.000 | not supported |
| chokoisky.d9_cusp.Sa | 3,043 | 38.4% | 37.4% | +1.36 | 0.084 | 1.000 | not supported |
| frawley.fortuna_antiscion_cusp1 | 1,666 | 53.1% | 50.9% | +1.85 | 0.085 | 1.000 | not supported |
| frawley.body.inside_enemy_house | 5,375 | 34.1% | 33.4% | +1.01 | 0.089 | 1.000 | not supported |
| chokoisky.victory_house | 89,730 | 33.3% | 33.1% | +0.24 | 0.092 | 1.000 | not supported |
| chokoisky.d1_cusp.Ju | 9,897 | 37.0% | 37.6% | -0.74 | 0.092 | 1.000 | not supported |

## Codex

Version v8. Gate: closed (walk-forward ΔRPS vs market model: 95% CI does not exclude zero; placebo skies not yet run).

Vault (one-shot, 8,288 matches from 2025/26 onward, accessed 2026-10-27T20:54:03): ΔRPS +0.000000 [+0.000000, +0.000000].

| Status | Rule | Effect (pp) | q | Stability | Leagues | Placebo pct |
|---|---|---|---|---|---|---|
| candidate | When lord of the 10th (the favourite) in the 6th house (Campanus, lahiri), the favourite's win probability rises 1.1 pp relative to the market. | +1.12 | 0.580 | 0.4 | 7/10 | — |
| candidate | When lord of the 7th (the underdog) in the 12th house (Campanus, lahiri), the favourite's win probability falls 2.2 pp relative to the market. | -2.19 | 0.580 | 0.2 | 8/10 | — |
| candidate | When lord of the 10th (the favourite) in the 6th house (Placidus, lahiri), the favourite's win probability rises 1.2 pp relative to the market. | +1.21 | 0.580 | 0.2 | 7/10 | — |
| candidate | When lord of the 10th (the favourite) in the 11th house (Campanus, lahiri), the favourite's win probability rises 1.5 pp relative to the market. | +1.52 | 0.580 | 0.2 | 7/10 | — |
| candidate | When lord of the 10th (the favourite) in the 7th house (Equal, lahiri), the favourite's win probability falls 0.9 pp relative to the market. | -0.94 | 0.590 | 0.0 | 9/10 | — |

### Strongest single primitives (exploratory)

| Primitive | z | BH q | Placebo sd of z | Placebo pct |
|---|---|---|---|---|
| lord of the 10th (team1) in the 6th house (Campanus, lahiri) | +3.57 | 0.580 | — | — |
| lord of the 7th (team2) in the 12th house (Campanus, lahiri) | -3.46 | 0.580 | — | — |
| lord of the 10th (team1) in the 6th house (Placidus, lahiri) | +3.38 | 0.580 | — | — |
| lord of the 10th (team1) in the 11th house (Campanus, lahiri) | +3.32 | 0.580 | — | — |
| lord of the 10th (team1) in the 7th house (Equal, lahiri) | -3.23 | 0.590 | — | — |
| lord of the 7th (team2) in the 12th house (Placidus, lahiri) | -3.18 | 0.590 | — | — |
| lord of the 10th (team1) in the 7th house (Placidus, lahiri) | -3.14 | 0.590 | — | — |
| lord of the 10th (team1) in the 6th house (Regiomontanus, lahiri) | +3.10 | 0.590 | — | — |
| Venus sextile Uranus | -3.07 | 0.590 | — | — |
| Uranus in the 11th house (Campanus) | -3.05 | 0.590 | — | — |
| lord of the 10th (team1) in the 7th house (Regiomontanus, lahiri) | -2.98 | 0.627 | — | — |
| lord of the 7th (team2) in the 12th house (Regiomontanus, lahiri) | -2.98 | 0.627 | — | — |
