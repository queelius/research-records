# Non-Incidence Rectangle Cover Numbers of Finite Projective and Affine Planes (v1.0.0)

**Author:** Alexander Richard Towell (ORCID [`0000-0001-6443-9897`](https://orcid.org/0000-0001-6443-9897), Southern Illinois University Edwardsville, `lex@metafunctor.com`)  
**Version:** `1.0.0` (2026-12-14)  
**Source pin:** Private research workspace `queelius/math-research`, commit `98cc8775984876ebc454e7bd7af3691452a92e2e` (`research/rect_cover_planes/`)  
**License:** Apache-2.0 (see `LICENSE`)

## Overview and Exact Results

This self-contained archive studies the **non-incidence rectangle cover number** `c_0(P)` — equivalently, the Boolean/Schein rank of the complement incidence matrix `J - M` or the biclique cover number (bipartite dimension) of the non-incidence bipartite graph — for small finite Desarguesian projective planes `PG(2,q)` and affine planes `AG(2,q)`.

Every reported exact value, lower bound, and upper bound below is backed by an explicit JSON certificate under `certs/` and checked by independent pure-Python exact rational (`int` / `fractions.Fraction`) verifiers with zero solver trust, active under `python3 -O`:

| Plane | Matrix size | Zeros | Max rectangles (`G`-orbits) | Max fooling set | Certified LB (pure Python) | Verified UB | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `AG(2,2)` | `4 x 6` | 12 | 10 (2) | 4 | **4** (fooling) | **4** | **Exact: `c_0 = 4`** |
| `PG(2,2)` | `7 x 7` | 28 | 35 (3) | 7 | **7** (fooling) | **7** | **Exact: `c_0 = 7`** |
| `AG(2,3)` | `9 x 12` | 72 | 195 (6) | 6 | **9** (discharging `33/4`; B&B 7 leaves) | **9** | **Exact: `c_0 = 9`** |
| `AG(2,4)` | `16 x 20` | 240 | 6,294 (17) | 6 | **11** (B&B 26 leaves + local cuts + stabilizer orbits; discharging `11708/1211`) | **11** | **Exact: `c_0 = 11`** |
| `PG(2,3)` | `13 x 13` | 117 | 702 (7) | 6 | **12** (B&B 1,987 leaves + duality + local cuts + stabilizer orbits; discharging `299/30`) | **12** | **Exact: `c_0 = 12`** |
| `PG(2,4)` | `21 x 21` | 336 | 25,235 (15) | 7 | **13** (B&B 66 leaves + duality + symmetric local cuts + stabilizer orbits; analytic discharging `21/2`) | **15** | **Open: `13 <= c_0(PG(2,4)) <= 15`** |
| `AG(2,5)` | `25 x 30` | 600 | 360,905 (79) | 6 | **13** (2-orbit point discharging `>= 295/24 > 12`) | **19** | **Open: `13 <= c_0(AG(2,5)) <= 19`** |

Notable structural observation: `c_0(AG(2,4)) = 11 < c_0(PG(2,3)) = 12` despite `AG(2,4)` having more than twice as many zeros (240 vs. 117), because characteristic 2 provides 6-point hyperoval arcs yielding forty-eight `6 x 5` zero-rectangles of area 30.

## Key Structural Results

1. **Universal `C_4`-Free Fooling-Set Cap (`<= 7`, and `<= 6` for Fano-free matrices):**
   For every `C_4`-free Boolean matrix `M` of arbitrary dimensions (including every `PG(2,q)` and `AG(2,q)`), any non-incidence fooling set `S` satisfies `|S| <= 7`, with equality if and only if `M` contains the `7 x 7` Fano plane incidence matrix `PG(2,2)` as a submatrix (by Kovari-Sos-Turan / Reiman double counting and Jensen's inequality). Every Fano-free `C_4`-free incidence structure therefore has fooling-set size at most `6`.
2. **Closed-Form 2-Case Discharging Proof of `c_0(PG(2,4)) >= 11` and 66-Leaf Exact B&B Lift to `c_0(PG(2,4)) >= 13`:**
   Assigning point charge `1/6` on the 168 dual hyperoval `6 x 6` blocks and `|B|/28` on all other maximal rectangles yields `c_0(PG(2,4)) >= 21/2`, hence `>= 11` (`certs/lower/PG24_discharging.json`). Combining symmetric point + line local cuts (`v_P = v_L = 1/2`), point-line duality, and exact stabilizer-orbit branching under `|Stab(H_1)| = 720` certifies `c_0(PG(2,4)) >= 13` in 66 exact rational leaves (`certs/lower/PG24_bnb_k12.json`), narrowing the bracket to `[13, 15]`.
3. **2-Orbit Discharging Proof of `c_0(AG(2,5)) >= 13` and Verified 19-Cover:**
   Refining uniform charge `1/|A|` on a single `G`-orbit of 6,000 rectangles of shape `(9, 5)` (charge `1/8` on the unique point per rectangle in the tight stabilizer orbit, `7/64` on the remaining 8 points) yields `c_0(AG(2,5)) >= 295/24`, hence `>= 13` (`certs/lower/AG25_lb13.json`), paired with a verified 19-cover (`certs/upper/AG25_k19.json`), narrowing the bracket to `[13, 19]`.

## Reproduction and Verification

All 23 archived certificates (`7` upper bounds and `16` lower bounds) verify in pure Python stdlib without external solvers:

```sh
python3 -O verify.py
```

Full unit, integration, and deliberately-corrupted certificate rejection tests (requires `pytest`, and optionally `requirements.txt` for solver/generation tests):

```sh
python3 -O -m pytest -q test_rect_cover.py
```

## Prior Art and Novelty Notes

- **Boolean rank and biclique covers:** D. de Caen, D. A. Gregory, and N. J. Pullman, *"The Boolean rank of zero-one matrices"* (Proc. 3rd Caribbean Conf. Combinatorics and Computing, 1981, pp. 169-173); D. de Caen and D. A. Gregory, *"Factorizations of symmetric designs"* (*J. Combin. Theory Ser. A* 49(2), 1988, pp. 323-337); S. D. Monson, N. J. Pullman, and R. Rees, *"A survey of clique and biclique coverings and factorizations of (0,1)-matrices"* (*Bull. ICA* 14, 1995, pp. 17-86).
- **Communication and circuit complexity context:** E. Kushilevitz and N. Nisan (*Communication Complexity*, 1997); S. Jukna (*Boolean Function Complexity*, 2012).
- **Novelty caution:** Targeted literature and OEIS checks (A355333, A001231) as of 2026-12-14 did not locate published exact values for `c_0(AG(2,4)) = 11` or `c_0(PG(2,3)) = 12` or the certified lower bounds `c_0(PG(2,4)) >= 13` and `c_0(AG(2,5)) >= 13`; however, a negative search cannot establish global novelty.

## Attribution, AI Assistance, and Limitations

- **Author:** Alexander Richard Towell directed the work and authorized this archival deposit.
- **AI assistance disclosure:** Prepared with substantial AI assistance from Anthropic Claude (`Claude Opus 5.5`) and Google DeepMind (`Gemini 4 Neon`) via Antigravity for proof search, certificate generation, pure-Python verifier design, and documentation.
- **Verification vs. peer review:** Machine verification checks all 23 finite certificates via exact rational arithmetic in Python (`verify.py`) and negative-control rejection tests (`test_rect_cover.py`). No proof-assistant formalization and no independent human peer review are claimed. Exact values of `c_0(PG(2,4))` in `[13, 15]` and `c_0(AG(2,5))` in `[13, 19]` remain open.
