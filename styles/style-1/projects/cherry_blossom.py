# Lampu kelip-kelip Cherry Blossom solar (Drive 1_r0WW7JOOmbqE47Q8C_TOsPwm9ZsJlzY)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.50),    # "Ha"
    (7.20, 7.70),    # "Okay"
    (10.40, 12.05),  # "Ha" + jeda
    (13.50, 15.84),  # "Okay, ada banyak mode" (ulangan – simpan yang kedua dengan demo)
    (23.55, 23.86),  # "Ha"
    (27.70, 28.38),  # "Ha"
]
SRC_END = 42.5
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.19
CAPTION_Y = 900   # muka rendah dalam frame di hujung
CARD_Y = 1420
ZOOM = 0.04
# BRIGHTEN = "auto"   # footage malam – build.py ukur sendiri

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.88, W_(("Sekarang", 0.00, False), ("ni", 0.24, False), ("aku", 0.56, False))),
    (1.46, W_(("dah", 0.72, False), ("pasang", 0.90, True))),
    (2.08, W_(("lampu", 1.48, False), ("kelip-kelip", 1.70, True))),
    (3.14, W_(("kat", 2.10, False), ("pagar", 2.28, True), ("rumah", 2.58, False))),
    (4.34, W_(("Tapi", 3.16, False), ("aku", 3.60, False), ("nak", 3.94, False))),
    (5.08, W_(("lagi", 4.36, False), ("menarik", 4.58, True))),
    (6.18, W_(("aku", 5.10, False), ("nak", 5.36, False), ("tambah", 5.50, True))),
    (7.70, W_(("Ini", 6.20, False), ("lampu", 6.68, False), ("kelip-kelip", 7.10, False))),
    (8.58, W_(("Cherry", 7.72, True), ("Blossom", 8.06, True))),
    (10.04, W_(("Dia", 8.60, False), ("bentuk", 8.92, False), ("bunga", 9.22, True))),
    (11.28, W_(("Yang", 10.28, False), ("paling", 10.48, False), ("spesial", 10.74, True))),
    (12.92, W_(("tak payah", 11.30, False), ("sambung", 11.98, False), ("wire", 12.26, True))),
    (13.86, W_(("Dia", 12.94, False), ("menggunakan", 13.16, False))),
    (14.86, W_(("panel", 13.88, False), ("solar", 14.32, True))),
    (15.84, W_(("untuk", 14.88, False), ("cas", 15.40, True), ("dia", 15.58, False))),
    (16.66, W_(("Ada", 15.86, False), ("banyak", 16.14, False), ("mod", 16.46, True))),
    (17.76, W_(("Tengok", 16.68, False), ("aku", 17.02, False), ("tekan", 17.24, True))),
    (18.98, W_(("Tengok", 17.78, False), ("mod", 18.48, True), ("dia", 18.72, False))),
    (19.94, W_(("Sangat", 19.00, False), ("banyak", 19.58, True))),
    (21.24, W_(("pelbagai", 19.96, False), ("jenis", 20.42, True))),
    (22.38, W_(("Siang", 21.26, True), ("dia", 21.74, False), ("cas", 22.08, False))),
    (23.48, W_(("malam", 22.40, True), ("dia", 22.78, False), ("hidup", 23.10, False))),
    (24.30, W_(("Berminat", 23.50, False), ("dengan", 23.96, False))),
    (25.24, W_(("lampu", 24.32, False), ("kelip-kelip", 24.76, False))),
    (26.38, W_(("Cherry", 25.26, True), ("Blossom", 25.60, True), ("ni", 26.00, False))),
    (28.19, W_(("dapatkan", 26.40, False), ("di", 26.82, False), ("beg kuning", 26.94, True))),
]
HOOK = dict(end=8.6, y=100, kicker="pagar rumah lagi", title="menarik",
            options=[("Lampu biasa", "01"), ("Cherry Blossom", "02")], select_at=[1.48, 7.72])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.60, 10.06, "kelebihan", "1 / 3", "bentuk bunga"),
    (10.06, 15.86, "kelebihan", "2 / 3", "cas solar, tak perlu wire"),
    (15.86, 23.48, "kelebihan", "3 / 3", "banyak mod lampu"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (9.22, 10.0, "bentuk bunga", 50, 250, 2.0),
    (11.30, 15.8, "tak perlu wire ✓", 50, 250, 2.0),
    (14.32, 15.8, "panel solar", 80, 320, -1.5),
    (16.46, 21.2, "banyak mod", 50, 250, 2.0),
    (17.24, 21.2, "tekan", 80, 320, -1.5),
    (19.96, 21.2, "pelbagai jenis", 110, 390, 1.5),
    (21.26, 23.4, "siang cas", 50, 250, 2.0),
    (22.40, 23.4, "malam menyala ✓", 80, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [(10.48, 11.28, "spesial", True)]
COVERS = [  # at = masa video ASAL
    dict(at=40.0, name="Lampu Cherry Blossom", lines=["Lampu Cherry", "Blossom"], points=["cas solar", "tak perlu wire", "banyak mod"]),
    dict(at=12.5, name="Lampu Cherry Blossom", lines=["Lampu Cherry", "Blossom"], points=["bentuk bunga", "siang cas, malam menyala", "banyak mod"]),
]
CTA = dict(title="menarik", title_at=23.50, title_y=230, card_at=23.70, card_y=1560,
           card_label="Lampu Cherry Blossom", name="Lampu Cherry Blossom", tags="bentuk bunga · cas solar · banyak mod",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
