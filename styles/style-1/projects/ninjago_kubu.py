# Ninjago Block Series – kubu/rumah + watak superhero (Drive 1XEPCOfKqX9PqNLnJUqf8dPCFYf3Zy3Lt)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.00, 2.40),    # bunyi pendek "ha"
    (6.80, 7.30),    # "siap"/"ha" pendek
    (12.75, 13.65),  # "okey"
    (18.25, 19.20),  # "okey. Baiklah"
    (22.72, 23.25),  # "okey"
    (30.30, 31.45),  # "berminat" (cubaan pertama)
]
SRC_END = 35.20        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 26.56             # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 900       # atas, paras dada (pilihan user); kena muka -> 700–760 (duduk: 760; berdiri + kerap tunduk lihat produk: 740); muka rendah dalam frame / duduk atas produk (kerusi) -> 900
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.90, [("Ninjago", 0.00, True), ("Block", 0.70, False), ("Series", 0.96, False)]),
    (2.66, [("Ini", 2.00, False), ("anak", 2.14, False), ("aku", 2.38, False)]),
    (3.62, [("buat", 2.66, False), ("macam", 2.96, False)]),
    (4.20, [("kubu", 3.62, True)]),
    (5.10, [("ataupun", 4.20, False), ("rumah", 4.60, True)]),
    (6.24, [("Dia", 5.18, False), ("gabungkan", 5.38, False)]),
    (7.62, [("dengan", 6.24, False), ("watak-watak", 6.92, False)]),
    (8.90, [("superhero", 7.62, True), ("lagi", 8.22, False)]),
    (10.40, [("Nampak", 9.02, False), ("lagi", 9.30, False), ("menarik", 9.50, True)]),
    (11.36, [("Dengan", 10.48, False), ("bagi", 10.74, False), ("benda", 11.02, False)]),
    (12.22, [("ini", 11.20, False), ("ke", 11.36, False), ("anak-anak", 11.48, False)]),
    (13.02, [("anak-anak", 12.30, False), ("akan", 12.62, False), ("lebih", 12.76, False)]),
    (13.58, [("kreatif", 13.02, True)]),
    (14.30, [("lebih", 13.58, False), ("fokus", 13.72, True)]),
    (15.14, [("Nak", 14.32, False), ("mengadap", 14.38, False)]),
    (15.76, [("telefon", 14.74, True), ("hari-hari", 15.14, False)]),
    (16.52, [("nak", 15.80, False), ("mengadap", 15.84, False)]),
    (17.60, [("TV", 16.16, True), ("hari-hari", 16.52, False)]),
    (18.86, [("Lagi", 17.70, False), ("membazir", 17.88, True), ("masa", 18.42, False)]),
    (20.44, [("dan", 18.86, False), ("kurang", 19.30, False), ("berfaedah", 19.64, True)]),
    (21.56, [("Berbanding", 20.44, False), ("dengan", 20.84, False), ("ini", 21.10, False)]),
    (22.44, [("anak-anak", 21.56, False), ("akan", 21.82, False), ("jadi", 22.00, False)]),
    (22.94, [("lebih", 22.20, False), ("kreatif", 22.44, True)]),
    (23.58, [("lebih", 22.94, False), ("fokus", 23.10, True)]),
    (24.30, [("Berminat", 23.58, False), ("dengan", 23.96, False)]),
    (25.06, [("Ninjago", 24.30, True)]),
    (26.00, [("Block", 25.06, False), ("Series", 25.34, False), ("ini", 25.68, False)]),
    (26.56, [("Klik", 26.00, False), ("beg", 26.10, True), ("kuning", 26.30, True)]),
]
HOOK = dict(end=10.40, y=100, kicker="ninjago block series", title="bina",
            options=[("Kubu", "01"), ("Rumah", "02"), ("Watak superhero", "03")],
            select_at=[3.62, 4.60, 7.62])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (10.40, 14.30, "kelebihan", "1 / 3", "anak lebih kreatif"),
    (14.30, 20.44, "kelebihan", "2 / 3", "tak membazir masa"),
    (20.44, 23.58, "kelebihan", "3 / 3", "berbanding telefon & TV"),
]
STICKERS = [
    (13.02, 14.25, "lebih kreatif ✓", 50, 260, 2.0),
    (13.72, 14.25, "lebih fokus ✓", 80, 340, -1.5),
    (14.74, 20.40, "telefon hari-hari ✗", 560, 260, 2.0),
    (16.16, 20.40, "TV hari-hari ✗", 640, 340, -1.5),
    (17.88, 20.40, "membazir masa ✗", 600, 420, 1.5),
    (22.44, 23.55, "lebih kreatif ✓", 50, 260, -2.0),
    (23.10, 23.55, "lebih fokus ✓", 80, 340, 1.5),
]
CIRCLES = []
COVERS = [
    dict(at=24.6, name="Ninjago Block Series", points=["lebih kreatif", "lebih fokus", "kubu & rumah"]),
    dict(at=11.5, name="Ninjago Block Series", points=["watak superhero", "lebih kreatif", "lebih fokus"], text_up=560),
]
PHOTOS = []
BIG_WORDS = []
YELLOW = (255, 200, 40, 255)
CTA = dict(title="kreatif", title_at=23.58, title_y=640, card_at=23.96, card_y=1460,
           card_label="Ninjago Block Series", name="Ninjago Block Series",
           tags="kreatif · fokus · menarik",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
