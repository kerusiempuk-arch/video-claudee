# Engine Degreaser (Drive 1wwoomEEFNCVSj5lgFeWhZtWuOfZi2WEn)
REMOVE = [
    (0.00, 1.32),    # "Ha ni," pembuka
    (3.86, 4.40),    # "okay"
    (6.56, 7.12),    # "okay,"
    (7.66, 8.74),    # "Ha ni," sebelum "engine degreaser"
    (9.98, 10.98),   # "Okay. Ha"
    (16.50, 17.02),  # "Ha,"
    (19.60, 20.66),  # "Ha,"
    (21.50, 24.00),  # "Okay. Ha, okay"
]
SRC_END = 28.30       # buang bunyi pendek selepas "ni." akhir
TAIL = 1.5            # video pendek – butang CTA ≥ 2 s
PUNCH_Y = 0.5         # kebanyakan tiada muka (tangan + enjin)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.18
HEAD_Y = 165          # tiada muka
LABEL_Y = 46
PHOTO = dict(at=8.5, crop=(230, 420, 660, 500))   # botol (label ENGINE DEGREASER), masa ASAL
G = lambda *p: list(p)
CAPTIONS = [
    (0.44, [("Engine", 0.00, True), ("yang", 0.32, False)]),
    (1.16, [("dah", 0.44, False), ("kelodak,", 0.64, True)]),
    (1.98, [("yang", 1.16, False), ("berminyak", 1.36, True), ("tu,", 1.86, False)]),
    (2.56, [("cepat", 1.98, True), ("nak", 2.30, False)]),
    (3.30, [("cuci", 2.56, True), ("dia.", 3.00, False)]),
    (4.10, [("Senang", 3.46, True), ("saja.", 3.66, False)]),
    (4.70, [("Pakai", 4.20, False), ("ini,", 4.30, False)]),
    (5.70, [("engine", 4.70, False), ("degreaser.", 4.96, True)]),
    (6.22, [("Mana", 5.74, False), ("yang", 5.86, False), ("dah", 6.06, False)]),
    (7.04, [("kelodak", 6.22, True), ("minyak", 6.60, False)]),
    (7.60, [("dah", 7.04, False), ("lama,", 7.18, True)]),
    (8.34, [("yang", 7.76, False), ("susah", 7.80, False), ("nak", 8.16, False)]),
    (9.10, [("tanggal", 8.34, True), ("tu.", 8.84, False)]),
    (10.06, [("Buat", 9.22, False), ("macam", 9.34, False), ("ni", 9.66, False), ("saja,", 9.82, True)]),
    (11.20, [("senang", 10.06, True), ("tanggal.", 10.54, False)]),
    (12.18, [("Minyak-minyak", 11.38, False), ("hitam", 11.76, True)]),
    (12.64, [("apa", 12.18, False), ("semua,", 12.34, False)]),
    (13.55, [("dia", 12.64, False), ("akan", 12.86, False), ("tanggal.", 13.02, True)]),
]
HOOK = dict(end=3.40, x=40, y=110, kicker="Enjin kereta", title="Degreaser.", title_at=0.0,
            sub=[(G(("Enjin ", False), ("kelodak", True)), 0.64),
                 (G((" · cepat ", False), ("cuci", True)), 1.98)])
LABELS = [  # (mula, tamat, teks)
    (4.20, 5.70, "pakai ini"),
    (5.74, 9.10, "masalah"),
]
HEADLINES = [
    (3.46, 4.15, G(("Senang ", False), ("saja.", True))),
    (4.20, 5.70, G(("Engine ", False), ("Degreaser", True))),
    (5.74, 7.60, G(("Minyak ", False), ("lama", True), (" ✗", False))),
    (7.76, 9.12, G(("Susah ", False), ("tanggal", True), (" ✗", False))),
    (9.22, 10.00, G(("Buat ", False), ("macam ni.", True))),
]
PANELS = [
    dict(start=10.06, end=13.55, label="engine degreaser", title=("Senang", "tanggal."),
         items=[(10.06, "01", G(("Kelodak ", False), ("lama", True))),
                (11.38, "02", G(("Minyak ", False), ("hitam", True))),
                (12.64, "03", G(("Semua ", False), ("tanggal", True)))]),
]
CTA = dict(at=13.62, y=1150, kicker="ENJIN BERSIH", name=[G(("Engine", False)), G(("Degreaser", True))],
           desc=G(("Kelodak & minyak hitam ", False), ("senang tanggal", True), (".", False)),
           button="Tekan beg kuning", button_at=14.86)
COVERS = [  # at = masa ASAL
    dict(at=27.0, label="enjin kereta", kicker="Enjin kelodak?", name=[G(("Engine", False)), G(("Degreaser", True))],
         points=[G(("Minyak hitam ", False), ("senang tanggal", True))]),
    dict(at=8.5, label="engine degreaser", kicker="Cepat cuci enjin", name=[G(("Engine", False)), G(("Degreaser", True))],
         points=[G(("Kelodak ", False), ("lama", True), (" tanggal", False))]),
]
