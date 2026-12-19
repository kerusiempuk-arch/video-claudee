# Lighter USB v2 (Drive 1pYpCvFKq6n30w9uj_FJl1WwGJ29PUsEO) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.66),    # senyap sebelum mula
    (13.35, 14.82),  # "ok?" + "nah" selepas "bermasalah"
    (19.30, 21.48),  # "Kalau nak buka, dekatlah" (ulangan pertama + 'dekatlah' tak jelas)
    (25.15, 25.45),  # bunyi "okay" pendek sebelum "Harga"
]
SRC_END = 28.65        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 20.85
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
    (8.78, W_(("tangan", 7.30, False), ("basah", 7.44, True))),
    (9.58, W_(("tak ada", 8.78, False), ("masalah", 8.98, True))),
    (10.96, W_(("Ini", 9.58, False), ("bermasalah", 9.96, True))),
    (12.56, W_(("Design", 10.96, False), ("lebih", 11.44, False), ("eksklusif", 11.74, True))),
    (13.60, W_(("lebih", 12.56, False), ("moden", 12.72, True))),
    (14.94, W_(("Ini", 13.60, False), ("yang", 13.66, False), ("biasa", 13.94, True))),
    (15.72, W_(("Kalau", 14.94, False), ("nak", 15.06, False), ("buka", 15.22, True))),
    (16.40, W_(("kita", 15.72, False), ("tolak", 15.96, True))),
    (17.32, W_(("ke", 16.22, False), ("belakang", 16.40, True))),
    (18.42, W_(("dia", 17.32, False), ("akan", 17.42, False), ("menyala", 17.62, True))),
    (19.36, W_(("Harga", 18.42, False), ("pun sangat", 18.60, False), ("murah", 18.92, True))),
    (20.12, W_(("Berminat?", 19.36, False))),
    (20.85, W_(("dapatkan", 20.12, False), ("di beg", 20.40, True), ("kuning", 20.50, True))),
]
HOOK = dict(end=5.45, y=100, kicker="lighter USB,", title="elektrik",
            options=[("Lighter biasa", "01"), ("Lighter USB", "02")], select_at=[1.14, 3.36])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.45, 10.90, "kelebihan", "1 / 3", "tahan angin & tangan basah"),
    (10.90, 14.88, "kelebihan", "2 / 3", "design eksklusif & moden"),
    (14.88, 18.30, "kelebihan", "3 / 3", "senang guna"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.38, 10.8, "udara berangin ✓", 50, 260, 2.0),
    (7.44, 10.8, "tangan basah ✓", 80, 340, -1.5),
    (11.74, 14.8, "eksklusif ✓", 50, 260, 2.0),
    (12.72, 14.8, "lebih moden ✓", 80, 340, -1.5),
    (15.96, 18.2, "tolak ke belakang", 50, 260, 2.0),
    (17.62, 18.2, "terus menyala ✓", 80, 340, -1.5),
]
CIRCLES = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=15.5, name="Lighter USB", points=["Tahan angin", "Tangan basah ✓", "Senang guna"]),
    dict(at=22.6, name="Lighter USB", points=["Design moden", "Tolak & menyala", "Cas USB"]),
]
PHOTOS = [  # gambar listing owner – (mula, tamat, fail, x, y, lebar, sudut); y≈1000 sebab CAPTION_Y 900
    (3.36, 5.40, "lighter_v2_assets/usb.jpg", 620, 990, 400, 3.0),         # "lighter USB"
    (6.38, 7.30, "lighter_v2_assets/windproof.jpg", 60, 990, 260, -2.5),   # "udara berangin"
    (11.74, 12.62, "lighter_v2_assets/slim.jpg", 370, 1000, 340, 2.5),     # "design lebih eksklusif"
    (12.72, 13.60, "lighter_v2_assets/moden.jpg", 430, 1000, 230, -2.5),   # "lebih moden"
    (15.96, 17.30, "lighter_v2_assets/tolak.jpg", 720, 990, 280, 3.0),     # "tolak ke belakang"
]
CTA = dict(title="murah", title_at=18.42, title_y=230, card_at=19.36, card_y=1460,
           card_label="Lighter USB", name="Lighter USB", tags="tahan angin · design moden · senang guna",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
