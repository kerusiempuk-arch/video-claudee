# Set penyapu + penyodok lipat (Drive 15ekB08yqGy6R_b4Bm4Tn5cIc4HoEGyoh)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.72),    # "Ah,"
    (2.85, 3.45),    # "okay"
    (6.15, 9.82),    # "okay, sekiranya terlekat, apa ni," (cubaan pertama)
    (19.05, 19.55),  # "nah"
]
SRC_END = 37.16
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.96
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.78, W_(("Sapu", 0.00, False), ("sampah", 0.28, True))),
    (1.74, W_(("di", 0.78, False), ("dalam", 1.04, False), ("rumah", 1.26, True))),
    (3.00, W_(("menggunakan", 1.74, False))),
    (3.96, W_(("penyapu", 3.00, True), ("ni", 3.66, False))),
    (5.12, W_(("Sekiranya", 4.04, False), ("terlekat", 4.60, False))),
    (6.10, W_(("rambut", 5.12, True), ("ke", 5.66, False))),
    (6.74, W_(("benda-benda", 6.18, True), ("yang", 6.56, False))),
    (7.56, W_(("panjang", 6.74, True), ("ke", 7.26, False))),
    (8.60, W_(("kita", 7.60, False), ("nak", 7.74, False), ("buang", 7.94, True))),
    (9.90, W_(("Ini", 8.74, False), ("penyodok", 8.84, True), ("dia ni", 9.28, False))),
    (10.76, W_(("Kita", 10.00, False), ("buat", 10.22, False), ("macam tu", 10.40, False))),
    (11.84, W_(("kita", 10.76, False), ("tarik", 11.04, True), ("saja", 11.40, False))),
    (12.70, W_(("Sangat", 11.90, False), ("senang", 12.10, True))),
    (13.96, W_(("sangat", 12.74, False), ("memudahkan", 13.00, True))),
    (15.40, W_(("Selepas", 14.00, False), ("guna", 14.32, False))),
    (16.28, W_(("kita", 15.44, False), ("klip", 15.88, True))),
    (17.20, W_(("macam ni", 16.28, False), ("saja", 16.70, False))),
    (17.90, W_(("Dan ini", 17.26, False), ("kita", 17.62, False))),
    (19.00, W_(("boleh", 17.90, False), ("lipat", 18.10, True))),
    (19.44, W_(("Jadinya", 19.04, False))),
    (20.56, W_(("menjimatkan", 19.44, True), ("ruang", 20.26, False))),
    (21.60, W_(("nampak", 20.56, False), ("lebih", 20.90, False), ("kemas", 21.14, True))),
    (22.56, W_(("Berminat", 21.70, False), ("dengan", 22.08, False))),
    (24.04, W_(("set", 22.56, False), ("penyapu", 22.82, True), ("ni", 23.38, False))),
    (END, W_(("klik", 24.10, False), ("beg", 24.24, True), ("ni", 24.58, False))),
]
HOOK = dict(end=3.96, y=100, kicker="set penyapu", title="kemas",
            options=[("Sapu sampah", "01"), ("Dalam rumah", "02")], select_at=[0.10, 1.04])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.96, 13.96, "kelebihan", "1 / 3", "senang buang rambut"),
    (13.96, 17.20, "kelebihan", "2 / 3", "klip selepas guna"),
    (17.20, 21.60, "kelebihan", "3 / 3", "boleh lipat"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (5.12, 11.80, "rambut ✓", 50, 260, 2.0),
    (6.74, 11.80, "yang panjang ✓", 80, 340, -1.5),
    (11.04, 11.80, "tarik saja ✓", 110, 420, 1.5),
    (15.88, 17.15, "klip macam ni ✓", 50, 250, 2.0),
    (18.10, 21.55, "boleh lipat ✓", 50, 260, 2.0),
    (19.44, 21.55, "jimat ruang ✓", 80, 340, -1.5),
    (20.56, 21.55, "nampak kemas ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(12.10, 13.90, "senang", True)]
COVERS = [  # at = masa video ASAL
    dict(at=33.3, name="Set Penyapu Lipat", points=["Senang buang rambut", "Boleh klip", "Jimat ruang"]),
    dict(at=17.0, name="Set Penyapu Lipat", points=["Tarik saja", "Sangat senang", "Nampak kemas"]),
]
CTA = dict(title="kemas", title_at=21.70, title_y=840, card_at=21.95, card_y=1180,
           card_label="Set Penyapu", name="Set Penyapu Lipat", tags="buang rambut · klip · lipat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
