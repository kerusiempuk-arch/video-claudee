# Beg aluminium foil simpan sayur (Drive 1NLV8cdAoGBzlAPfPBy6fv_AaP7WC61ZA) — Style 1 (produk sama: beg_foil.py). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.95),    # "aa"
    (4.55, 5.35),    # "okey"
    (7.95, 9.75),    # "aa"
    (13.70, 15.95),  # "okey" + "aa"
    (16.60, 16.94),  # "aa"
    (24.80, 25.22),  # "okey"
]
SRC_END = 34.28
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 26.62
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}   # bilik dinding kuning

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.74, W_(("Beg", 0.00, False), ("untuk", 0.14, False))),
    (1.84, W_(("simpan", 0.74, False), ("sayur", 1.14, True))),
    (2.54, W_(("letak", 2.10, False), ("dalam", 2.28, False))),
    (3.44, W_(("peti", 2.54, True), ("sejuk", 2.80, True))),
    (4.46, W_(("Barang", 3.44, False), ("sayur", 4.20, True))),
    (6.00, W_(("cili", 4.46, True), ("ke", 5.20, False))),
    (7.10, W_(("lobak", 6.00, True), ("ke", 6.64, False))),
    (8.82, W_(("apa-apa", 7.10, False), ("sayur", 7.98, True))),
    (9.22, W_(("dia", 8.82, False), ("akan", 8.90, False), ("tahan", 8.96, True))),
    (9.98, W_(("lebih", 9.22, False), ("lama", 9.50, True))),
    (10.66, W_(("Nak", 9.98, False), ("buka", 10.04, True))),
    (11.62, W_(("macam tu", 10.66, False), ("saja", 10.96, False))),
    (12.80, W_(("Dia", 11.62, False), ("zip", 11.86, True), ("macam tu", 12.30, False))),
    (14.00, W_(("Lebih", 12.80, False), ("selamat", 13.12, True))),
    (14.42, W_(("Dia", 14.00, False), ("susah", 14.06, False))),
    (15.42, W_(("nak", 14.42, False), ("bocor", 14.60, True))),
    (15.84, W_(("Selain", 15.42, False), ("daripada", 15.64, False))),
    (16.74, W_(("nak simpan", 15.84, False), ("sayur", 16.24, True))),
    (17.76, W_(("nak simpan", 16.74, False), ("lauk-pauk", 17.14, True))),
    (18.58, W_(("pun", 17.76, False), ("boleh", 18.00, False))),
    (19.84, W_(("Dengan", 18.58, False), ("kita", 18.82, False), ("asingkan", 19.08, True))),
    (20.78, W_(("setiap", 19.84, False), ("jenis", 20.24, True))),
    (21.86, W_(("dalam", 20.78, False), ("satu", 20.98, False), ("beg ni", 21.38, False))),
    (22.72, W_(("dia", 21.86, False), ("lebih", 22.02, False), ("selamat", 22.18, True))),
    (23.68, W_(("lebih", 22.72, False), ("bersih", 22.82, True))),
    (24.48, W_(("Berminat", 23.68, False), ("dengan", 24.10, False))),
    (25.90, W_(("beg", 24.48, False), ("aluminium", 24.82, True), ("foil ni", 25.28, True))),
    (26.62, W_(("dapatkan", 25.90, False), ("di beg", 26.18, True), ("kuning", 26.34, True))),
]
HOOK = dict(end=8.82, y=100, kicker="beg simpan", title="sayur",
            options=[("Cili", "01"), ("Lobak", "02"), ("Apa-apa sayur", "03")], select_at=[4.46, 6.00, 7.10])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.82, 12.80, "kelebihan", "1 / 3", "tahan lebih lama"),
    (12.80, 15.42, "kelebihan", "2 / 3", "selamat, susah bocor"),
    (15.42, 23.68, "kelebihan", "3 / 3", "sayur & lauk-pauk"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (9.50, 12.76, "tahan lama ✓", 50, 260, 2.0),
    (10.04, 12.76, "senang buka ✓", 80, 340, -1.5),
    (11.86, 12.76, "zip ✓", 110, 420, 1.5),
    (13.12, 15.38, "lebih selamat ✓", 50, 250, 2.0),
    (14.60, 15.38, "susah bocor ✓", 80, 320, -1.5),
    (16.24, 23.64, "sayur ✓", 50, 260, 2.0),
    (17.14, 23.64, "lauk-pauk ✓", 80, 340, -1.5),
    (19.08, 23.64, "asing ikut jenis ✓", 110, 420, 1.5),
]
CIRCLES = []
PHOTOS = [  # guna semula gambar listing projek beg_foil.py (produk sama)
    (6.00, 8.78, "beg_foil_assets/lobak_sebelum_selepas.jpg", 560, 830, 420, -2.5), # "lobak … tahan lebih lama"
    (16.24, 18.56, "beg_foil_assets/beg_sayur_daging.jpg", 560, 830, 460, 2.5),     # "simpan sayur, lauk-pauk"
    (19.08, 21.84, "beg_foil_assets/tulis_label.jpg", 560, 830, 460, -2.5),         # "asingkan setiap jenis"
]
BIG_WORDS = []  # "bersih." @22.82 tutup muka (muka tinggi) -> dibuang, jadi tajuk CTA
COVERS = [  # at = masa video ASAL
    dict(at=32.0, name="Beg Aluminium Foil", points=["Tahan lama", "Susah bocor", "Lebih bersih"], text_up=-380),
    dict(at=20.0, name="Beg Aluminium Foil", points=["Simpan sayur", "Lauk-pauk", "Ada zip"], text_up=-380),
]
CTA = dict(title="bersih", title_at=23.68, title_y=840, card_at=23.90, card_y=1460,
           card_label="Beg Aluminium Foil", name="Beg Aluminium Foil", tags="tahan lama · susah bocor · bersih",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
