# Beg canvas alat pertukangan (Drive 1AQERTSUo_8M7RP5i26R9KxzY2uBw-Pzw)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.24, 3.90),    # "okay"
    (9.38, 10.22),   # "okay"
    (19.66, 20.06),  # "okay"
    (20.96, 22.76),  # "aku buka" kurang jelas (owner) + "okay" ×2
    (26.86, 27.54),  # "okay"
    # (mula, tamat),  # "aaa" / "okay" / ulangan pertama / ayat tak habis
]
SRC_END = 32.95        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.5         # tiada muka — punch-in ke tengah (produk)

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.21            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760); muka rendah dalam frame -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.10, W_(("Nah,", 0.00, False), ("beg", 0.54, False), ("kanvas", 0.60, True))),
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
    (16.84, W_(("Sangat", 15.98, False), ("sesuai", 16.20, True))),
    (17.92, W_(("Beg", 17.00, False), ("ni", 17.10, False), ("untuk", 17.38, False))),
    (18.68, W_(("kerja-kerja", 17.88, False))),
    (19.46, W_(("heavy", 18.76, True), ("duty", 18.96, True))),
    (20.64, W_(("Ada", 19.60, False), ("pelbagai", 19.74, False), ("saiz", 20.16, True))),
    (21.84, W_(("Berminat", 20.80, False), ("dengan", 21.14, False), ("beg", 21.56, False))),
    (23.10, W_(("kanvas", 21.80, True), ("yang", 22.20, False), ("tebal ni", 22.44, True))),
    (24.21, W_(("Dapatkan", 23.18, False), ("di", 23.50, False), ("beg", 23.64, True), ("kuning", 23.78, True))),
]
HOOK = dict(end=8.9, y=100, kicker="beg kanvas, kain", title="tebal",
            options=[("Peralatan membaiki", "01"), ("Alat pertukangan", "02")], select_at=[3.06, 7.46])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.9, 11.80, "kelebihan", "1 / 3", "pemegang tali kuat"),
    (11.80, 16.86, "kelebihan", "2 / 3", "zip lancar"),
    (16.86, 20.72, "kelebihan", "3 / 3", "heavy duty"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (9.70, 11.75, "pemegang tali", 50, 250, 2.0),
    (11.36, 11.75, "sangat kuat ✓", 80, 320, -1.5),
    (13.60, 15.94, "zip lancar ✓", 50, 250, 2.0),
    (15.02, 15.94, "senang tutup", 80, 320, -1.5),
    (18.76, 20.68, "heavy duty", 50, 250, 2.0),
    (19.74, 20.68, "pelbagai saiz ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [(15.98, 16.84, "sesuai", True)]
COVERS = [  # at = masa video ASAL
    dict(at=32.3, name="Beg Kanvas", points=["kain tebal", "zip lancar", "heavy duty"]),
    dict(at=24.0, name="Beg Kanvas", points=["zip lancar", "pemegang kuat", "pelbagai saiz"]),
]
CTA = dict(title="tebal", title_at=20.80, title_y=230, card_at=21.1, card_y=1180,
           card_label="Beg Kanvas", name="Beg Kanvas", tags="kain tebal · zip lancar · heavy duty",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
