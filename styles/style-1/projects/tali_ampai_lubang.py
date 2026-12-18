# Tali ampai berlubang vs tali biasa (Drive 1Q09az0qtyf9n_t4AgW7gDYApv7itCn83). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.42),   # senyap pembuka
    (20.00, 20.45), # "okey"
]
SRC_END = 34.32       # selepas "beg kuning"
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.13
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.94, W_(("Dua-dua", 0.00, False), ("ni", 0.70, False))),
    (1.78, W_(("tali", 0.94, False), ("ampai", 1.24, True))),
    (2.70, W_(("kat", 1.78, False), ("rumah", 1.96, False), ("aku", 2.20, True))),
    (3.62, W_(("Ini", 2.90, False), ("tali", 3.20, False))),
    (4.54, W_(("yang", 3.62, False), ("biasa", 3.76, True), ("saja", 4.18, False))),
    (5.48, W_(("yang", 4.54, False), ("kebanyakan", 4.88, False))),
    (6.50, W_(("orang", 5.48, False), ("pakai", 5.72, True))),
    (7.72, W_(("Ini", 6.64, False), ("kelemahan", 6.80, True), ("dia", 7.44, False))),
    (8.72, W_(("bila", 7.72, False), ("pakai", 8.28, False))),
    (9.12, W_(("yang", 8.72, False), ("banyak", 8.90, True))),
    (10.14, W_(("dia", 9.12, False), ("akan", 9.42, False), ("mengelenduk", 9.60, True))),
    (11.02, W_(("dan", 10.14, False), ("hanger", 10.56, True))),
    (12.10, W_(("dia", 11.02, False), ("akan", 11.24, False), ("merapat", 11.40, True))),
    (13.10, W_(("Kalau", 12.16, False), ("ini", 12.44, True))),
    (14.02, W_(("pakai", 13.22, False), ("yang", 13.52, False), ("banyak", 13.62, True))),
    (14.66, W_(("dia", 14.02, False), ("tetap", 14.30, True))),
    (16.90, W_(("berada", 14.66, False), ("di", 15.24, False), ("tempat sama", 15.86, True))),
    (18.28, W_(("Sebabnya", 17.10, False), ("tali", 17.64, False), ("ni", 18.06, False))),
    (19.30, W_(("dia", 18.28, False), ("berlubang", 18.52, True))),
    (20.20, W_(("Bila", 19.32, False), ("macam", 19.54, False), ("ni", 19.82, False))),
    (21.06, W_(("pakaian", 20.26, False), ("akan", 20.76, False))),
    (22.10, W_(("lebih", 21.06, False), ("cepat", 21.32, False), ("kering", 21.60, True))),
    (22.92, W_(("berbanding", 22.18, False))),
    (23.80, W_(("yang", 22.92, False), ("ni", 23.36, True))),
    (25.12, W_(("Harga", 23.88, False), ("sangat", 24.16, False), ("murah", 24.50, True))),
    (25.58, W_(("Barang", 25.20, False))),
    (26.84, W_(("tali", 25.58, False), ("sangat", 26.12, False), ("kuat", 26.40, True))),
    (27.46, W_(("Berminat", 26.84, False))),
    (28.13, W_(("klik", 27.46, False), ("beg kuning", 27.62, True))),
]
HOOK = dict(end=6.50, y=100, kicker="tali ampai, apa", title="beza",
            options=[("Tali berlubang", "01"), ("Tali biasa", "02")], select_at=[1.24, 3.76])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (12.16, 16.90, "kelebihan", "1 / 3", "hanger tak bergerak"),
    (17.10, 23.80, "kelebihan", "2 / 3", "tali berlubang"),
    (23.88, 26.80, "kelebihan", "3 / 3", "murah dan kuat"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.90, 12.05, "pakaian banyak", 50, 260, 2.0),
    (9.60, 12.05, "mengelenduk ✗", 80, 340, -1.5),
    (11.40, 12.05, "hanger merapat ✗", 110, 420, 1.5),
    (13.62, 16.85, "pakaian banyak", 50, 260, 2.0),
    (14.30, 16.85, "tetap di tempat ✓", 80, 340, -1.5),
    (18.52, 23.75, "berlubang ✓", 50, 260, 2.0),
    (21.32, 23.75, "cepat kering ✓", 80, 340, -1.5),
    (24.50, 26.10, "murah ✓", 50, 260, 2.0),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=32.4, name="Tali Ampai Berlubang", lines=["Tali Ampai", "Berlubang"], points=["tak merapat", "cepat kering", "sangat kuat"], text_up=-300),
    dict(at=19.2, name="Tali Ampai Berlubang", lines=["Tali Ampai", "Berlubang"], points=["hanger tetap di tempat", "cepat kering", "murah"], text_up=-260),
]
PHOTOS = [  # (mula, tamat, fail, x, y, lebar, sudut) – gambar listing dari owner
    (13.62, 16.85, "tali_ampai_lubang_assets/hanger.jpg", 640, 770, 380, 3.0),     # "pakai yang banyak, dia tetap berada di tempat sama"
    (18.52, 20.20, "tali_ampai_lubang_assets/berlubang.jpg", 540, 770, 500, -2.5), # "tali ni dia berlubang"
    (21.32, 23.75, "tali_ampai_lubang_assets/jemur.jpg", 560, 770, 480, 3.0),      # "pakaian akan lebih cepat kering"
    (26.12, 26.84, "tali_ampai_lubang_assets/kuat.jpg", 540, 770, 500, -2.5),      # "tali sangat kuat"
]
BIG_WORDS = [(26.12, 26.84, "kuat.", True)]
CTA = dict(title="murah", title_at=26.84, title_y=230, card_at=26.95, card_y=1180,
           card_label="Tali Ampai", name="Tali Ampai Berlubang", tags="tak merapat · cepat kering · kuat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
