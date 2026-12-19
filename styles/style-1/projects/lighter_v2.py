# Lighter USB v2 (Drive 1pYpCvFKq6n30w9uj_FJl1WwGJ29PUsEO) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.66),    # senyap sebelum mula
    (9.78, 10.84),   # "udara berangin" ulangan kedua (owner sahkan) – buang ulangan
    (13.35, 14.82),  # "ok?" + "nah" selepas "bermasalah"
    (19.30, 21.48),  # "Kalau nak buka, dekatlah" (ulangan pertama + 'dekatlah' tak jelas)
    (25.15, 25.45),  # bunyi "okay" pendek sebelum "Harga"
]
SRC_END = 28.62        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 19.99
CAPTION_Y = 900       # duduk di meja – 680 kena mulut/dagu
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.10, W_(("Ini", 0.00, False), ("lighter", 0.56, False))),
    (2.20, W_(("yang", 0.90, False), ("biasa", 1.14, True))),
    (3.36, W_(("Ini", 2.20, False), ("lighter", 2.50, False))),
    (3.90, W_(("USB", 3.36, True))),
    (5.52, W_(("ataupun", 3.90, False), ("lighter", 4.40, False), ("elektrik", 4.72, True))),
    (5.92, W_(("Lighter", 5.52, False), ("ini", 5.72, False))),
    (7.30, W_(("udara", 5.92, False), ("berangin", 6.38, True))),
    (7.80, W_(("tangan", 7.30, False), ("basah", 7.44, True))),
    (8.72, W_(("tak ada", 7.80, False), ("masalah", 8.12, True))),
    (10.10, W_(("Ini", 8.72, False), ("bermasalah", 9.10, True))),
    (11.70, W_(("Design", 10.10, False), ("lebih", 10.58, False), ("eksklusif", 10.88, True))),
    (12.74, W_(("lebih", 11.70, False), ("moden", 11.86, True))),
    (14.08, W_(("Ini", 12.74, False), ("yang", 12.80, False), ("biasa", 13.08, True))),
    (14.86, W_(("Kalau", 14.08, False), ("nak", 14.20, False), ("buka", 14.36, True))),
    (15.54, W_(("kita", 14.86, False), ("tolak", 15.10, True))),
    (16.46, W_(("ke", 15.36, False), ("belakang", 15.54, True))),
    (17.56, W_(("dia", 16.46, False), ("akan", 16.56, False), ("menyala", 16.76, True))),
    (18.50, W_(("Harga", 17.56, False), ("pun sangat", 17.74, False), ("murah", 18.06, True))),
    (19.26, W_(("Berminat?", 18.50, False))),
    (19.99, W_(("dapatkan", 19.26, False), ("di beg", 19.54, True), ("kuning", 19.64, True))),
]
HOOK = dict(end=5.45, y=100, kicker="lighter USB,", title="elektrik",
            options=[("Lighter biasa", "01"), ("Lighter USB", "02")], select_at=[1.14, 3.36])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.45, 10.04, "kelebihan", "1 / 3", "tahan angin & tangan basah"),
    (10.04, 14.02, "kelebihan", "2 / 3", "design eksklusif & moden"),
    (14.02, 17.44, "kelebihan", "3 / 3", "senang guna"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.38, 9.94, "udara berangin ✓", 50, 260, 2.0),
    (7.44, 9.94, "tangan basah ✓", 80, 340, -1.5),
    (10.88, 13.94, "eksklusif ✓", 50, 260, 2.0),
    (11.86, 13.94, "lebih moden ✓", 80, 340, -1.5),
    (15.10, 17.34, "tolak ke belakang", 50, 260, 2.0),
    (16.76, 17.34, "terus menyala ✓", 80, 340, -1.5),
]
CIRCLES = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=9.0, name="Lighter USB", points=["Tahan angin", "Tangan basah ✓", "Senang guna"], text_up=-380),
    dict(at=22.8, name="Lighter USB", points=["Design eksklusif", "Tolak ke belakang", "Terus menyala"], text_up=-540),
]
PHOTOS = [  # gambar listing owner – (mula, tamat, fail, x, y, lebar, sudut); y≈1000 sebab CAPTION_Y 900
    (3.36, 5.40, "lighter_v2_assets/usb.jpg", 620, 990, 400, 3.0),         # "lighter USB"
    (6.38, 7.30, "lighter_v2_assets/windproof.jpg", 60, 990, 260, -2.5),   # "udara berangin"
    (10.88, 11.76, "lighter_v2_assets/slim.jpg", 370, 1000, 340, 2.5),     # "design lebih eksklusif"
    (11.86, 12.74, "lighter_v2_assets/moden.jpg", 430, 1000, 230, -2.5),   # "lebih moden"
    (15.10, 16.44, "lighter_v2_assets/tolak.jpg", 720, 990, 280, 3.0),     # "tolak ke belakang"
]
CTA = dict(title="murah", title_at=17.56, title_y=230, card_at=18.50, card_y=1460,
           card_label="Lighter USB", name="Lighter USB", tags="tahan angin · design moden · senang guna",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
