# Tai Chi Wellness Patch – di meja rumah (Drive 1VXmlnt6G7mvaoBTSsvktqd0uWNFbh3fG)
# Produk sama pernah diedit (video lain): style-4 taichi_patch / _kebun / _langit, style-1 taichi_patch, style-2 taichi_patch_5pack / _padang
REMOVE = [
    (0.0, 0.10),
    (1.98, 2.96),    # "aa ni" (tergantung) sebelum "khas untuk kaum lelaki"
    (4.68, 4.97),    # "aa" melekat depan "mana"
    (9.52, 10.18),   # "okey" selepas "cara dia"
    (12.80, 13.92),  # "okey" + "haa" sebelum "ni dia seal"
    (15.36, 16.24),  # "buka" kedua (gagap), simpan "kita buka" pertama
    (18.55, 19.43),  # bunyi kertas + "haa" sebelum "dia bau"
    (20.10, 20.50),  # "haa" sebelum "herba"
    (21.68, 22.30),  # "okey"
    (30.56, 31.28),  # "okey" sebelum "ataupun"
    (34.92, 35.62),  # "okey" sebelum "Cara"
    (45.43, 45.80),  # "aa" sebelum "Kalau nak tahu"
    (48.62, 49.15),  # "aa" sebelum "perubahan"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25
# ---------- overlay – masa ikut video SELEPAS dipotong
END = 41.95
HEAD_Y = 1620         # duduk di meja, patch dipegang di dada → semua teks atas meja biru yang kosong
LABEL_Y = 1530
CAPTION_Y = 1760
TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 26px rgba(0,0,0,.85)"
PHOTO = dict(at=0.5, crop=(530, 850, 550, 420))   # bungkusan kuning
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.80, [("Tai", 0.10, True), ("Chi", 0.48, True)]),
    (1.86, [("Wellness", 0.82, False), ("Patch.", 1.32, False)]),
    (2.82, [("khas", 2.11, False), ("untuk", 2.31, True)]),
    (3.64, [("kaum", 2.62, False), ("lelaki,", 2.84, True)]),
    (4.62, [("mana", 3.66, False), ("yang", 3.96, False), ("rasa", 4.18, False), ("dah", 4.46, False)]),
    (5.60, [("lemah", 4.68, True), ("tu,", 5.02, False)]),
    (7.02, [("nak", 5.68, False), ("bertenaga", 5.95, True), ("balik.", 6.32, False)]),
    (8.12, [("Ini", 7.10, False), ("cara", 7.32, True), ("dia.", 7.62, False)]),
    (9.02, [("Kita", 8.16, False), ("tampal", 8.34, True), ("pada", 8.78, False)]),
    (10.48, [("pinggang", 9.04, True), ("belah", 9.62, False), ("belakang.", 9.94, False)]),
    (11.16, [("Ni", 10.50, False), ("dia", 10.68, False), ("seal,", 10.82, True)]),
    (11.84, [("kita", 11.20, False), ("buka", 11.46, True)]),
    (12.95, [("pelekat", 11.86, True), ("dia", 12.36, False), ("dulu.", 12.52, False)]),
    (14.28, [("Baru", 13.00, False), ("kita", 13.18, False), ("tampal.", 13.44, True)]),
    (15.16, [("Dia", 14.30, False), ("bau", 14.44, False), ("herba", 14.70, True)]),
    (15.96, [("macam", 15.18, False), ("tu.", 15.58, False)]),
    (21.36, [("untuk", 21.06, False)]),
    (22.30, [("nak", 21.38, False), ("pulihkan", 21.62, True)]),
    (23.26, [("tenaga", 22.34, True), ("balik.", 22.80, False)]),
    (24.00, [("ataupun", 23.28, False)]),
    (24.84, [("tampal", 24.02, True)]),
    (25.54, [("bahagian", 24.84, False), ("depan,", 25.18, True)]),
    (26.45, [("bawah", 25.56, False), ("pusat.", 25.84, True)]),
    (27.54, [("Cara", 26.48, False), ("masa", 26.96, False)]),
    (28.22, [("nak", 27.56, False), ("pakai:", 27.78, True)]),
    (29.35, [("sebelum", 28.24, False), ("tidur", 28.78, True)]),
    (30.20, [("dan", 29.40, False), ("selepas", 29.66, False), ("tidur", 29.94, True)]),
    (30.90, [("baru", 30.22, False), ("buka.", 30.42, True)]),
    (32.02, [("Satu", 30.92, False), ("patch", 31.40, False), ("ni", 31.60, False)]),
    (33.38, [("boleh", 32.04, False), ("guna", 32.26, False), ("banyak", 32.58, True), ("kali.", 32.84, True)]),
    (35.00, [("Harga", 33.42, False), ("sangat", 34.04, False), ("murah.", 34.38, True)]),
    (35.99, [("Kalau", 35.02, False), ("nak", 35.13, False), ("tahu", 35.33, False)]),
    (37.31, [("kepada", 36.01, False), ("kaum", 36.57, False), ("lelaki,", 36.75, True)]),
    (38.35, [("perubahan", 37.35, True), ("dia,", 37.99, False)]),
]
HOOK = dict(end=3.60, x=530, y=80, kicker="Wellness patch", title="Tai Chi.", title_at=0.1,
            sub=[(G(("Untuk ", False), ("lelaki", True), (".", False)), 2.28)])
LABELS = [  # (mula, tamat, teks)
    (7.10, 14.20, "cara guna"),
    (23.28, 26.38, "boleh juga"),
    (26.50, 30.86, "masa pakai"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.96, 5.58, G(("Rasa ", False), ("lemah?", True))),
    (5.68, 7.02, G(("Nak ", False), ("bertenaga?", True))),
    (8.20, 10.45, G(("Tampal ", False), ("pinggang", True))),
    (11.20, 12.90, G(("Buka ", False), ("pelekat", True))),
    (13.02, 14.25, G(("Baru ", False), ("tampal ✓", True))),
    (14.32, 15.90, G(("Bau ", False), ("herba", True))),
    (21.38, 23.24, G(("Pulihkan ", False), ("tenaga", True))),
    (24.02, 26.40, G(("Bawah ", False), ("pusat ✓", True))),
    (28.24, 29.35, G(("Sebelum ", False), ("tidur ✓", True))),
    (29.66, 30.88, G(("Lepas tidur, ", False), ("buka", True))),
    (31.00, 33.36, G(("Guna ", False), ("banyak kali", True))),
    (33.42, 34.95, G(("Harga ", False), ("murah ✓", True))),
    (36.57, 38.33, G(("Kaum ", False), ("lelaki.", True))),
]
PANELS = [
    dict(start=15.96, end=21.00, label="kegunaan", title=("Untuk", "lelaki."),
         items=[(16.16, "01", G(("Tingkatkan ", False), ("tenaga", True))),
                (17.52, "02", G(("Lancarkan ", False), ("darah", True))),
                (19.56, "03", G(("Lega ", False), ("sakit pinggang", True)))]),
]
CTA = dict(at=38.39, y=1385, photo_y=330, kicker="TENAGA LELAKI", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
           desc=G(("Guna banyak kali. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=38.98)
COVERS = [  # at = masa ASAL
    dict(at=0.5, y=1200, label="kaum lelaki", kicker="Untuk tenaga lelaki", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[]),
    dict(at=10.33, y=1200, label="cara guna", kicker="Tampal di pinggang", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[]),
]
