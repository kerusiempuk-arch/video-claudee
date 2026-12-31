# Tali Ampaian Berlubang v2 (Drive 1gGoR8bzAAQxtRvlpueIjn6h2yB_Lp4Kf) — malam, bawah bumbung zink; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.46),    # senyap / bunyi awal
    (2.68, 2.97),    # "nah" sebelum "ini dia berlubang" ("ini" kekal)
    (4.44, 4.90),    # senyap
    (8.34, 8.82),    # bunyi latar antara "ini" dan "baju"
    (12.18, 12.62),  # bunyi pendek sebelum "kalau"
    (15.46, 15.86),  # senyap
    (24.86, 25.28),  # senyap sebelum "harga"
]
SRC_END = 30.15
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 25.56
CAPTION_Y = 1040      # muka rendah dalam frame (dagu ~950)
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju merah hati / latar biru → kuning

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.18, [("Tali", 0.14, False), ("ampaian", 0.55, True)]),
    (2.75, [("ini", 1.20, False), ("dia", 1.78, False), ("berlubang", 2.02, True)]),
    (3.60, [("Kalau", 2.80, False), ("yang", 3.04, False), ("ini", 3.30, False)]),
    (4.32, [("yang", 3.60, False), ("biasa", 3.82, True)]),
    (5.76, [("aku", 4.34, False), ("pakai", 4.52, False), ("tali lembu", 4.72, True), ("saja", 5.34, False)]),
    (6.72, [("Ini", 5.84, False), ("baju", 6.30, True)]),
    (7.54, [("pakaian", 6.72, False), ("banyak", 7.14, True)]),
    (8.54, [("dia", 7.60, False), ("akan", 7.78, False), ("mengelenduk", 8.00, True)]),
    (9.76, [("pakaian", 8.60, False), ("dia akan", 8.96, False), ("merapat", 9.22, True)]),
    (10.70, [("Kalau", 9.84, False), ("yang", 10.06, False), ("ini", 10.28, True)]),
    (12.06, [("walaupun", 10.72, False), ("pakaian", 11.04, False), ("banyak", 11.40, True)]),
    (13.24, [("hanger", 12.10, True), ("dia", 12.58, False), ("tetap", 12.80, True)]),
    (14.62, [("berada", 13.24, False), ("di tempat", 13.56, False), ("yang sama", 13.96, True)]),
    (16.36, [("Jadinya", 14.64, False), ("dia", 15.20, False), ("tak merapat", 15.36, True)]),
    (17.46, [("Pengaliran", 16.42, False), ("udara", 16.92, True)]),
    (18.50, [("lebih", 17.48, False), ("lancar", 17.76, True)]),
    (19.84, [("Jadinya", 18.52, False), ("pakaian", 19.30, False)]),
    (21.00, [("lagi", 19.86, False), ("cepat", 20.12, True), ("kering", 20.42, True)]),
    (22.14, [("Harga", 21.04, False), ("sangat", 21.42, False), ("murah", 21.74, True)]),
    (23.06, [("Berminat", 22.18, False), ("dengan", 22.60, False)]),
    (24.14, [("tali", 23.08, False), ("ampaian", 23.40, True), ("ini", 23.88, False)]),
    (25.56, [("dapatkan", 24.15, False), ("di beg", 24.50, True), ("kuning", 24.80, True)]),
]
HOOK = dict(end=5.76, y=100, kicker="tali ampaian", title="berlubang",
            options=[("Tali berlubang", "01"), ("Tali biasa", "02")], select_at=[1.78, 3.60])
SECTIONS = [
    (9.80, 14.60, "kelebihan", "1 / 3", "hanger tetap di tempat"),
    (14.64, 18.46, "kelebihan", "2 / 3", "udara lebih lancar"),
    (18.52, 21.00, "kelebihan", "3 / 3", "pakaian cepat kering"),
]
STICKERS = [
    (6.72, 9.74, "pakaian banyak", 50, 260, 2.0),
    (8.00, 9.74, "mengelenduk ✗", 80, 340, -1.5),
    (9.22, 9.74, "merapat ✗", 110, 420, 1.5),
    (11.04, 14.55, "pakaian banyak", 50, 260, 2.0),
    (12.80, 14.55, "hanger tetap ✓", 80, 340, -1.5),
    (15.36, 18.40, "tak merapat ✓", 50, 260, 2.0),
    (17.48, 18.40, "udara lancar ✓", 80, 340, -1.5),
    (20.12, 20.96, "cepat kering ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = [  # gambar listing owner (video tali ampai sebelum ni)
    (12.10, 14.55, "tali_ampai_lubang_assets/hanger.jpg", 620, 1230, 380, 3.0),
    (19.30, 20.96, "tali_ampai_lubang_assets/jemur.jpg", 540, 1230, 460, -2.5),
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=27.2, name="Tali Ampaian Berlubang", lines=["Tali Ampaian", "Berlubang"], points=["tak merapat", "udara lancar", "cepat kering"], text_up=-380),
    dict(at=3.4, name="Tali Ampaian Berlubang", lines=["Tali Ampaian", "Berlubang"], points=["hanger tetap", "cepat kering", "harga murah"], text_up=-480),
]
CTA = dict(title="murah", title_at=21.74, title_y=200, card_at=22.18, card_y=1460,
           card_label="Tali Ampaian", name="Tali Ampaian Berlubang", tags="tak merapat · cepat kering",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
