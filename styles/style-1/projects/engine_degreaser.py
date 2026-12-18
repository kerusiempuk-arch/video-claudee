# Engine Degreaser (Drive 1zDjM4H397AdnP8yTc1jFJ_0k_srxxUIP)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.60),    # "aa"
    (10.40, 11.66),  # "okay. nah,"
    (13.14, 13.84),  # jeda (bising latar)
    (16.95, 17.84),  # "okay"
    (19.18, 19.38),  # gagap "min-"
    (21.72, 23.08),  # "kalau kita," (ulang)
]
SRC_END = 38.55
TAIL = 0.0
PUNCH_Y = 0.4         # tangan + produk di tengah, muka hanya di hujung

END = 30.29
CAPTION_Y = 900       # hujung: muka rendah dalam frame, 680 kena mulut
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.56, W_(("Tengok", 0.00, False), ("bahagian", 0.70, False))),
    (2.80, W_(("engine", 1.56, True), ("kereta aku", 1.86, False))),
    (4.52, W_(("bahagian", 3.12, False), ("gearbox", 3.60, True), ("ni", 4.06, False))),
    (6.00, W_(("macam", 4.52, False), ("dah", 5.00, False), ("kelodak", 5.22, True))),
    (7.42, W_(("Aku", 6.14, False), ("nak", 6.30, False), ("cuci", 6.46, True))),
    (9.02, W_(("pakai", 6.96, False), ("engine", 7.74, False), ("degreaser", 8.26, True))),
    (10.40, W_(("Cara dia", 9.24, False), ("sangat", 9.50, False), ("senang", 9.86, True))),
    (11.74, W_(("Menggunakan", 10.64, False), ("brus", 11.32, True))),
    (12.34, W_(("yang", 11.60, False), ("diberi", 11.74, False))),
    (13.60, W_(("buat", 12.34, False), ("macam ni", 12.74, False), ("saja", 13.22, False))),
    (14.56, W_(("Cuci", 13.86, True), ("saja", 14.02, False))),
    (15.86, W_(("minyak", 14.56, False), ("hitam", 15.06, True))),
    (17.30, W_(("senang", 15.92, True), ("nak", 16.32, False), ("tanggal", 16.52, True))),
    (18.62, W_(("Kalau", 17.44, False), ("kita", 17.64, False), ("pakai", 17.92, False))),
    (19.60, W_(("air", 18.24, False), ("sabun", 18.62, True), ("saja", 19.12, False))),
    (20.54, W_(("yang", 19.82, False), ("kelodak", 20.08, True))),
    (21.60, W_(("yang", 20.54, False), ("pekat-pekat", 20.74, True), ("ni", 21.30, False))),
    (22.60, W_(("dia", 21.60, False), ("tak", 21.88, False), ("tanggal", 22.00, True))),
    (24.58, W_(("Tengok", 22.92, False), ("hasil", 23.60, True), ("dia", 24.06, False))),
    (26.16, W_(("Tengok", 24.62, False), ("dah", 25.08, False), ("berkilat", 25.34, True))),
    (26.92, W_(("sekejap", 26.16, True), ("saja", 26.58, False))),
    (28.14, W_(("Berminat", 26.92, False), ("dengan", 27.46, False))),
    (29.42, W_(("engine", 28.14, False), ("degreaser", 28.50, True), ("ni", 29.18, False))),
    (30.29, W_(("dapatkan", 29.42, False), ("di beg", 29.78, True), ("kuning", 30.06, True))),
]
HOOK = dict(end=6.04, y=100, kicker="engine & gearbox", title="kelodak",
            options=[("Bahagian engine", "01"), ("Gearbox", "02")], select_at=[1.56, 3.60])
SECTIONS = [
    (6.10, 15.88, "kelebihan", "1 / 3", "cara guna sangat senang"),
    (15.88, 22.80, "kelebihan", "2 / 3", "berbanding air sabun"),
    (22.80, 26.92, "kelebihan", "3 / 3", "hasil berkilat"),
]
STICKERS = [
    (10.64, 15.80, "guna brus ✓", 50, 260, 2.0),
    (13.86, 15.80, "cuci saja ✓", 80, 340, -1.5),
    (15.92, 22.70, "minyak hitam tanggal ✓", 50, 260, 2.0),
    (18.62, 22.70, "air sabun ✗", 80, 340, -1.5),
    (21.88, 22.70, "kelodak tak tanggal ✗", 110, 420, 1.5),
    (23.60, 25.30, "tengok hasil ✓", 50, 260, 2.0),
    (26.16, 26.88, "sekejap saja ✓", 50, 260, 2.0),
]
CIRCLES = []
COVERS = [
    dict(at=36.9, name="Engine Degreaser", points=["senang guna", "brus diberi", "berkilat"], text_up=-470),
    dict(at=9.6, name="Engine Degreaser", points=["cuci kelodak", "senang guna", "sekejap saja"], text_up=-540),
]
PHOTOS = []
BIG_WORDS = [(9.86, 10.60, "senang", True), (25.34, 26.12, "berkilat", True)]
CTA = dict(title="berkilat", title_at=26.92, title_y=200, card_at=27.46, card_y=1460,
           card_label="Engine Degreaser", name="Engine Degreaser", tags="senang guna · brus diberi · berkilat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
