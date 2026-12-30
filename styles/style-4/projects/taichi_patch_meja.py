# Tai Chi Wellness Patch – di meja rumah (Drive 1VXmlnt6G7mvaoBTSsvktqd0uWNFbh3fG)
# Produk sama pernah diedit (video lain): style-4 taichi_patch / _kebun / _langit, style-1 taichi_patch, style-2 taichi_patch_5pack / _padang
REMOVE = [
    (0.0, 0.10),
    (4.68, 4.97),    # "aa" melekat depan "mana"
    (9.52, 10.18),   # "okey" selepas "cara dia"
    (12.80, 13.92),  # "okey" + "haa" sebelum "ni dia seal"
    (15.36, 16.24),  # "buka" kedua (gagap), simpan "kita buka" pertama
    (18.55, 19.43),  # bunyi kertas + "haa" sebelum "dia bau"
    (20.10, 20.50),  # "haa" sebelum "herba"
    (21.68, 22.30),  # "okey"
    (30.56, 31.28),  # "okey" sebelum "ataupun"
    (34.92, 35.62),  # "okey" sebelum "Cara"
    (48.62, 49.15),  # "aa" sebelum "perubahan"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25
# ---------- overlay – masa ikut video SELEPAS dipotong
END = 42.92
HEAD_Y = 1620         # duduk di meja, patch dipegang di dada → semua teks atas meja biru yang kosong
LABEL_Y = 1530
CAPTION_Y = 1760
TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 26px rgba(0,0,0,.85)"
PHOTO = dict(at=0.5, crop=(530, 850, 550, 420))   # bungkusan kuning
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.80, [("Tai", 0.10, True), ("Chi", 0.48, True)]),
    (1.97, [("Wellness", 0.82, False), ("Patch.", 1.32, False)]),
    (2.00, [("Ini", 1.99, False), ("khas", 2.62, False), ("untuk", 2.88, True)]),
    (4.24, [("kaum", 3.22, False), ("lelaki,", 3.44, True)]),
    (5.22, [("mana", 4.26, False), ("yang", 4.56, False), ("rasa", 4.78, False), ("dah", 5.06, False)]),
    (6.20, [("lemah", 5.28, True), ("tu,", 5.62, False)]),
    (7.62, [("nak", 6.28, False), ("bertenaga", 6.55, True), ("balik.", 6.92, False)]),
    (8.72, [("Ini", 7.70, False), ("cara", 7.92, True), ("dia.", 8.22, False)]),
    (9.62, [("Kita", 8.76, False), ("tampal", 8.94, True), ("pada", 9.38, False)]),
    (11.08, [("pinggang", 9.64, True), ("belah", 10.22, False), ("belakang.", 10.54, False)]),
    (11.76, [("Ni", 11.10, False), ("dia", 11.28, False), ("seal,", 11.42, True)]),
    (12.44, [("kita", 11.80, False), ("buka", 12.06, True)]),
    (13.55, [("pelekat", 12.46, True), ("dia", 12.96, False), ("dulu.", 13.12, False)]),
    (14.88, [("Baru", 13.60, False), ("kita", 13.78, False), ("tampal.", 14.04, True)]),
    (15.76, [("Dia", 14.90, False), ("bau", 15.04, False), ("herba", 15.30, True)]),
    (16.56, [("macam", 15.78, False), ("tu.", 16.18, False)]),
    (21.96, [("untuk", 21.66, False)]),
    (22.90, [("nak", 21.98, False), ("pulihkan", 22.22, True)]),
    (23.86, [("tenaga", 22.94, True), ("balik.", 23.40, False)]),
    (24.60, [("ataupun", 23.88, False)]),
    (25.44, [("tampal", 24.62, True)]),
    (26.14, [("bahagian", 25.44, False), ("depan,", 25.78, True)]),
    (27.05, [("bawah", 26.16, False), ("pusat.", 26.44, True)]),
    (28.14, [("Cara", 27.08, False), ("masa", 27.56, False)]),
    (28.82, [("nak", 28.16, False), ("pakai:", 28.38, True)]),
    (29.95, [("sebelum", 28.84, False), ("tidur", 29.38, True)]),
    (30.80, [("dan", 30.00, False), ("selepas", 30.26, False), ("tidur", 30.54, True)]),
    (31.50, [("baru", 30.82, False), ("buka.", 31.02, True)]),
    (32.62, [("Satu", 31.52, False), ("patch", 32.00, False), ("ni", 32.20, False)]),
    (33.98, [("boleh", 32.64, False), ("guna", 32.86, False), ("banyak", 33.18, True), ("kali.", 33.44, True)]),
    (35.60, [("Harga", 34.02, False), ("sangat", 34.64, False), ("murah.", 34.98, True)]),
    (36.96, [("Kalau", 35.62, False), ("nak", 36.10, False), ("tahu", 36.30, False)]),
    (38.28, [("kepada", 36.98, False), ("kaum", 37.54, False), ("lelaki,", 37.72, True)]),
    (39.32, [("perubahan", 38.32, True), ("dia,", 38.96, False)]),
]
HOOK = dict(end=4.20, x=530, y=80, kicker="Wellness patch", title="Tai Chi.", title_at=0.1,
            sub=[(G(("Untuk ", False), ("lelaki", True), (".", False)), 2.88)])
LABELS = [  # (mula, tamat, teks)
    (7.70, 14.80, "cara guna"),
    (23.88, 26.98, "boleh juga"),
    (27.10, 31.46, "masa pakai"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.56, 6.18, G(("Rasa ", False), ("lemah?", True))),
    (6.28, 7.62, G(("Nak ", False), ("bertenaga?", True))),
    (8.80, 11.05, G(("Tampal ", False), ("pinggang", True))),
    (11.80, 13.50, G(("Buka ", False), ("pelekat", True))),
    (13.62, 14.85, G(("Baru ", False), ("tampal ✓", True))),
    (14.92, 16.50, G(("Bau ", False), ("herba", True))),
    (21.98, 23.84, G(("Pulihkan ", False), ("tenaga", True))),
    (24.62, 27.00, G(("Bawah ", False), ("pusat ✓", True))),
    (28.84, 29.95, G(("Sebelum ", False), ("tidur ✓", True))),
    (30.26, 31.48, G(("Lepas tidur, ", False), ("buka", True))),
    (31.60, 33.96, G(("Guna ", False), ("banyak kali", True))),
    (34.02, 35.55, G(("Harga ", False), ("murah ✓", True))),
    (37.54, 39.30, G(("Kaum ", False), ("lelaki.", True))),
]
PANELS = [
    dict(start=16.56, end=21.60, label="kegunaan", title=("Untuk", "lelaki."),
         items=[(16.76, "01", G(("Tingkatkan ", False), ("tenaga", True))),
                (18.12, "02", G(("Lancarkan ", False), ("darah", True))),
                (20.16, "03", G(("Lega ", False), ("sakit pinggang", True)))]),
]
CTA = dict(at=39.36, y=1385, photo_y=330, kicker="TENAGA LELAKI", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
           desc=G(("Guna banyak kali. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=39.95)
COVERS = [  # at = masa ASAL
    dict(at=0.5, y=1200, label="kaum lelaki", kicker="Untuk tenaga lelaki", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[]),
    dict(at=10.33, y=1200, label="cara guna", kicker="Tampal di pinggang", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[]),
]
