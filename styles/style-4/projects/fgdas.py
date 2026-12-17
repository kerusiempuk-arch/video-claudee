# FGDAS Laundry Detergent 3.2 kg (Drive 1ULHFGAfCmCwJ8qC5Hraa93hySy-2xhmv) – produk sama pernah diedit Style 2 (fgdas.py)
REMOVE = [
    (5.45, 5.95),    # "haa" sebelum "aku"
    (9.15, 10.98),   # "okey" + bunyi
    (13.95, 15.25),  # "okey" + bunyi pendek
    (19.62, 20.28),  # "okey" selepas "mesin basuh"
    (23.45, 26.98),  # "haa, berminat dengan sabun" (CTA tak habis) → simpan ambilan terakhir
]
SRC_END = 31.80
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.99
HEAD_Y = 800          # berdiri, kepala di atas frame, beg sabun dipegang paras pinggang
LABEL_Y = 46
PHOTO = dict(at=7.0, crop=(100, 880, 960, 720))
G = lambda *p: list(p)
CAPTIONS = [  # "daya penting" (2.06–2.82) tak jelas → tiada kapsyen
    (0.98, [("Bau", 0.02, False), ("wangi", 0.45, True)]),
    (1.95, [("bersih", 1.40, True)]),
    (4.28, [("bakteria", 3.00, True), ("mati", 3.96, False)]),
    (4.95, [("Aku", 4.34, False), ("menggunakan", 4.46, False)]),
    (5.75, [("sabun", 4.90, True), ("ni", 5.42, False)]),
    (6.20, [("Sabun", 5.90, False), ("ni", 6.14, False)]),
    (7.10, [("sangat", 6.24, False), ("murah", 6.54, True)]),
    (7.80, [("Berat", 7.34, False), ("dia", 7.62, False)]),
    (9.50, [("3.2", 7.82, True), ("kilogram", 8.84, False)]),
    (10.90, [("Sesuai", 9.64, False), ("untuk", 10.08, False), ("dapur", 10.36, True)]),
    (12.32, [("untuk", 11.70, False), ("cucian", 11.80, False)]),
    (13.30, [("mesin", 12.34, True), ("basuh", 12.66, True)]),
    (14.25, [("Nak", 13.38, False), ("guna", 13.44, False), ("senang", 13.74, True)]),
    (15.32, [("ada", 14.30, False), ("penutup", 14.50, True), ("ni", 15.14, False)]),
    (16.40, [("Kita", 15.42, False), ("tuang", 15.60, True), ("saja", 16.02, False)]),
]
HOOK = dict(end=4.30, x=40, y=620, kicker="FGDAS laundry detergent", title="Wangi.", title_at=0.30,
            sub=[(G(("Bau ", False), ("wangi", True), (", ", False), ("bersih", True), (",", False)), 1.40),
                 (G(("bakteria ", False), ("mati", True), (".", False)), 3.00)])
LABELS = [  # (mula, tamat, teks)
    (4.34, 7.20, "sabun ni"),
    (7.34, 9.60, "berat"),
    (9.64, 13.30, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.90, 7.20, G(("Sangat ", False), ("murah.", True))),
    (7.82, 9.60, G(("Berat ", False), ("3.2 kg.", True))),
    (10.36, 11.68, G(("Dapur", True), (" ✓", False))),
    (11.80, 13.30, G(("Mesin ", False), ("basuh", True), (" ✓", False))),
]
PANELS = [
    dict(start=13.38, end=16.40, label="nak guna", title=("Senang", "guna."),
         items=[(14.50, "01", "Ada penutup"), (15.60, "02", "Tuang saja"), (16.00, "03", G(("Bau ", False), ("wangi", True)))]),
]
CTA = dict(at=16.48, y=1150, kicker="LAUNDRY DETERGENT", name=[G(("Detergent", False)), G(("FGDAS", True))],
           desc=G(("Bau wangi. ", False), ("Bakteria mati", True), (" · 3.2 kg.", False)),
           button="Tekan beg kuning", button_at=17.00)
COVERS = [  # at = masa ASAL
    dict(at=8.2, y=1270, label="laundry detergent", kicker="3.2 KG · BAU WANGI", name=[G(("Detergent", False)), G(("FGDAS", True))],
         points=[G(("Bau ", False), ("wangi", True)), G(("Bakteria ", False), ("mati", True))]),
    dict(at=21.0, label="senang guna", kicker="ADA PENUTUP · TUANG SAJA", name=[G(("Detergent", False)), G(("FGDAS", True))],
         points=[G(("Ada ", False), ("penutup", True)), G(("Tuang ", False), ("saja", True))]),
]
