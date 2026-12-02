# Seluar kargo (Drive 1Av5INvCFY_L7ULDGal_pxwQpe8zakVGV)
REMOVE = [
    (0.00, 0.62),    # "aa"
    (1.70, 3.30),    # "okay" + "poket pun banyak" (diulang kemudian: "ada banyak poket")
    (5.62, 6.38),    # "okay, aa"
    (7.30, 7.92),    # gagap "un-" sebelum "untuk"
    (11.30, 12.04),  # "okay, aa"
    (14.42, 14.98),  # "aa"
    (17.40, 20.30),  # "okay ... aa"
    (24.46, 27.22),  # "dia ada pelbagai warna, ada pelbagai saiz" (ulang ayat awal)
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.77
HEAD_Y = 150
LABEL_Y = 46
PHOTO = dict(at=6.5, crop=(40, 830, 1000, 760))   # gambar produk (kad condong panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Seluar", 0.00, False), ("kargo", 0.40, True)]),
    (2.40, [("Ada", 1.18, False), ("pelbagai", 1.36, False), ("color", 1.78, True)]),
    (3.50, [("pelbagai", 2.50, False), ("saiz", 2.84, True)]),
    (4.40, [("Seluar", 3.58, False), ("ni", 3.74, False), ("untuk", 3.98, False)]),
    (5.65, [("aktiviti", 4.46, True), ("ataupun", 5.32, False)]),
    (6.60, [("kerja", 5.70, False), ("lasak", 5.98, True)]),
    (7.25, [("sangat", 6.42, False), ("sesuai", 6.68, True)]),
    (8.50, [("Nak", 7.30, False), ("berkebun", 7.38, True), ("boleh", 7.96, False)]),
    (9.65, [("untuk", 8.62, False), ("camping", 8.74, True), ("boleh", 9.18, False)]),
    (10.40, [("masuk", 9.72, False), ("hutan", 9.78, True)]),
    (11.35, [("panjat", 10.50, False), ("gunung", 10.74, True)]),
    (11.95, [("semua", 11.42, False), ("boleh", 11.54, True)]),
    (13.10, [("Ada", 12.02, False), ("banyak", 12.16, False), ("poket", 12.50, True)]),
    (14.40, [("Jadinya", 13.14, False), ("macam-macam", 13.66, False)]),
    (15.15, [("barang", 14.44, True), ("kita", 14.80, False), ("boleh", 15.04, False)]),
    (16.10, [("simpan", 15.20, True), ("dalam", 15.66, False), ("ni", 15.88, False)]),
]
HOOK = dict(end=3.45, x=40, y=110, kicker="Seluar untuk kerja lasak", title="kargo.", title_at=0.30,
            sub=[(G(("Pelbagai ", False), ("warna", True), (",", False)), 1.18),
                 (G(("pelbagai ", False), ("saiz", True), (".", False)), 2.50)])
LABELS = [  # (mula, tamat, teks) – pil mono kiri atas
    (3.58, 7.25, "seluar ni"),
    (7.30, 11.95, "boleh pakai"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)]) – satu baris besar di atas kepala
    (4.46, 7.25, G(("Kerja ", False), ("lasak", True))),
    (7.38, 8.70, G(("Berkebun", True), (" ✓", False))),
    (8.74, 9.70, G(("Camping", True), (" ✓", False))),
    (9.78, 10.45, G(("Masuk ", False), ("hutan", True), (" ✓", False))),
    (10.50, 11.40, G(("Panjat ", False), ("gunung", True), (" ✓", False))),
    (11.42, 11.97, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [
    dict(start=12.00, end=16.15, label="dalam seluar ni", title=("Banyak", "poket"),
         items=[(12.50, "01", "Banyak poket"), (14.44, "02", "Simpan barang"), (14.95, "03", G(("Pelbagai ", False), ("warna & saiz", True)))]),
]
CTA = dict(at=16.24, y=1150, kicker="KERJA LASAK", name=[G(("Seluar", False)), G(("Kargo", True))],
           desc=G(("Banyak poket. ", False), ("Pelbagai warna", True), (" · saiz.", False)),
           button="Tekan beg kuning", button_at=16.84)
COVERS = [  # at = masa video ASAL
    dict(at=9.0, label="kerja lasak", kicker="Banyak poket", name=[G(("Seluar", False)), G(("Kargo", True))],
         points=[G(("Pelbagai ", False), ("warna & saiz", True))]),
    dict(at=3.8, label="boleh pakai", kicker="Kerja lasak", name=[G(("Seluar", False)), G(("Kargo", True))],
         points=[G(("Berkebun · ", False), ("camping", True)), G(("Masuk hutan · ", False), ("panjat gunung", True))]),
]
