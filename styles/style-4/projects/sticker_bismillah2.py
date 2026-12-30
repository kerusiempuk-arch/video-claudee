# Sticker Bismillah 2 (Drive 1YBbr1AEW1vL1PfGOTl_xNoJWA03HkiXD)
# Bunyi lain selepas "beg kuning" (20.2 s) disenyapkan – build guna raw_m.mp4:
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,19.98)'" -c:a aac -b:a 192k raw_m.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.92, 4.32),    # bunyi "ee" selepas "Muhammad"
    (11.22, 11.52),  # jeda berangin (tak dikesan auto) sebelum "pada cermin"
    (13.68, 14.32),  # bunyi pendek + angin selepas "dinding"
]

PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 18.96
HEAD_Y = 150          # langit kosong atas kepala
LABEL_Y = 46
CAPTION_Y = 1500      # bawah sticker (jangan tutup tulisan khat)
PHOTO = dict(at=18.2, crop=(0, 740, 1080, 820))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # atas rumput → kata kunci putih; (group_end, [(perkataan, mula, hijau?)])
    (0.72, [("Sticker", 0.00, False)]),
    (2.62, [("Bismillahirrahmanirrahim", 0.76, False)]),
    (3.88, [("Allah", 2.72, False), ("Muhammad", 3.00, False)]),
    (5.26, [("Sesuai", 3.98, False), ("ditampal", 4.56, False), ("pada", 5.06, False)]),
    (6.45, [("cermin", 5.30, False), ("kereta", 5.66, False)]),
    (7.66, [("Belakang", 6.62, False), ("kereta", 6.92, False)]),
    (8.74, [("dalam", 7.72, False), ("kereta", 7.88, False)]),
    (9.70, [("depan", 8.84, False), ("kereta", 9.06, False)]),
    (11.00, [("Ataupun", 9.76, False), ("di", 10.16, False), ("rumah", 10.32, False)]),
    (12.06, [("pada", 11.02, False), ("cermin", 11.32, False)]),
    (13.08, [("pada", 12.10, False), ("dinding", 12.36, False)]),
    (14.28, [("Warna", 13.20, False), ("sangat", 13.52, False), ("menarik", 13.76, True)]),
    (15.36, [("Dia", 14.32, False), ("lutsinar", 14.50, True)]),
    (16.78, [("Harga", 15.46, False), ("sangat", 15.92, False), ("murah", 16.32, True)]),
]
HOOK = dict(end=3.90, x=40, y=1172, kicker="Pelekat / sticker", title="Bismillah.", title_at=0.30,
            sub=[(G(("Allah", True), (" · ", False)), 2.72), (G(("Muhammad", True)), 3.00)])
LABELS = [  # (mula, tamat, teks)
    (3.98, 9.70, "sesuai untuk"),
    (9.76, 13.06, "ataupun rumah"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.56, 6.56, G(("Cermin ", False), ("kereta", True), (" ✓", False))),
    (6.62, 7.66, G(("Belakang ", False), ("kereta", True), (" ✓", False))),
    (7.70, 8.76, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (8.80, 9.70, G(("Depan ", False), ("kereta", True), (" ✓", False))),
    (10.16, 10.98, G(("Di ", False), ("rumah", True), (" ✓", False))),
    (11.02, 12.04, G(("Pada ", False), ("cermin", True), (" ✓", False))),
    (12.08, 13.08, G(("Pada ", False), ("dinding", True), (" ✓", False))),
]
PANELS = [
    dict(start=13.12, end=16.78, label="sticker ni", title=("Sangat", "menarik."),
         items=[(13.40, "01", G(("Warna", True), (" dia", False))),
                (14.50, "02", G(("Dia ", False), ("lutsinar", True))),
                (15.60, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=16.80, y=1325, kicker="CERMIN KERETA · RUMAH", name=[G(("Sticker", False)), G(("Bismillah", True))],
           desc=G(("Lutsinar", True), (". Harga sangat murah.", False)),
           button="Tekan beg kuning", button_at=16.86, photo_y=620)
COVERS = [  # at = masa ASAL
    dict(at=18.2, label="cermin kereta", kicker="Pelekat / sticker", name=[G(("Sticker", False)), G(("Bismillah", True))],
         points=[G(("Lutsinar", True)), G(("Kereta · ", False), ("rumah", True))], y=1290),
    dict(at=12.5, label="sesuai untuk rumah", kicker="Kereta · cermin · dinding", name=[G(("Sticker", False)), G(("Bismillah", True))],
         points=[G(("Harga ", False), ("sangat murah", True))], y=1290),
]
