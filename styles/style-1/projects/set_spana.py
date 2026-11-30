# Set spana kombinasi 14 pcs (Drive 11ox9UrZaWgE0PsXShzFzbchLCsqTCn4f). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.65),    # cubaan pertama "kombinasi" tak habis
    (3.64, 5.38),    # ulangan "size, size"
    (8.55, 9.20),    # "okay,"
    (10.60, 11.35),  # "okay."
    (16.20, 18.05),  # "okay." + ulangan "dengan set,"
]
SRC_END = 27.5
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 18.33
CAPTION_Y = 680
CARD_Y = 1540        # beg spana rendah dalam frame — kad turun sikit
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.86, W_(("Combination", 0.05, True), ("range set", 0.94, False))),
    (3.22, W_(("daripada", 1.88, False), ("size 8", 2.64, True))),
    (4.38, W_(("sampai", 3.24, False), ("size 24", 3.60, True))),
    (5.78, W_(("14 pieces", 4.40, True), ("semua", 5.44, False))),
    (6.82, W_(("Siap", 5.80, False), ("bagi", 6.12, False), ("bag", 6.46, True))),
    (7.38, W_(("macam ni", 6.84, False))),
    (8.72, W_(("Supaya", 7.40, False), ("nampak", 8.16, False), ("lebih", 8.52, False))),
    (9.58, W_(("kemas", 8.74, True), ("lebih", 9.50, False))),
    (10.44, W_(("tersusun", 9.60, True))),
    (11.64, W_(("Dengan", 10.46, False), ("complete", 10.82, True), ("set", 11.20, True))),
    (11.94, W_(("macam ni", 11.40, False))),
    (13.22, W_(("senang", 11.96, True), ("nak buat", 12.40, False), ("kerja", 12.72, False))),
    (14.58, W_(("Barang", 13.24, False), ("heavy duty", 13.68, True))),
    (15.26, W_(("tak", 14.60, False), ("berkarat", 14.66, True))),
    (16.40, W_(("Berminat", 15.28, False), ("dengan", 15.78, False), ("set", 16.18, False))),
    (17.18, W_(("spana", 16.42, True), ("ni", 16.82, False))),
    (18.33, W_(("dapatkan", 17.20, False), ("di beg", 17.58, True), ("kuning", 17.80, True))),
]
HOOK = dict(end=5.80, y=100, kicker="wrench set spanner paling", title="lengkap",
            options=[("Size 8", "01"), ("Size 24", "02"), ("14 pieces", "03")], select_at=[2.64, 3.60, 4.40])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.80, 10.46, "kelebihan", "1 / 3", "siap dengan beg"),
    (10.46, 13.24, "kelebihan", "2 / 3", "complete set"),
    (13.24, 15.28, "kelebihan", "3 / 3", "heavy duty"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.46, 10.40, "siap bag", 50, 260, 2.0),
    (8.74, 10.40, "kemas", 80, 340, -1.5),
    (9.60, 10.40, "tersusun ✓", 110, 420, 1.5),
    (11.20, 13.20, "complete set", 50, 250, 2.0),
    (11.96, 13.20, "senang buat kerja", 80, 320, -1.5),
    (13.68, 15.26, "heavy duty", 50, 250, 2.0),
    (14.66, 15.26, "tak berkarat ✓", 80, 320, -1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=2.6, name="Wrench Set Spanner", points=["14 pieces", "size 8–24", "tak berkarat"]),
    dict(at=13.2, name="Wrench Set Spanner", points=["heavy duty", "siap bag", "complete set"]),
]
BIG_WORDS = []
CTA = dict(title="lengkap", title_at=15.28, title_y=230, card_at=15.60, card_y=1180,
           card_label="Wrench Set Spanner", name="Wrench Set Spanner", tags="14 pcs · size 8–24 · tak berkarat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
