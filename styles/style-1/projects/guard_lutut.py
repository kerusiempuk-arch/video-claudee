# Guard Lutut (Drive 1-dPM9M-ZOK5ox0UyLIQ3W-UACUJZ255C) — Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 3.58),    # pembuka tak jelas "Tengok, dia akan melentik dengan sendiri. Nah,"
    (5.12, 5.42),    # "okay" selepas "guard lutut"
    (7.22, 7.47),    # "okay" sebelum "dia ada span"
    (9.30, 11.02),   # "aaa / okay"
    (13.15, 13.66),  # "okay"
    (17.40, 18.10),  # "atau apa?"
    (23.06, 24.70),  # "sebagai kabut," (mula semula) – simpan "sebagai guard tambahan"
    (26.46, 27.70),  # "okay"
]
SRC_END = 31.2
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 18.52
CAPTION_Y = 900       # duduk, produk dipegang di dada
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.68, W_(("Ini", 0.00, False), ("adalah", 0.20, False))),
    (1.50, W_(("guard", 0.70, True), ("lutut", 0.96, True))),
    (2.22, W_(("Yang", 1.56, False), ("spesialnya", 1.80, False))),
    (3.08, W_(("guard", 2.24, False), ("lutut", 2.44, False), ("ni", 2.82, False))),
    (3.42, W_(("Dia", 3.14, False), ("ada", 3.28, False))),
    (4.14, W_(("span", 3.44, True), ("tambahan", 3.74, True))),
    (4.86, W_(("kat", 4.16, False), ("dalam", 4.40, False), ("ni", 4.68, False))),
    (6.22, W_(("Pakai", 4.88, False), ("lebih", 5.40, False), ("yakin", 5.68, True))),
    (6.74, W_(("Yang", 6.26, False), ("selalu", 6.64, False))),
    (7.50, W_(("naik", 6.76, False), ("tangga", 7.00, True))),
    (8.26, W_(("turun", 7.52, False), ("tangga", 7.68, True))),
    (8.86, W_(("naik", 8.28, False), ("bukit", 8.44, True))),
    (9.68, W_(("turun", 8.88, False), ("bukit", 9.06, True))),
    (10.76, W_(("Untuk", 9.70, False), ("buat", 9.86, False), ("jogging", 10.00, True))),
    (11.90, W_(("buat", 10.78, False), ("jalan-jalan", 10.84, True))),
    (12.92, W_(("sangat", 11.92, False), ("sesuai", 12.04, True))),
    (13.48, W_(("Naik", 12.94, False), ("motor", 13.10, True))),
    (14.36, W_(("pun", 13.50, False), ("boleh", 13.76, True))),
    (16.12, W_(("Sebagai", 14.38, False), ("guard", 14.84, False), ("tambahan", 15.46, True))),
    (16.74, W_(("Berminat", 16.14, False), ("dengan", 16.48, False))),
    (17.72, W_(("guard", 16.76, False), ("lutut", 17.04, True), ("ni", 17.38, False))),
    (18.02, W_(("Dapatkan", 17.74, False))),
    (18.52, W_(("di", 18.04, False), ("beg", 18.14, True), ("kuning", 18.28, True))),
]
HOOK = dict(end=6.22, y=100, kicker="guard", title="lutut",
            options=[("Span tambahan", "01"), ("Pakai lebih yakin", "02")],
            select_at=[3.44, 5.40])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.26, 9.68, "kelebihan", "1 / 3", "naik turun tangga & bukit"),
    (9.70, 12.92, "kelebihan", "2 / 3", "jogging, jalan-jalan"),
    (12.94, 16.12, "kelebihan", "3 / 3", "naik motor pun boleh"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.00, 9.60, "tangga ✓", 50, 260, 2.0),
    (8.44, 9.60, "bukit ✓", 80, 340, -1.5),
    (10.00, 12.85, "jogging ✓", 50, 260, 2.0),
    (10.84, 12.85, "jalan-jalan ✓", 80, 340, -1.5),
    (13.10, 16.05, "naik motor ✓", 50, 260, 2.0),
    (15.46, 16.05, "guard tambahan ✓", 80, 340, -1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=29.4, name="Guard Lutut", points=["span tambahan", "naik tangga & bukit", "jogging"], text_up=-560),
    dict(at=4.0, name="Guard Lutut", points=["pakai lebih yakin", "jalan-jalan", "naik motor"], text_up=-560),
]
PHOTOS = [  # gambar listing owner (logo RIMBUN dipotong); carta saiz / ikon ciri / gym tak dipakai (fakta tak disebut)
    (0.70, 2.98, "guard_lutut_assets/produk.jpg", 660, 990, 260, 3.0),     # "guard lutut"
    (3.44, 4.86, "guard_lutut_assets/dalam.jpg", 580, 990, 420, -2.5),     # "span tambahan kat dalam"
    (6.76, 9.68, "guard_lutut_assets/bukit.jpg", 600, 990, 420, 2.5),      # "naik tangga … naik bukit"
    (10.00, 12.92, "guard_lutut_assets/jogging.jpg", 600, 990, 420, -2.5), # "jogging, jalan-jalan"
]
BIG_WORDS = []
CTA = dict(title="lutut", title_at=16.14, title_y=230, card_at=16.30, card_y=1460,
           card_label="Guard Lutut", name="Guard Lutut", tags="span tambahan · jogging · naik motor",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
