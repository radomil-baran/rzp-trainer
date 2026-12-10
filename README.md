# RZP → DR trainer

A trainer for RZP (DRM) → DR finishes in FMC. Idea from Evan Brown's [drm doc](https://github.com/evanbrown96/drm_doc).

Live: https://radomil-baran.github.io/rzp-trainer/

## Modes
- **Exact state**: as in drm doc. One case is one exact state; the length counts the pre-AUF. Solutions are grouped the same way as below.
- **U/D independent**: one case is the class of states that differ only by U/D turns. Solutions are shown as `(pre-AUF) solution`; length and trigger are counted after the pre-AUF. Main solutions are bold, obvious variants are listed under them and can be hidden. Each case is shown with a random pre-AUF and a random symmetry (U↔D, R↔L, F↔B, mirror).

A solution B is a variant of an earlier main solution A when B = t · q · σ(A) · h, where
t = half turns on one axis in front (R2, L2, R2 L2, F2, B2, F2 B2),
q = U/D turns, σ = a symmetry (U↔D, R↔L, F↔B, mirror), h = half turns at the end (the group ⟨U2, D2, R2, L2, F2, B2⟩).
Also a slice switch in the middle: P S ~ P (U2 D2) y2(S), e.g. `R L2 U2 L U R` ~ `R L2 D2 R U L`.

**Slice switcher**: under the cube you can switch to the same U/D-layer picture with the other slice cases (4e: Side, Front, Diag 1 = holes FL+BR, Diag 2 = holes FR+BL; 2e/6e: Diag 1 = FL or BR, Diag 2 = FR or BL). Slice cases that are the same up to symmetry are merged into one button.

Every solution whose DR differs from the first solution's carries a note such as `4q`: the DR subset of the state that takes the end of the first solution to the end of this one (variants can differ too, e.g. a front B2 tweak) (hover shows the full subset, e.g. `2c4`), as the [Nq] note in the RZP sheets.

The trigger starts at the first quarter turn of R, L, F or B. Solutions that break EO (F/B quarter turns) are included and tagged `EO`.

## Cases table (`cases.html`)
All cases of one RZP in one table: one row per U/D picture (U/D turns and symmetries merged), a drawing of the U and D faces in the style of the RZP sheets (white = bad sticker, bars = where a twisted corner's U/D sticker points), and one column per slice case with the grouped solutions. Rows are sorted by the shortest DR and oriented so that the best solution needs no pre-AUF.
Filters: max length, trigger, max shown, hide variants, pairs, fake pairs, and face shapes: pick the shape of one face (which stickers are bad, up to turning and mirroring the face), then the shape of the other face from the ones that go with it; both galleries are sorted by the shortest DR.

## RZPs
6c and 8c are split by corner twists (how many twisted one way and how many the other): 6c into 3+3 and 6+0, 8c into 4+4 and 7+1. 8c0e 7+1 and 8c2e 7+1 have no DR in 7 moves or less.
All of them: 0c2e … 8c8e, 36 in total. 2c8e, 6c0e and 7c0e are missing because none of their cases has a DR in 7 moves or less.

## Data
`data/<RZP>.txt`: one line per case that has a solution, `key:sol:sol...`, where key = corner orientation index × 495 + E-slice position index, and each solution is a string of letters a–r for U U' U2 D D' D2 R R' R2 L L' L2 F F' F2 B B' B2.
Stored: all solutions of up to 7 moves that start with a move other than U/D, end with a clockwise quarter turn of R/L/F/B, reach DR only at the end, and do not end in a redundant "X2 Y" on one axis.
For every case of the 11 RZPs in drm doc, the list of solutions of up to 7 moves matches drm doc's data exactly.

Rebuild with `tools/build_data.sh`.

## Licences
Code: MIT (`LICENSE`). The bundled scrambler cubejs (`cube.js`, `solve.js`) is © Petri Lehtinen and Ludovic Fernandez, MIT, see `third_party/cubejs-LICENSE`.

## HTR → slice cases (`htr.html`)

All 1296 HTR cases solved to "U/D solved, E-slice edges in the slice" with all 18 moves.
Pre (U2), (D2), (U2 D2) are free; anything at the end counts, including a final U2 D2.
Every optimal and every optimal+1 solution is listed, merged by symmetry and the U2↔D2 slice
equivalence (the U2 version is kept). Variants under an alg are either the same alg with a
different ending (axis or quarter-turn direction) or a local rewrite of at most 5 moves
(slice shift, blockyfish …), with the changed part highlighted. Shapes A1–D8 follow the
"All HTRs" sheet. Generator: `tools/htr/` (solve.c → sols_all.txt → build_all.py).

## DR → HTR triggers (`triggers.html`)

All 2248 DR→HTR cases (DR states up to HTR moves at the end and the 16 U/D-axis symmetries), grouped like the
"HTR - ULTIMATE SHEET" tabs (corner QT, bad corners, bad edges, e.g. 3QT-2C2E, plus the corner case 2c3).
Every optimal and optimal+1 trigger up to 10 moves, any moves (triggers that leave DR are tagged),
starting with a quarter turn (U where symmetry allows) and ending with a quarter turn. Generator: `tools/drhtr/`.
