# Set penyapu boleh senget + penyodok lipat (Drive 1UfAfL5IhL62RLMWW-Bu_9E8HvWlMuO8z)
# produk sama dengan styles/style-4/projects/penyapu_set.py & styles/style-2/projects/penyapu.py (video lain)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.01),    # "haa" sebelum "tengok"
    (6.12, 7.04),    # bunyi barang sebelum "kita boleh"
    (8.18, 10.24),   # "haa" ×2 + bunyi klik berus sebelum "kalau"
    (24.80, 25.08),  # "haa" sebelum "tengok"
    (38.88, 39.46),  # "okey" sebelum "penyodok ni"
    (45.42, 46.38),  # "okey" sebelum "simpan"
    (48.95, 49.76),  # "okey" sebelum "menjimatkan"
]
SRC_END = 54.52
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 41.39
CAPTION_Y = 680
CARD_Y = 1420
CAPTION_ACCENT = (255, 212, 59, 255)   # baju merah + seluar hitam
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.06, W_(("Tengok,", 0.02, False), ("aku sudah", 0.50, False))),
    (2.20, W_(("sapu", 1.08, True), ("kat", 1.96, False))),
    (3.90, W_(("atas lantai", 2.22, True), ("rumah aku", 2.92, False))),
    (4.84, W_(("Penyapu", 4.10, True), ("ni", 4.62, False))),
    (5.76, W_(("kita boleh", 4.86, False), ("senget", 5.36, True))),
    (6.60, W_(("Kalau", 5.78, False), ("buat", 5.96, False), ("macam ni", 6.14, False))),
    (7.62, W_(("kita nak", 6.64, False), ("sapu", 7.04, True))),
    (8.30, W_(("apa-apa", 7.64, False), ("yang", 8.12, False))),
    (9.46, W_(("melekat", 8.32, True), ("kat dinding", 8.68, True))),
    (10.90, W_(("Macam ni", 9.56, False), ("senang", 10.32, True))),
    (12.20, W_(("Sarang", 10.94, True), ("labah-labah", 11.10, True), ("ke", 11.78, False))),
    (13.14, W_(("habuk-habuk", 12.24, True), ("ke", 12.92, False))),
    (13.90, W_(("semua", 13.16, False), ("boleh", 13.42, True))),
    (15.10, W_(("Untuk nak", 13.92, False), ("lantai", 14.42, True))),
    (16.18, W_(("kita", 15.20, False), ("tegakkan", 15.46, True), ("balik", 15.82, True))),
    (17.10, W_(("macam tu", 16.20, False), ("saja", 16.72, False))),
    (17.90, W_(("Lepas tu", 17.14, False),)),
    (18.86, W_(("dia punya", 17.94, False), ("penyodok ni", 18.18, True))),
    (20.10, W_(("Tengok,", 18.88, False), ("dia macam", 19.32, False), ("sikat", 19.74, True))),
    (20.80, W_(("macam tu", 20.12, False),)),
    (22.40, W_(("Ada habuk", 20.84, True), ("melekat", 21.54, False), ("ke", 22.10, False))),
    (23.20, W_(("rambut", 22.48, True), ("ke", 22.82, False))),
    (24.84, W_(("ataupun", 23.24, False), ("sarang", 23.68, True), ("labah-labah", 24.16, True))),
    (26.60, W_(("Kita buat", 24.88, False), ("macam ni", 25.38, False), ("saja", 25.88, False))),
    (28.08, W_(("jadinya", 26.62, False), ("dia akan", 27.28, False), ("tertanggal", 27.58, True))),
    (29.34, W_(("masuk", 28.10, True), ("ke dalam", 28.40, False), ("penyodok ni", 28.70, True))),
    (30.20, W_(("Penyodok", 29.36, True), ("ni", 29.72, False))),
    (31.28, W_(("kita boleh", 30.22, False), ("lipat", 30.52, True), ("macam tu", 30.78, False))),
    (32.40, W_(("Kita nak", 31.30, False), ("simpan", 31.70, True))),
    (33.40, W_(("dan ini", 32.42, False), ("kita", 33.02, False))),
    (34.70, W_(("lekat", 33.44, True), ("saja", 33.86, False), ("kat situ", 34.08, False))),
    (35.48, W_(("Simpan,", 34.74, True), ("kita", 35.22, False))),
    (36.46, W_(("gantung", 35.50, True), ("ke ataupun", 36.04, False))),
    (37.08, W_(("kita", 36.48, False), ("letak", 36.72, True))),
    (38.24, W_(("Menjimatkan", 37.12, True), ("ruang", 37.74, True))),
    (39.14, W_(("Berminat", 38.26, False), ("dengan", 38.84, False))),
    (40.18, W_(("set", 39.16, True), ("penyapu", 39.40, True), ("ni", 39.90, False))),
    (41.39, W_(("dapatkan", 40.22, False), ("di beg", 40.52, True), ("kuning", 40.72, True))),
]
HOOK = dict(end=3.92, y=100, kicker="set", title="penyapu", title_color=(255, 255, 255),
            options=[("Sapu lantai", "01"), ("Sapu dinding", "02")], select_at=[1.08, 2.95])
SECTIONS = [
    (3.94, 13.88, "kelebihan", "1 / 4", "boleh senget, sapu dinding"),
    (13.90, 17.08, "kelebihan", "2 / 4", "tegakkan balik untuk lantai"),
    (17.10, 29.32, "kelebihan", "3 / 4", "penyodok macam sikat"),
    (29.34, 38.22, "kelebihan", "4 / 4", "lipat, jimat ruang"),
]
STICKERS = [
    (5.36, 7.00, "boleh senget ✓", 50, 260, 2.0),
    (8.68, 10.88, "sapu dinding ✓", 50, 260, 2.0),
    (11.10, 13.84, "sarang labah-labah ✓", 50, 260, 2.0),
    (12.24, 13.84, "habuk ✓", 80, 340, -1.5),
    (15.46, 17.04, "tegakkan balik ✓", 50, 260, 2.0),
    (19.74, 20.80, "macam sikat ✓", 50, 260, 2.0),
    (21.18, 26.60, "habuk ✓", 50, 260, 2.0),
    (22.48, 26.60, "rambut ✓", 80, 340, -1.5),
    (23.68, 26.60, "sarang labah-labah ✓", 50, 420, 1.5),
    (27.58, 29.26, "terus tertanggal ✓", 50, 260, 2.0),
    (30.52, 32.60, "boleh lipat ✓", 50, 260, 2.0),
    (33.44, 35.20, "lekat sekali ✓", 50, 260, 2.0),
    (35.50, 38.20, "boleh gantung ✓", 660, 260, 2.0),
    (37.12, 38.20, "jimat ruang ✓", 700, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [
    dict(at=53.4, text_up=-60, name="Set Penyapu", points=["boleh senget", "penyodok lipat", "jimat ruang"]),
    dict(at=30.2, text_up=-560, name="Set Penyapu", points=["penyodok macam sikat", "habuk tertanggal"]),
]
CTA = dict(title="jimat", title_at=38.26, title_y=840, title_color=(255, 255, 255), card_at=39.16, card_y=1520,
           card_label="Set Penyapu", name="Set Penyapu", tags="senget · lipat · gantung",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
