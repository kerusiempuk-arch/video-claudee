# Sticker Bismillah – cermin kereta (Drive 1ipQD-P2P1Czp3ufR_01E5DsX6nsBQM-k)
# SUARA HUJUNG (owner setuju): "di beg kuning" asal tenggelam dalam bunyi angin (berpaling) → diganti sebutan owner dari
# video Paip singki fleksibel (id 1-8MzIwqtz2IqNgi-bLRygMId2j5RBzAJ): audio asal 0–30.14 s + klip bermula 9.06 s dalam
# 10 s terakhir video paip (panjang 0.68 s, gain ~0 dB, crossfade 20 ms, fade out 80 ms), selepas itu senyap.
# Build guna raw_fix.mp4 (video asal + audio ini), bukan raw.mp4.
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.96, 5.76),    # okay
    (11.33, 11.86),  # okay
    (12.70, 14.20),  # "sebagai tanda" (ambilan pertama)
    (20.72, 24.34),  # "kalau lekat kat belakang, orang ba…" (tergantung)
]
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.94
HEAD_Y = 150          # langit kosong atas kepala
LABEL_Y = 46
CAPTION_Y = 1500      # bawah sticker (jangan tutup tulisan khat)
PHOTO = dict(at=0.8, crop=(0, 640, 1080, 820))   # gambar produk (masa ASAL) – sticker penuh hujung ke hujung
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.62, [("Pelekat", 0.00, False), ("ataupun", 0.60, False), ("sticker", 1.00, True)]),
    (3.48, [("Bismillahirrahmanirrahim", 1.70, True)]),
    (4.32, [("Allah", 3.52, True), ("Muhammad", 3.82, True)]),
    (5.60, [("sesuai", 4.38, False), ("tampal", 4.90, False), ("pada", 5.42, False)]),
    (6.70, [("cermin", 5.62, True), ("kereta", 5.96, True)]),
    (7.78, [("Belah", 6.90, False), ("belakang", 7.14, True)]),
    (8.58, [("belah", 7.84, False), ("depan", 8.00, True)]),
    (9.32, [("belah", 8.66, False), ("dalam", 8.86, True)]),
    (10.18, [("Sangat", 9.38, False), ("menarik", 9.68, True)]),
    (11.74, [("sebagai", 10.18, False), ("tanda", 10.58, False), ("peringatan", 10.96, True)]),
    (12.95, [("sebelum", 11.74, False), ("kita nak", 12.14, False), ("drive", 12.64, True)]),
    (13.62, [("Ataupun", 13.06, False)]),
    (14.70, [("lekat kat", 13.70, False), ("rumah", 14.06, True), ("boleh", 14.34, False)]),
    (15.86, [("kat", 14.76, False), ("cermin", 14.86, True), ("pun boleh", 15.32, False)]),
    (17.08, [("Kalau", 15.92, False), ("lekat kat", 16.10, False), ("belakang", 16.66, True)]),
    (18.02, [("cermin", 17.08, False), ("kereta", 17.40, True)]),
    (19.28, [("orang", 18.20, False), ("belakang", 18.32, False), ("baca", 18.68, True)]),
    (19.84, [("kita", 19.36, False), ("dapat", 19.46, True)]),
    (20.58, [("dia pun", 19.88, False), ("dapat", 20.12, True)]),
]
HOOK = dict(end=4.32, x=40, y=1172, kicker="Pelekat / sticker", title="Bismillah.", title_at=0.30,
            sub=[(G(("Allah", True), (" · ", False)), 3.52), (G(("Muhammad", True)), 3.82)])
LABELS = [  # (mula, tamat, teks)
    (4.40, 9.30, "sesuai untuk"),
    (15.92, 20.56, "lekat belakang"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.40, 6.86, G(("Cermin ", False), ("kereta", True), (" ✓", False))),
    (6.90, 7.80, G(("Belah ", False), ("belakang", True), (" ✓", False))),
    (7.84, 8.62, G(("Belah ", False), ("depan", True), (" ✓", False))),
    (8.66, 9.32, G(("Belah ", False), ("dalam", True), (" ✓", False))),
    (14.76, 15.86, G(("Cermin ", False), ("pun boleh", True), (" ✓", False))),
    (18.20, 19.30, G(("Orang ", False), ("baca.", True))),
    (19.36, 19.84, G(("Kita ", False), ("dapat", True), (" ✓", False))),
    (19.88, 20.58, G(("Dia pun ", False), ("dapat", True), (" ✓", False))),
]
PANELS = [
    dict(start=9.38, end=14.70, label="sticker ni", title=("Sangat", "menarik."),
         items=[(10.58, "01", G(("Tanda ", False), ("peringatan", True))),
                (11.74, "02", G(("Sebelum ", False), ("drive", True))),
                (13.70, "03", G(("Rumah", True), (" pun boleh", False)))]),
]
CTA = dict(at=20.62, y=1230, kicker="CERMIN KERETA · RUMAH", name=[G(("Sticker", False)), G(("Bismillah", True))],
           desc=G(("Tanda ", False), ("peringatan", True), (" sebelum drive.", False)),
           button="Tekan beg kuning", button_at=20.85, photo_y=620)
COVERS = [  # at = masa ASAL
    dict(at=0.8, label="cermin kereta", kicker="Pelekat / sticker", name=[G(("Sticker", False)), G(("Bismillah", True))],
         points=[G(("Tanda ", False), ("peringatan", True)), G(("Kereta · ", False), ("rumah", True))], y=1130),
    dict(at=30.5, label="cermin kereta", kicker="Belakang · depan · dalam", name=[G(("Sticker", False)), G(("Bismillah", True))],
         points=[G(("Orang baca, ", False), ("kita dapat", True))], y=1195),
]
