# Sekop (cangkul penggali lubang) (Drive 1VW2m3qFm0WcpRHac4lCQDPko6ITQvs__). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
REMOVE = [
    (3.97, 6.68),  # "nah, tengok dekat. nah" (owner: potong)
    (24.12, 24.32),  # hembus nafas selepas "beg kuning"
]
SRC_END = 23.95   # potong terus selepas "beg kuning" (owner)
TAIL = 0.0
PUNCH_Y = 0.25
END = 17.65
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.02, W_(("Sekop", 0.00, True), ("untuk", 0.72, False))),
    (1.94, W_(("nak", 1.02, False), ("gali", 1.20, False), ("lubang", 1.44, True))),
    (2.52, W_(("ataupun", 1.94, False), ("nak", 2.34, False))),
    (3.29, W_(("tanam", 2.52, False), ("pokok", 2.78, True))),
    (4.13, W_(("Tengok", 3.33, False), ("besi", 3.63, False), ("dia", 3.99, False))),
    (5.13, W_(("tebal", 4.13, True))),
    (5.73, W_(("Memang", 5.19, False), ("susah", 5.39, False))),
    (6.63, W_(("nak", 5.73, False), ("bengkok", 5.89, True))),
    (7.23, W_(("Bahagian", 6.73, False), ("hujung", 6.83, False), ("dia", 7.09, False))),
    (8.23, W_(("tajam", 7.23, True))),
    (9.27, W_(("Ni", 8.29, False), ("kita", 8.41, False), ("nak", 8.63, False), ("pijak", 8.91, True))),
    (10.47, W_(("supaya", 9.27, False), ("dia", 9.87, False), ("masuk", 10.17, True))),
    (11.53, W_(("lagi", 10.47, False), ("dalam", 11.01, True))),
    (12.33, W_(("Jadi", 11.59, False), ("dia", 11.71, False), ("melengkung", 11.85, True))),
    (12.71, W_(("sikit", 12.33, False))),
    (13.45, W_(("Barang", 12.73, False), ("memang", 13.19, False))),
    (14.73, W_(("sangat", 13.45, False), ("berkualiti", 13.75, True))),
    (15.43, W_(("heavy duty", 14.75, True))),
    (16.19, W_(("Berminat", 15.49, False), ("dengan", 15.83, False))),
    (17.11, W_(("penggali", 16.19, False), ("lubang", 16.63, True), ("ni", 16.95, False))),
    (17.65, W_(("beg", 17.13, True), ("kuning", 17.35, True))),
]
HOOK = dict(end=3.29, y=100, kicker="sekop untuk", title="lubang",
            options=[("Gali lubang", "01"), ("Tanam pokok", "02")], select_at=[1.20, 2.52])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.33, 6.63, "kelebihan", "1 / 3", "besi tebal"),
    (6.73, 12.71, "kelebihan", "2 / 3", "hujung tajam"),
    (12.73, 15.43, "kelebihan", "3 / 3", "heavy duty"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.13, 6.53, "besi tebal ✓", 50, 250, 2.0),
    (5.89, 6.53, "susah bengkok ✓", 80, 320, -1.5),
    (8.29, 12.63, "hujung tajam ✓", 50, 250, 2.0),
    (8.91, 12.63, "pijak, masuk dalam", 80, 320, -1.5),
    (11.85, 12.63, "melengkung sikit", 110, 390, 1.5),
    (13.75, 15.33, "berkualiti ✓", 50, 250, 2.0),
    (14.75, 15.33, "heavy duty ✓", 50, 320, -1.5),
]
CIRCLES = []
BIG_WORDS = [(7.23, 8.23, "tajam", True)]
COVERS = [  # at = masa video ASAL
    dict(at=21.0, name="Sekop", points=["Besi tebal", "Hujung tajam", "Heavy duty"]),
    dict(at=14.0, name="Sekop", points=["Susah bengkok", "Pijak, masuk dalam", "Heavy duty"]),
]
CTA = dict(title="lubang", title_at=15.49, title_y=840, card_at=15.63, card_y=1180,
           card_label="Sekop", name="Sekop Hujung Tajam", tags="besi tebal · tajam · heavy duty",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))

# ---------- gambar produk dari owner (per-video; disuntik selepas build oleh cangkul_photos.py)
# (mula, tamat, fail dalam cangkul_assets/, x, y, lebar, sudut) – masa ikut video SELEPAS dipotong
PHOTOS = [
    (2.52, 3.29, "ladang.jpg", 610, 770, 400, 3.0),    # "tanam pokok"
    (4.13, 6.63, "tebal.jpg", 530, 770, 500, -2.5),    # "besi dia tebal"
    (8.91, 11.53, "pijak.jpg", 680, 770, 340, 3.0),   # "nak pijak supaya masuk lagi dalam"
    (13.75, 15.43, "kuat.jpg", 520, 770, 520, -2.5),   # "berkualiti, heavy duty"
]
EXTRA_SFX = [(a0, "pop", 0.55) for a0, *_ in PHOTOS]
