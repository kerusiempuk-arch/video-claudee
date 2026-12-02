# Baju T-shirt hitam (Drive 1voD7MI5DUtorzLFN6-Fkt8omIjQVweza)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.92, 4.22),    # bunyi pendek (nafas)
    (4.48, 4.66),    # bunyi pendek
    (11.30, 12.06),  # "okay"
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 15.58
HEAD_Y = 150
LABEL_Y = 46
PHOTO = dict(at=11.0, crop=(20, 520, 1000, 800))   # baju dibentang penuh (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.55, [("Selesa", 0.00, True), ("dipakai", 0.68, False)]),
    (2.58, [("senang", 1.66, False), ("dicuci", 1.90, True)]),
    (3.66, [("Untuk", 2.62, False), ("simple-simple", 2.76, True)]),
    (4.40, [("santai-santai", 3.76, True)]),
    (5.08, [("jalan-jalan", 4.46, True)]),
    (5.88, [("lepak", 5.14, True), ("bersama", 5.40, False)]),
    (6.60, [("kawan-kawan", 5.82, False)]),
    (7.50, [("Sangat", 6.74, False), ("sesuai", 6.86, True)]),
    (8.10, [("ya", 7.44, False), ("baju", 7.54, False), ("ni", 7.90, False)]),
    (8.70, [("Tak", 8.22, False), ("panas", 8.36, True)]),
    (9.78, [("Material", 8.72, False), ("dia", 9.04, False), ("pun", 9.28, False), ("kuat", 9.44, True)]),
    (10.93, [("Dia", 9.86, False), ("elastik", 10.04, True), ("sikit", 10.68, False)]),
    (11.95, [("dia", 10.94, False), ("punya", 11.12, False), ("kain", 11.28, True), ("dia", 11.64, False)]),
]
HOOK = dict(end=2.58, x=40, y=110, kicker="Baju harian santai", title="T-shirt.", title_at=0.20,
            sub=[(G(("Selesa ", False), ("dipakai", True), (",", False)), 0.00),
                 (G(("senang ", False), ("dicuci", True), (".", False)), 1.66)])
LABELS = [  # (mula, tamat, teks)
    (2.62, 6.60, "sesuai untuk"),
    (6.74, 8.20, "baju ni"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.76, 3.72, G(("Simple", True), (" ✓", False))),
    (3.76, 4.42, G(("Santai", True), (" ✓", False))),
    (4.46, 5.10, G(("Jalan-jalan", True), (" ✓", False))),
    (5.14, 6.60, G(("Lepak ", False), ("kawan", True), (" ✓", False))),
    (6.74, 8.20, G(("Sangat ", False), ("sesuai.", True))),
]
PANELS = [
    dict(start=8.22, end=11.95, label="kain baju ni", title=("Kain", "selesa"),
         items=[(8.36, "01", "Tak panas"), (9.44, "02", "Material kuat"),
                (10.04, "03", G(("Elastik ", False), ("sikit", True)))]),
]
CTA = dict(at=12.02, y=1150, kicker="SANTAI & SELESA", name=[G(("Baju", False)), G(("T-shirt", True))],
           desc=G(("Tak panas. ", False), ("Senang dicuci", True), (".", False)),
           button="Tekan beg kuning", button_at=12.60)
COVERS = [  # at = masa ASAL
    dict(at=11.0, label="selesa dipakai", kicker="Tak panas", name=[G(("Baju", False)), G(("T-shirt", True))],
         points=[G(("Senang ", False), ("dicuci", True))]),
    dict(at=14.2, label="sesuai untuk", kicker="Santai & lepak", name=[G(("Baju", False)), G(("T-shirt", True))],
         points=[G(("Material ", False), ("kuat", True)), G(("Elastik ", False), ("sikit", True))]),
]
