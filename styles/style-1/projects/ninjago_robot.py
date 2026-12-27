# Ninjago Block Series – robot penjaga (Drive 1cnJsQQiGZg8eWCjVCads8qRa4NF-1zLO)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.57),    # "ah" sebelum "tengok"
    (12.75, 13.12),  # "okay" sebelum "sangat menarik"
    (14.50, 14.79),  # "okay" sebelum "dengan menggunakan"
]
SRC_END = 36.38       # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.4         # muka hanya di awal & hujung; tengah video tangan + produk

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 31.03            # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 680       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)]) — masa SELEPAS potong
    (0.74, [("Tengok", 0.00, False), ("ada", 0.50, False)]),
    (1.64, [("robot", 0.74, True), ("penjaga", 1.14, True)]),
    (2.56, [("yang", 1.64, False), ("besar", 1.84, True)]),
    (3.46, [("Ada", 2.56, False), ("model", 3.06, False)]),
    (4.76, [("Super", 3.46, True), ("Heroes", 3.86, True)]),
    (5.40, [("Ini", 4.76, False), ("adalah", 4.86, False)]),
    (7.40, [("Ninjago", 5.40, True), ("Block", 6.22, True), ("Series", 6.46, True)]),
    (7.92, [("Anak aku", 7.40, False), ("baru", 7.72, False)]),
    (9.00, [("siapkan", 7.92, True), ("hari ini", 8.50, False)]),
    (9.94, [("Sekarang", 9.00, False), ("ini", 9.66, False)]),
    (10.98, [("dah", 9.94, False), ("lengkap", 10.26, True), ("dah", 10.66, False)]),
    (11.90, [("Sangat", 10.98, False), ("menarik", 11.48, True)]),
    (12.76, [("Dengan", 11.90, False), ("menggunakan", 12.14, False)]),
    (13.36, [("mainan", 12.76, False), ("block", 13.18, True)]),
    (13.90, [("macam", 13.36, False), ("ini", 13.74, False)]),
    (14.76, [("anak-anak", 13.90, False), ("akan", 14.50, False)]),
    (15.60, [("lebih", 14.76, False), ("fokus", 15.00, True)]),
    (16.72, [("lebih", 15.60, False), ("kreatif", 16.00, True)]),
    (17.06, [("Jadinya", 16.72, False)]),
    (17.86, [("pemikiran", 17.06, False), ("dia", 17.62, False)]),
    (18.78, [("untuk", 17.86, False), ("nak", 18.10, False), ("belajar", 18.30, True)]),
    (20.12, [("lagi", 18.78, False), ("memudahkan", 19.12, True)]),
    (20.96, [("Berbanding", 20.20, False)]),
    (21.62, [("dia asyik", 20.96, False), ("bagi", 21.32, False)]),
    (22.17, [("telefon", 21.62, True)]),
    (23.26, [("anak dia", 22.17, False), ("menghadap", 22.80, False)]),
    (24.28, [("TV", 23.26, True), ("itu", 23.62, False)]),
    (24.82, [("Baik", 24.28, False), ("beli", 24.48, False)]),
    (26.06, [("mainan", 24.82, False), ("macam", 25.42, False), ("ini", 25.64, False)]),
    (27.05, [("lebih", 26.06, False), ("bermanfaat", 26.28, True)]),
    (27.85, [("Berminat", 27.05, False), ("dengan", 27.50, False)]),
    (28.42, [("mainan", 27.85, False)]),
    (29.48, [("Ninjago", 28.42, True), ("Block", 29.18, True)]),
    (30.12, [("Series", 29.48, True), ("ini", 29.82, False)]),
    (31.03, [("dapatkan", 30.12, False), ("di beg", 30.52, True), ("kuning", 30.74, True)]),
]
HOOK = dict(end=7.10, y=100, kicker="mainan blok paling", title="menarik",
            options=[("Robot penjaga", "01"), ("Super Heroes", "02"), ("Ninjago Block Series", "03")],
            select_at=[0.74, 3.46, 5.40])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (7.10, 13.87, "kelebihan", "1 / 3", "siap & lengkap"),
    (13.87, 20.15, "kelebihan", "2 / 3", "fokus & kreatif"),
    (20.15, 26.99, "kelebihan", "3 / 3", "berbanding telefon & TV"),
]
STICKERS = [  # muka di kiri atas -> sticker ke kanan
    (7.92, 10.92, "siap hari ini ✓", 640, 260, 2.0),
    (10.26, 10.92, "dah lengkap ✓", 680, 340, -1.5),
    (15.00, 20.10, "lebih fokus ✓", 50, 260, 2.0),
    (16.00, 20.10, "lebih kreatif ✓", 80, 340, -1.5),
    (18.30, 20.10, "mudah belajar ✓", 110, 420, 1.5),
    (21.62, 26.94, "telefon ✗", 720, 260, 2.0),
    (23.26, 26.94, "TV ✗", 760, 340, -1.5),
    (26.28, 26.94, "bermanfaat ✓", 660, 420, 1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=36.1, name="Ninjago Block Series", points=["lebih fokus", "lebih kreatif", "lebih bermanfaat"], text_up=160),
    dict(at=18.6, name="Ninjago Block Series", points=["robot penjaga", "Super Heroes", "lebih kreatif"], text_up=-540),
]
PHOTOS = []
BIG_WORDS = [(11.48, 13.30, "menarik", True)]
# Latar hitam di belakang tajuk CTA: selepas build.py, tajuk dijadikan putih + bayang dalam <hf>/compositions/cta.html:
#   sed -i 's/id="ct-title" style="font-size:170px"/id="ct-title" style="font-size:170px;color:#fff;text-shadow:0 4px 26px rgba(0,0,0,.65),0 0 6px rgba(0,0,0,.45)"/' <hf>/compositions/cta.html
CTA = dict(title="menarik", title_at=26.99, title_y=840, card_at=28.42, card_y=1520,
           card_label="Ninjago Block Series", name="Ninjago Block Series",
           tags="fokus · kreatif · bermanfaat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
