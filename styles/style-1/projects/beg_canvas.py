# Beg canvas alat pertukangan (Drive 1AQERTSUo_8M7RP5i26R9KxzY2uBw-Pzw)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.24, 3.90),    # "okay"
    (9.38, 10.22),   # "okay"
    (19.66, 20.06),  # "okay"
    (21.38, 21.74),  # "okay"
    (22.10, 22.76),  # "okay"
    (26.86, 27.54),  # "okay"
    # (mula, tamat),  # "aaa" / "okay" / ulangan pertama / ayat tak habis
]
SRC_END = 32.95        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.5         # tiada muka — punch-in ke tengah (produk)

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.99            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760); muka rendah dalam frame -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.10, W_(("Nah,", 0.00, False), ("beg", 0.54, False), ("canvas", 0.60, True))),
    (2.44, W_(("Sangat", 1.30, False), ("tebal", 1.44, True), ("kain dia", 1.84, False))),
    (3.70, W_(("Nak", 2.52, False), ("letak", 2.60, False), ("peralatan", 3.06, True))),
    (4.84, W_(("membaiki", 3.66, False), ("seperti", 4.36, False))),
    (6.30, W_(("spana", 4.82, True), ("ke", 5.50, False), ("apa semua", 5.80, False))),
    (7.30, W_(("Sangat", 6.46, False), ("sesuai", 6.68, True))),
    (8.92, W_(("Alat", 7.46, False), ("pertukangan", 7.78, True), ("ke", 8.60, False))),
    (9.72, W_(("Tengok", 9.10, False), ("dia punya", 9.26, False))),
    (10.92, W_(("pemegang", 9.70, True), ("tali dia", 10.20, False))),
    (11.70, W_(("Sangat", 11.02, False), ("kuat", 11.36, True))),
    (12.42, W_(("Zip", 11.86, True), ("dia pula", 11.96, False))),
    (13.40, W_(("Tengok", 12.70, False))),
    (14.70, W_(("Lancar", 13.60, True), ("Buka", 14.34, False))),
    (15.90, W_(("Tutup", 15.02, True))),
    (16.62, W_(("Buka", 15.96, True))),
    (17.60, W_(("Sangat", 16.66, False), ("sesuai", 16.98, True))),
    (18.70, W_(("Beg", 17.80, False), ("ni", 17.88, False), ("untuk", 18.12, False))),
    (19.42, W_(("kerja-kerja", 18.66, False))),
    (20.24, W_(("heavy", 19.54, True), ("duty", 19.74, True))),
    (21.40, W_(("Ada", 20.38, False), ("pelbagai", 20.52, False), ("saiz", 20.94, True))),
    (22.62, W_(("Berminat", 21.54, False), ("dengan", 21.92, False), ("beg", 22.30, False))),
    (23.86, W_(("canvas", 22.58, True), ("yang", 22.96, False), ("tebal ni", 23.22, True))),
    (24.99, W_(("Dapatkan", 23.96, False), ("di", 24.30, False), ("beg", 24.40, True), ("kuning", 24.54, True))),
]
HOOK = dict(end=8.9, y=100, kicker="beg canvas, kain", title="tebal",
            options=[("Peralatan membaiki", "01"), ("Alat pertukangan", "02")], select_at=[3.06, 7.46])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.9, 11.80, "kelebihan", "1 / 3", "pemegang tali kuat"),
    (11.80, 17.62, "kelebihan", "2 / 3", "zip lancar"),
    (17.62, 21.50, "kelebihan", "3 / 3", "heavy duty"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (9.70, 11.75, "pemegang tali", 50, 250, 2.0),
    (11.36, 11.75, "sangat kuat ✓", 80, 320, -1.5),
    (13.60, 16.62, "zip lancar ✓", 50, 250, 2.0),
    (15.02, 16.62, "senang tutup", 80, 320, -1.5),
    (15.96, 16.62, "senang buka", 110, 390, 1.5),
    (19.54, 21.45, "heavy duty", 50, 250, 2.0),
    (20.52, 21.45, "pelbagai saiz ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [(16.66, 17.60, "sesuai", True)]
COVERS = [  # at = masa video ASAL
    dict(at=24.0, name="Beg Canvas", points=["kain tebal", "zip lancar", "heavy duty"]),
    dict(at=31.5, name="Beg Canvas", points=["pemegang kuat", "pelbagai saiz"]),
]
CTA = dict(title="tebal", title_at=21.54, title_y=230, card_at=21.9, card_y=1180,
           card_label="Beg Canvas", name="Beg Canvas Alat", tags="kain tebal · zip lancar · heavy duty",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
