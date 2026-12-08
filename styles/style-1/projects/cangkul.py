# Sekop (cangkul penggali lubang) (Drive 1VW2m3qFm0WcpRHac4lCQDPko6ITQvs__). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
REMOVE = [
    (24.12, 24.32),  # hembus nafas selepas "beg kuning"
]
SRC_END = 24.95
TAIL = 1.2
PUNCH_Y = 0.25
END = 19.67
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.02, W_(("Cangkul", 0.00, True), ("untuk", 0.72, False))),
    (1.94, W_(("nak", 1.02, False), ("gali", 1.20, False), ("lubang", 1.44, True))),
    (2.52, W_(("ataupun", 1.94, False), ("nak", 2.34, False))),
    (3.40, W_(("tanam", 2.52, False), ("pokok", 2.78, True))),
    (4.40, W_(("Tengok", 3.52, False), ("dekat", 3.86, True))),
    (5.30, W_(("Tengok", 4.50, False), ("besi", 4.80, False), ("dia", 5.16, False))),
    (6.30, W_(("tebal", 5.30, True))),
    (6.90, W_(("Memang", 6.36, False), ("susah", 6.56, False))),
    (7.80, W_(("nak", 6.90, False), ("bengkok", 7.06, True))),
    (8.40, W_(("Bahagian", 7.90, False), ("hujung", 8.00, False), ("dia", 8.26, False))),
    (9.40, W_(("tajam", 8.40, True))),
    (10.44, W_(("Ni", 9.46, False), ("kita", 9.58, False), ("nak", 9.80, False), ("pijak", 10.08, True))),
    (11.64, W_(("supaya", 10.44, False), ("dia", 11.04, False), ("masuk", 11.34, True))),
    (12.70, W_(("lagi", 11.64, False), ("dalam", 12.18, True))),
    (13.50, W_(("Jadi", 12.76, False), ("dia", 12.88, False), ("melengkung", 13.02, True))),
    (13.88, W_(("sikit", 13.50, False))),
    (14.62, W_(("Barang", 13.90, False), ("memang", 14.36, False))),
    (15.90, W_(("sangat", 14.62, False), ("berkualiti", 14.92, True))),
    (16.60, W_(("heavy duty", 15.92, True))),
    (17.36, W_(("Berminat", 16.66, False), ("dengan", 17.00, False))),
    (18.28, W_(("penggali", 17.36, False), ("lubang", 17.80, True), ("ni", 18.12, False))),
    (19.67, W_(("beg", 18.30, True), ("kuning", 18.52, True))),
]
HOOK = dict(end=4.40, y=100, kicker="sekop untuk", title="lubang",
            options=[("Gali lubang", "01"), ("Tanam pokok", "02")], select_at=[1.20, 2.52])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.50, 7.80, "kelebihan", "1 / 3", "besi tebal"),
    (7.90, 13.88, "kelebihan", "2 / 3", "hujung tajam"),
    (13.90, 16.60, "kelebihan", "3 / 3", "heavy duty"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (5.30, 7.70, "besi tebal ✓", 50, 250, 2.0),
    (7.06, 7.70, "susah bengkok ✓", 80, 320, -1.5),
    (9.46, 13.80, "hujung tajam ✓", 50, 250, 2.0),
    (10.08, 13.80, "pijak, masuk dalam", 80, 320, -1.5),
    (13.02, 13.80, "melengkung sikit", 110, 390, 1.5),
    (14.92, 16.50, "berkualiti ✓", 50, 250, 2.0),
    (15.92, 16.50, "heavy duty ✓", 50, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [(8.40, 9.40, "tajam", True)]
COVERS = [  # at = masa video ASAL
    dict(at=21.5, name="Sekop", points=["Besi tebal", "Hujung tajam", "Heavy duty"]),
    dict(at=14.0, name="Sekop", points=["Susah bengkok", "Pijak, masuk dalam", "Heavy duty"]),
]
CTA = dict(title="lubang", title_at=16.66, title_y=840, card_at=16.80, card_y=1180,
           card_label="Sekop", name="Sekop Hujung Tajam", tags="besi tebal · tajam · heavy duty",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))

# ---------- gambar produk dari owner (per-video; disuntik selepas build oleh cangkul_photos.py)
# (mula, tamat, fail dalam cangkul_assets/, x, y, lebar, sudut) – masa ikut video SELEPAS dipotong
PHOTOS = [
    (2.52, 4.40, "ladang.jpg", 610, 770, 400, 3.0),    # "tanam pokok"
    (5.30, 7.80, "tebal.jpg", 530, 770, 500, -2.5),    # "besi dia tebal"
    (10.08, 12.70, "pijak.jpg", 680, 770, 340, 3.0),   # "nak pijak supaya masuk lagi dalam"
    (14.92, 16.60, "kuat.jpg", 520, 770, 520, -2.5),   # "berkualiti, heavy duty"
]
EXTRA_SFX = [(a0, "pop", 0.55) for a0, *_ in PHOTOS]
