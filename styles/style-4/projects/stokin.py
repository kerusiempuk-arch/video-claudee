# Stokin (Drive 1QrKt8zfdjFHdf_V53n5ZZ2Y6jfEKoRep)
# Render akhir dihantar
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.55),    # "haa" ("s" stokin bermula 0.56)
    (5.00, 5.33),    # "haa" sebelum "nak pakai"
    (8.24, 8.63),    # "haa" sebelum "kalau"
    (12.40, 12.70),  # "haa" sebelum "macam"
]
TAIL = 1.5            # video pendek – butang CTA ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 14.68
HEAD_Y = 88              # kepala dekat atas + punch-in, tiada pil label
CAPTION_Y = 1560       # bawah stokin (stokin dipegang sampai ~1480)
PHOTO = dict(at=1.0, crop=(55, 690, 840, 638))   # semua warna stokin di dua tangan
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.06, [("Stokin", 0.00, True), ("ni", 0.54, False), ("bagi", 0.76, False)]),
    (1.84, [("ke", 1.08, False), ("anak", 1.24, False), ("sekolah", 1.38, True)]),
    (2.40, [("boleh.", 1.86, False)]),
    (3.58, [("Pakai", 2.48, False), ("sendiri", 2.60, False), ("jalan-jalan", 2.92, True)]),
    (4.02, [("boleh.", 3.60, False)]),
    (5.26, [("Nak", 4.05, False), ("pakai", 4.20, False), ("santai-santai", 4.50, True)]),
    (5.68, [("boleh.", 5.28, False)]),
    (6.30, [("Pakai", 5.70, False), ("kat", 5.82, False), ("rumah", 6.00, True)]),
    (6.90, [("pun", 6.32, False), ("boleh.", 6.52, False)]),
    (7.86, [("Kalau", 6.96, False), ("sejuk", 7.14, True), ("kaki,", 7.52, True)]),
    (8.90, [("pakai", 7.88, False), ("stokin", 8.20, True), ("ni.", 8.72, False)]),
    (10.36, [("Harga", 9.10, False), ("memang", 9.42, False), ("sangat", 9.72, False), ("murah.", 10.00, True)]),
    (11.28, [("Macam", 10.42, False), ("nak", 10.64, False), ("bagi", 10.78, False), ("free", 11.06, True)]),
    (12.48, [("saja", 11.30, False), ("harga", 11.60, False), ("stokin", 11.96, True), ("ni.", 12.36, False)]),
]
HOOK = dict(end=2.40, x=610, y=60, kicker="Harga sangat murah", title="Stokin.", title_at=0.0,
            sub=[(G(("Anak ", False), ("sekolah", True)), 1.24), (G(("boleh.", False)), 1.86)])
LABELS = [  # (mula, tamat, teks)
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.60, 4.00, G(("Jalan-jalan", True), (" ✓", False))),
    (4.05, 5.65, G(("Santai-santai", True), (" ✓", False))),
    (5.70, 6.90, G(("Kat ", False), ("rumah", True), (" ✓", False))),
    (6.96, 7.86, G(("Kaki ", False), ("sejuk?", True))),
    (7.88, 9.00, G(("Pakai ", False), ("stokin.", True))),
]
PANELS = [
    dict(start=9.05, end=12.48, label="harga stokin", title=("Sangat", "murah."),
         items=[(9.72, "01", G(("Harga ", False), ("sangat murah", True))),
                (10.42, "02", G(("Macam nak bagi ", False), ("free", True))),
                (11.10, "03", G(("Sekolah, jalan, ", False), ("rumah", True)))]),
]
CTA = dict(at=12.48, y=1190, kicker="HARGA SANGAT MURAH", name=[G(("Stokin", True))],
           desc=G(("Sekolah, jalan-jalan, santai – ", False), ("semua boleh", True), (".", False)),
           button="Tekan beg kuning", button_at=12.60)
COVERS = [  # at = masa ASAL
    dict(at=11.0, y=1255, label="harga murah", kicker="Macam nak bagi free", name=[G(("Stokin", True))],
         points=[G(("Sekolah & ", False), ("jalan-jalan", True)), G(("Santai kat ", False), ("rumah", True))]),
    dict(at=1.0, y=1210, label="stokin", kicker="Sangat murah", name=[G(("Stokin", True))],
         points=[G(("Anak sekolah ", False), ("boleh", True)), G(("Kaki sejuk? ", False), ("Pakai ni", True))]),
]
