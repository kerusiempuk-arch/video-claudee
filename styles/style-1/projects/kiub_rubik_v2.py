# Kiub rubik v2 – boleh laras skru (Drive 1CGQsiCKuJYIPrHCBvyDL_lEcJghMKstx)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.60),    # "okey" + senyap
    (2.30, 3.20),    # "ha tengok"
    (6.32, 7.12),    # "okey"
    (9.45, 10.45),   # "okey" + "ha"
    (21.02, 21.64),  # "okey / aa"
    (22.84, 23.52),  # "okey"
    (26.83, 27.56),  # "okey"
    (29.94, 30.58),  # "okey"
]
SRC_END = 34.20
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 23.14
CAPTION_Y = 740       # berdiri + kerap tunduk lihat kiub
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}   # bilik dinding kuning
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.74, W_(("Kiub", 0.04, False), ("rubik", 0.36, True))),
    (1.70, W_(("boleh", 0.74, False), ("pusing", 1.00, True))),
    (2.50, W_(("Kalau", 1.74, False), ("longgar", 1.98, True))),
    (3.84, W_(("kita", 2.52, False), ("boleh", 2.74, False), ("ketatkan", 2.98, True))),
    (4.84, W_(("Kita", 3.86, False), ("buka", 4.10, True), ("kat sini", 4.42, False))),
    (6.04, W_(("dia ada", 4.88, False), ("skru", 5.16, True), ("kat sini", 5.50, False))),
    (6.70, W_(("Mainan", 6.10, False), ("ini", 6.50, False))),
    (8.02, W_(("membuatkan", 6.72, False), ("anak-anak", 7.52, True))),
    (8.92, W_(("lebih", 8.04, False), ("kreatif", 8.30, True))),
    (10.34, W_(("Jadinya", 8.94, False), ("pemikiran", 9.38, False), ("dia", 10.02, False))),
    (11.54, W_(("untuk", 10.36, False), ("nak", 10.64, False), ("belajar ke", 10.88, True))),
    (12.50, W_(("lebih", 11.58, False), ("terfokus", 11.90, True))),
    (13.42, W_(("lebih", 12.56, False), ("senang", 12.80, True))),
    (14.52, W_(("Macam-macam", 13.44, True), ("boleh", 14.02, False), ("buat", 14.24, False))),
    (15.42, W_(("Aku", 14.56, False), ("baru", 14.88, False), ("dapat", 15.08, True))),
    (16.02, W_(("benda", 15.44, False), ("ni", 15.70, False))),
    (17.12, W_(("aku", 16.06, False), ("belum", 16.34, False), ("belajar lagi", 16.54, True))),
    (17.84, W_(("cara", 17.12, False), ("nak", 17.38, False), ("buat", 17.60, False))),
    (19.38, W_(("Susun", 17.88, False), ("setiap", 18.34, False), ("side ni", 18.88, True))),
    (20.24, W_(("satu", 19.40, True), ("colour", 19.72, True))),
    (21.06, W_(("Berminat", 20.26, False), ("dengan", 20.72, False))),
    (22.32, W_(("mainan", 21.08, False), ("kiub rubik", 21.52, True), ("ni", 22.06, False))),
    (23.14, W_(("dapatkan", 22.34, False), ("di beg", 22.60, True), ("kuning", 22.80, True))),
]
HOOK = dict(end=3.80, y=100, kicker="kiub rubik, boleh", title="ketatkan",
            options=[("Boleh pusing", "01"), ("Boleh ketatkan", "02")], select_at=[0.74, 2.74])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.84, 6.06, "kelebihan", "1 / 3", "ada skru, boleh ketatkan"),
    (6.10, 13.40, "kelebihan", "2 / 3", "anak-anak lebih kreatif"),
    (13.44, 20.24, "kelebihan", "3 / 3", "setiap side satu colour"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) – muka kiri atas -> sticker kanan
    (5.16, 6.04, "ada skru ✓", 50, 270, 2.0),
    (8.30, 13.36, "kreatif ✓", 700, 260, 2.0),
    (11.90, 13.36, "terfokus ✓", 680, 340, -1.5),
    (12.80, 13.36, "senang ✓", 700, 420, 1.5),
    (13.44, 17.80, "macam-macam ✓", 620, 260, 2.0),
    (19.40, 20.20, "satu colour ✓", 640, 590, -1.5),
]
CIRCLES = []
PHOTOS = [  # guna semula gambar listing owner (kiub_rubik_assets/)
    (0.10, 0.72, "kiub_rubik_assets/kiub.jpg", 620, 850, 370, 3.0),            # "kiub rubik" (kad hook tutup kiub di tangan)
    (0.74, 1.70, "kiub_rubik_assets/kiub_pusing.jpg", 620, 850, 370, -2.5),    # "boleh pusing"
    (4.10, 6.04, "kiub_rubik_assets/skru.jpg", 560, 290, 440, 2.5),            # "kita buka kat sini, ada skru"
    (7.52, 9.30, "kiub_rubik_assets/kanak_kanak.jpg", 610, 1430, 390, -2.5),   # "anak-anak lebih kreatif"
    (17.88, 20.20, "kiub_rubik_assets/warna.jpg", 580, 280, 440, 2.5),        # "susun setiap side satu colour"
]
BIG_WORDS = []
CTA = dict(title="kreatif", title_at=20.26, title_y=880, card_at=20.56, card_y=1460,
           card_label="Kiub Rubik", name="Kiub Rubik", tags="pusing · kreatif · fokus",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
COVERS = [  # at = masa video ASAL
    dict(at=33.0, name="Kiub Rubik", text_up=-480, points=["Boleh pusing", "Boleh ketatkan", "Lebih kreatif"]),
    dict(at=9.2, name="Kiub Rubik", text_up=-480, points=["Ada skru", "Boleh ketatkan", "Lebih fokus"]),
]
