# RZP → DR trainer

Trener przejść RZP (DRM) → DR do FMC, zrobiony na wzór [drm doc](https://github.com/evanbrown96/drm_doc) Evana Browna.

## Tryby
- **Stan dokładny** – jak u Evana: dokładny stan, długość liczona razem z pre-AUF-em.
- **Niezależny od U/D** – kejs to klasa stanów różniących się ruchami U/D. Rozwiązania pokazane jako `(pre-AUF) rozwiązanie`, długość i trigger liczone bez pre-AUF-u. Główne rozwiązania są pogrubione, oczywiste warianty pod nimi (można je ukryć).

Wariant: rozwiązanie B jest wariantem głównego A, gdy B = t · q · σ(A) · h, gdzie
t – ruchy podwójne z przodu na jednej osi (R2, L2, R2 L2, F2, B2, F2 B2),
q – ruchy U/D, σ – symetria (U↔D, R↔L, F↔B, odbicie), h – ruchy podwójne na końcu (grupa ⟨U2,D2,R2,L2,F2,B2⟩).

## Dane
`data/<RZP>.txt`: w każdej linii `klucz:rozw:rozw...`, gdzie klucz = indeks orientacji rogów × 495 + indeks pozycji krawędzi E, a rozwiązanie to litery a–r (U U' U2 D D' D2 R R' R2 L L' L2 F F' F2 B B' B2).
Zapisane są wszystkie rozwiązania do 7 ruchów zaczynające się od ruchu innego niż U/D, kończące się ćwiartką R/L/F/B (zgodnie z ruchem wskazówek zegara), bez wcześniejszego DR i bez zbędnego „X2 Y” na końcu. Dla każdego kejsu wszystkich 11 RZP lista do 7 ruchów pokrywa się dokładnie z danymi drm doc.

Odtworzenie: `tools/build_data.sh` (wymaga modelu kostki `cube.py` – patrz `tools/tables.py`).

## Licencje
Kod: MIT. Wzorowane na drm doc (© 2025 Evan Brown, MIT, `third_party/drm_doc-LICENSE`). Scrambler: cubejs (© Petri Lehtinen, Ludovic Fernandez, MIT, `third_party/cubejs-LICENSE`).
