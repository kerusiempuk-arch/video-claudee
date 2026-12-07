# Portable Toilet, take 2 (Drive 1xMXcGlLL4uXDDr4IZWOZcEkAh9Q2zC52)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.16, 1.70),    # "okay"
    (9.62, 10.72),   # "okey"
    (11.74, 12.72),  # "okey"
    (14.62, 15.44),  # jeda + "baik"
    (17.64, 18.62),  # "okay"
    (24.12, 27.48),  # "okey?" + jeda + "nah"
    (31.20, 31.78),  # "okay"
]
SRC_END = 39.7        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.24             # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.30, W_(("Portable", 0.00, False), ("toilet", 0.66, True))),
    (1.94, W_(("Sesuai", 1.36, False), ("untuk", 1.60, False))),
    (2.54, W_(("orang", 1.94, False), ("yang", 2.16, False))),
    (3.90, W_(("dalam", 2.54, False), ("keuzuran", 2.82, True))),
    (5.30, W_(("Seperti", 3.98, False), ("orang", 4.26, False), ("tua", 4.46, True))),
    (6.36, W_(("orang", 5.34, False), ("sakit", 5.48, False), ("lutut", 5.84, True))),
    (7.24, W_(("ibu", 6.40, False), ("mengandung", 6.52, True))),
    (8.20, W_(("ataupun", 7.28, False), ("ibu", 7.54, False), ("baru", 7.96, False))),
    (9.12, W_(("lepas", 8.20, False), ("bersalin", 8.48, True))),
    (10.20, W_(("Kita", 9.18, False), ("tengok", 9.32, False), ("kat dalam", 9.62, False))),
    (11.02, W_(("Dia", 10.22, False), ("ada", 10.30, False), ("baldi", 10.46, True))),
    (11.90, W_(("kat", 11.06, False), ("dalam", 11.20, False), ("ni", 11.50, False))),
    (13.24, W_(("Kita", 12.14, False), ("nak guna", 12.34, False), ("boleh", 12.84, True))),
    (14.24, W_(("tak nak guna", 13.30, False), ("boleh", 13.92, True))),
    (15.14, W_(("Dia", 14.28, False), ("boleh", 14.42, False), ("buka", 14.62, True))),
    (16.20, W_(("Kalau", 15.18, False), ("tak nak", 15.38, False), ("guna", 15.70, False))),
    (16.86, W_(("kita", 16.22, False), ("letak", 16.34, False), ("ni", 16.70, False))),
    (18.16, W_(("kat atas", 16.88, False), ("lubang", 17.54, False), ("jamban", 17.88, True))),
    (19.12, W_(("rumah", 18.18, False), ("kita", 18.44, False), ("ni", 18.82, False))),
    (20.56, W_(("Ada", 19.14, False), ("tempat", 19.38, False), ("letak tangan", 19.80, True))),
    (21.26, W_(("tempat", 20.58, False), ("sandar", 20.72, True))),
    (22.12, W_(("tempat", 21.28, False), ("tisu", 21.54, True))),
    (22.92, W_(("Lagi", 22.16, False), ("satu", 22.38, False))),
    (24.04, W_(("dia", 22.96, False), ("tak", 23.06, False), ("licin", 23.28, True))),
    (24.78, W_(("anti-slip", 24.08, True))),
    (25.48, W_(("Berminat", 24.80, False), ("dengan", 25.12, False))),
    (26.46, W_(("tandas", 25.50, False), ("duduk", 25.86, True), ("ni", 26.20, False))),
    (28.24, W_(("dapatkan", 26.50, False), ("di beg", 26.72, True), ("kuning", 26.96, True))),
]
HOOK = dict(end=9.1, y=100, kicker="tandas mudah alih untuk", title="keuzuran",
            options=[("Orang tua", "01"), ("Sakit lutut", "02"), ("Ibu mengandung", "03")], select_at=[4.26, 5.34, 6.40])
SECTIONS = [
    (9.18, 15.18, "kelebihan", "1 / 3", "ada baldi, boleh buka"),
    (15.18, 19.14, "kelebihan", "2 / 3", "boleh letak atas jamban"),
    (19.14, 24.78, "kelebihan", "3 / 3", "selesa & anti-slip"),
]
STICKERS = [
    (10.46, 15.0, "ada baldi ✓", 50, 250, 2.0),
    (14.42, 15.0, "boleh buka ✓", 80, 320, -1.5),
    (17.54, 19.0, "atas jamban ✓", 50, 250, 2.0),
    (19.80, 22.1, "tempat letak tangan ✓", 560, 260, 2.0),
    (20.72, 22.1, "tempat sandar ✓", 620, 340, -1.5),
    (21.54, 22.1, "tempat letak tisu ✓", 590, 420, 1.5),
    (23.28, 24.0, "tak licin ✓", 700, 250, 2.0),
]
CIRCLES = []
BIG_WORDS = [(24.08, 24.76, "anti-slip", True)]
COVERS = [
    dict(at=37.0, name="Portable Toilet", points=["ada baldi", "tempat sandar", "anti-slip"]),
    dict(at=19.5, name="Portable Toilet", points=["ada baldi", "boleh buka", "atas jamban"]),
]
CTA = dict(title="keuzuran", title_at=24.80, title_y=840, card_at=24.80, card_y=1180,
           card_label="Portable Toilet", name="Portable Toilet", tags="ada baldi · tempat sandar · anti-slip",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
