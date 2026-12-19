# Beg telefon waterproof (Drive 1sWNupPGxBV8S_bywV_tTSl0ZZ4KpD_VY) — produk sama pernah: styles/style-4/projects/sarung_waterproof.py
# Bina: python3 -I styles/style-1/build.py work/v1/raw.mp4 styles/style-1/projects/beg_telefon_waterproof.py work/v1/hf
REMOVE = [
    (5.30, 5.85),    # "ah" sebelum "telefon memang"
    (10.45, 10.98),  # "okay" selepas "koyak"
    (22.40, 24.88),  # "okay" + jeda selepas "bawah saja"
]
SRC_END = 30.40
TAIL = 0.0
PUNCH_Y = 0.25
END = 22.94
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None   # YAVG 117 — tak gelap; cerah dinding kuning jadi pudar
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.20, W_(("Beg", 0.00, False), ("telefon", 0.38, False))),
    (1.78, W_(("waterproof", 1.22, True))),
    (2.60, W_(("hujan", 1.80, True))),
    (3.56, W_(("ribut", 2.62, True), ("apa", 3.08, False), ("semua", 3.12, False))),
    (4.44, W_(("Telefon", 3.60, False), ("memang", 4.06, False))),
    (5.46, W_(("takkan", 4.44, False), ("basah", 4.72, True))),
    (6.54, W_(("Selagi", 5.48, False), ("plastik", 6.00, False))),
    (7.22, W_(("ini", 6.54, False), ("tak", 6.68, True), ("koyak", 6.90, True))),
    (8.38, W_(("Ada", 7.24, False), ("butang", 7.56, True), ("dua", 8.12, True))),
    (9.44, W_(("lagi", 8.38, False), ("belah", 8.60, False), ("atas", 8.96, True))),
    (10.50, W_(("Jadinya", 9.46, False), ("telefon", 9.94, False))),
    (11.62, W_(("dia", 10.70, False), ("tak akan", 10.76, False), ("jatuh", 11.00, True))),
    (13.06, W_(("Dia", 11.66, False), ("tetap", 11.80, True), ("berada", 12.22, False), ("dalam", 12.50, False))),
    (14.12, W_(("Kalau", 13.10, False), ("nak", 13.26, False), ("charge", 13.52, True))),
    (14.90, W_(("tak payah", 14.16, True), ("nak", 14.48, False), ("buka", 14.62, False))),
    (15.90, W_(("butang", 14.90, False), ("ni", 15.36, False))),
    (16.74, W_(("Kita", 15.94, False), ("masuk", 16.14, False), ("kabel", 16.48, True))),
    (17.74, W_(("belah", 16.74, False), ("bawah", 16.96, True), ("saja", 17.36, False))),
    (18.62, W_(("Telefon", 17.78, False), ("dengan", 18.08, False))),
    (19.40, W_(("ada", 18.42, False), ("benda", 18.66, False), ("ni", 18.84, False))),
    (20.44, W_(("simpel", 19.44, True), ("saja", 19.96, False), ("ni", 20.18, False))),
    (21.60, W_(("Telefon", 20.48, False), ("lebih", 20.78, False), ("selamat", 20.98, True))),
    (22.16, W_(("Berminat", 21.64, False))),
    (22.94, W_(("dapatkan", 22.18, False), ("di beg", 22.44, True), ("kuning", 22.62, True))),
]
HOOK = dict(end=3.56, y=100, kicker="beg telefon", title="waterproof",
            options=[("Hujan", "01"), ("Ribut", "02")], select_at=[1.80, 2.62])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.56, 7.22, "kelebihan", "1 / 3", "takkan basah"),
    (7.22, 13.06, "kelebihan", "2 / 3", "butang belah atas"),
    (13.06, 17.74, "kelebihan", "3 / 3", "boleh charge"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.72, 7.18, "takkan basah ✓", 50, 250, 2.0),
    (6.68, 7.18, "selagi tak koyak", 80, 330, -1.5),
    (7.56, 13.00, "2 butang atas ✓", 50, 250, 2.0),
    (11.00, 13.00, "tak jatuh ✓", 80, 330, -1.5),
    (14.16, 17.70, "tak payah buka ✓", 50, 250, 2.0),
    (16.48, 17.70, "kabel bawah ✓", 80, 330, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []   # "simpel." y≈340 tutup mata (muka tinggi) — buang
COVERS = [  # at = masa video ASAL
    dict(at=29.5, name="Beg Telefon Waterproof", points=["Takkan basah", "Tak jatuh", "Boleh charge"], text_up=-720),
    dict(at=21.8, name="Beg Telefon Waterproof", points=["Hujan", "Ribut", "Lebih selamat"], text_up=-420),
]
CTA = dict(title="selamat", title_at=20.48, title_y=840, card_at=21.64, card_y=1460,
           card_label="Beg Telefon", name="Beg Telefon Waterproof", tags="waterproof · tak jatuh · boleh charge",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
