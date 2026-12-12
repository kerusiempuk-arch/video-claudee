# Portable Toilet v2 – cara guna (Drive 1ECXhT19S3nh4SUxfjnyBMsaDXIeICbC1) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# RAW = raw_blur.mp4 – plat kereta biru dikaburkan dengan tools/blur_plate_car.py:
#   --ref 34.0 --car 745,795,170,110 --plate 788,851,58,22 --plate-tpl 752,828,130,64
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.20, 3.62),    # jeda
    (6.38, 6.62),    # "ha"
    (8.02, 8.28),    # "ha"
    (13.95, 14.75),  # "okey"
    (18.93, 19.58),  # "okay"
    (24.88, 26.40),  # "Kalau tak nak." (ayat tak habis, ulang)
    (32.15, 34.50),  # "okay" + "harga sangat murah" (owner: buang)
    (38.36, 38.56),  # bunyi pendek sebelum "portable"
]
SRC_END = 41.80        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 30.31
CAPTION_Y = 900       # banyak bahagian duduk atas produk -> paras dada
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (2.04, W_(("Portable", 0.78, False), ("toilet", 1.24, True))),
    (3.30, W_(("tengok", 2.10, False), ("cara", 2.42, False), ("nak guna", 2.60, True))),
    (4.60, W_(("Buka", 3.64, True))),
    (5.70, W_(("duduk", 4.64, True), ("saja", 5.06, False), ("kat sini", 5.26, False))),
    (6.74, W_(("Dia", 6.00, False), ("sangat", 6.14, False), ("kuat", 6.42, True))),
    (7.98, W_(("Tempat", 6.76, False), ("letak tangan", 7.04, True), ("ada", 7.64, False))),
    (9.40, W_(("tempat", 8.02, False), ("sandar", 8.26, True), ("ada", 8.68, False))),
    (10.86, W_(("Bawah", 9.50, False), ("anti-slip", 9.86, True))),
    (11.80, W_(("Dia", 10.90, False), ("tak", 11.00, False), ("licin", 11.20, True))),
    (12.70, W_(("Di", 11.86, False), ("dalam", 12.04, False))),
    (13.48, W_(("dia", 12.72, False), ("ada", 12.80, False), ("baldi", 12.94, True))),
    (14.46, W_(("Kita", 13.52, False), ("nak guna", 13.74, False), ("boleh", 14.24, True))),
    (15.40, W_(("tak nak guna", 14.50, False), ("boleh", 15.06, True))),
    (16.44, W_(("Kalau", 15.46, False), ("nak guna", 15.64, False))),
    (17.80, W_(("pastikan", 16.48, False), ("sarung", 17.10, False), ("plastik", 17.42, True))),
    (18.58, W_(("dulu", 17.82, False), ("dalam ni", 18.02, False))),
    (20.22, W_(("Baru", 18.62, False), ("boleh", 18.96, False), ("guna", 19.66, True))),
    (21.18, W_(("Kalau", 20.26, False), ("tak nak guna", 20.44, True))),
    (22.20, W_(("letak", 21.68, False), ("terus", 21.96, True))),
    (23.40, W_(("atas", 22.42, False), ("lubang jamban", 22.66, True))),
    (23.94, W_(("rumah", 23.42, False), ("kita", 23.62, False))),
    (25.45, W_(("terus", 24.50, False), ("boleh", 24.72, False), ("guna", 24.92, True))),
    (26.99, W_(("Harga", 25.51, False), ("sangat", 26.01, False), ("berbaloi", 26.29, True))),
    (28.47, W_(("Berminat", 27.01, False), ("dengan", 27.61, False))),
    (29.63, W_(("portable", 28.49, False), ("toilet", 28.85, True), ("ni", 29.25, False))),
    (30.31, W_(("tekan", 29.65, False), ("beg kuning", 29.79, True), ("di bawah", 29.99, False))),
]
HOOK = dict(end=5.9, y=100, kicker="portable toilet · cara", title="guna",
            options=[("Buka", "01"), ("Duduk", "02")], select_at=[3.64, 4.64])
SECTIONS = [
    (5.95, 11.80, "kelebihan", "1 / 3", "kuat & tak licin"),
    (11.80, 20.22, "kelebihan", "2 / 3", "ada baldi"),
    (20.22, 25.45, "kelebihan", "3 / 3", "terus atas jamban"),
]
STICKERS = [
    (6.76, 11.7, "letak tangan ✓", 50, 260, 2.0),
    (8.02, 11.7, "tempat sandar ✓", 80, 340, -1.5),
    (9.86, 11.7, "anti-slip ✓", 110, 420, 1.5),
    (12.94, 15.4, "ada baldi ✓", 50, 250, 2.0),
    (17.10, 20.1, "sarung plastik dulu", 50, 250, 2.0),
    (18.96, 20.1, "baru boleh guna ✓", 80, 320, -1.5),
    (21.68, 25.4, "atas jamban rumah ✓", 50, 250, 2.0),
    (24.50, 25.4, "terus boleh guna ✓", 80, 320, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = [(6.14, 6.74, "kuat", True)]
COVERS = [
    dict(at=1.0, name="Portable Toilet", points=["sangat kuat", "ada baldi", "anti-slip"]),
    dict(at=26.0, name="Portable Toilet", points=["ada baldi", "tempat sandar", "tak licin"]),
]
CTA = dict(title="berbaloi", title_at=26.29, title_y=230, card_at=27.01, card_y=1460,
           card_label="Portable Toilet", name="Portable Toilet", tags="kuat · ada baldi · anti-slip",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
