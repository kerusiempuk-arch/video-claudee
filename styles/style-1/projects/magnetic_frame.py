# Magnetic frame gambar A4 (Drive 1HiD43DrxvL9T-eNeL9wEPUL7a-n3CQsL)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.40, 5.06),    # "okey" selepas "cantik"
    (7.75, 9.05),    # "haa" + "dah"
    (26.90, 29.38),  # "okey" + cubaan pertama "lebih menjimatkan kos"
    (20.04, 20.52),  # "ok" selepas "bermagnet"
]
SRC_END = 36.18
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 27.50
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}   # auto 0.31 terlalu cerah (dinding kuning pudar)
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.86, W_(("Nak", 0.00, False), ("letak", 0.58, False))),
    (2.02, W_(("gambar", 0.86, False), ("keluarga", 1.24, True))),
    (3.34, W_(("ataupun", 2.02, False), ("gambar", 2.46, False), ("sendiri", 2.76, True))),
    (4.60, W_(("sangat", 3.82, False), ("cantik", 3.92, True))),
    (5.46, W_(("Dengan", 4.70, False), ("adanya", 4.96, False))),
    (6.32, W_(("magnetic", 5.46, True), ("frame", 6.06, True))),
    (6.85, W_(("macam", 6.32, False), ("ni", 6.60, False))),
    (7.70, W_(("lagi", 6.85, False), ("senang", 7.16, True))),
    (9.00, W_(("lagi", 7.78, False), ("memudahkan", 7.90, True))),
    (9.88, W_(("Kalau", 9.05, False), ("sebelum", 9.34, False), ("ni", 9.64, False))),
    (11.64, W_(("frame", 9.88, False), ("gambar", 10.36, False), ("kayu", 11.08, True))),
    (12.95, W_(("ataupun", 11.64, False), ("besi", 12.42, True))),
    (14.40, W_(("Sekarang", 13.04, False), ("dia", 13.40, False), ("plastik", 13.58, True))),
    (14.88, W_(("saja", 14.04, False), ("tapi", 14.48, False), ("dia", 14.70, False))),
    (15.85, W_(("bermagnet", 14.88, True))),
    (16.90, W_(("Letak", 15.92, False), ("gambar", 16.20, False))),
    (18.20, W_(("ini", 16.96, False), ("saiz", 17.16, False), ("A4", 17.40, True))),
    (19.14, W_(("Letak", 18.26, False), ("gambar", 18.48, False))),
    (20.28, W_(("kita", 19.20, False), ("tutup", 19.76, True))),
    (21.65, W_(("Dia", 20.30, False), ("melekat", 20.48, True), ("sendiri", 21.12, True))),
    (23.10, W_(("Lebih", 21.76, False), ("menjimatkan", 22.00, True), ("kos", 22.70, True))),
    (24.62, W_(("design", 23.18, False), ("pun", 23.48, False), ("sangat", 23.76, False), ("menarik", 24.10, True))),
    (25.44, W_(("Berminat", 24.68, False), ("dengan", 25.04, False))),
    (26.62, W_(("magnetic", 25.44, True), ("frame", 26.00, True), ("ni", 26.30, False))),
    (27.50, W_(("dapatkan", 26.66, False), ("di beg", 26.98, True), ("kuning", 27.20, True))),
]
HOOK = dict(end=4.60, y=100, kicker="frame gambar", title="magnetik",
            options=[("Keluarga", "01"), ("Sendiri", "02")], select_at=[1.24, 2.76])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.60, 9.00, "kelebihan", "1 / 3", "lagi senang"),
    (9.00, 15.85, "kelebihan", "2 / 3", "plastik bermagnet"),
    (15.85, 24.62, "kelebihan", "3 / 3", "melekat sendiri"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.16, 8.95, "lagi senang ✓", 50, 250, 2.0),
    (7.90, 8.95, "lagi mudah ✓", 80, 330, -1.5),
    (11.08, 12.95, "frame kayu ✗", 50, 250, 2.0),
    (12.42, 12.95, "frame besi ✗", 80, 330, -1.5),
    (13.58, 15.80, "plastik ✓", 50, 250, 2.0),
    (14.88, 15.80, "bermagnet ✓", 80, 330, -1.5),
    (17.40, 21.70, "saiz A4 ✓", 50, 250, 2.0),
    (19.76, 21.70, "tutup saja", 80, 330, -1.5),
    (20.48, 21.70, "melekat sendiri ✓", 110, 410, 1.5),
    (23.18, 24.60, "design menarik ✓", 50, 250, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = [(22.00, 23.10, "jimat", True)]
COVERS = [  # at = masa video ASAL
    dict(at=35.0, name="Magnetic Frame", points=["Saiz A4", "Bermagnet", "Jimat kos"]),
    dict(at=17.0, name="Magnetic Frame", points=["Melekat sendiri", "Senang guna", "Design menarik"]),
]
CTA = dict(title="menarik", title_at=24.68, title_y=840, card_at=24.95, card_y=1460,
           card_label="Magnetic Frame", name="Magnetic Frame A4", tags="saiz A4 · bermagnet · jimat kos",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
