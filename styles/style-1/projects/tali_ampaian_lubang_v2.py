# Tali Ampaian Berlubang v2 (Drive 1gGoR8bzAAQxtRvlpueIjn6h2yB_Lp4Kf) — malam, bawah bumbung zink; bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.46),    # senyap / bunyi awal
    (2.68, 2.97),    # "nah" sebelum "ini dia berlubang" ("ini" kekal)
    (4.44, 4.90),    # senyap
    (8.34, 8.82),    # bunyi latar antara "ini" dan "baju"
    (12.54, 12.74),  # senyap sebelum "kalau" (jangan mula awal: "-pat" dalam "merapat" ada di 12.28–12.42)
    (15.46, 15.86),  # senyap
    (24.86, 25.28),  # senyap sebelum "harga"
]
SRC_END = 30.15
TAIL = 0.45
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 25.80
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
    (10.00, [("pakaian", 8.60, False), ("dia akan", 8.96, False), ("merapat", 9.22, True)]),
    (10.94, [("Kalau", 10.08, False), ("yang", 10.30, False), ("ini", 10.52, True)]),
    (12.30, [("walaupun", 10.96, False), ("pakaian", 11.28, False), ("banyak", 11.64, True)]),
    (13.48, [("hanger", 12.34, True), ("dia", 12.82, False), ("tetap", 13.04, True)]),
    (14.86, [("berada", 13.48, False), ("di tempat", 13.80, False), ("yang sama", 14.20, True)]),
    (16.60, [("Jadinya", 14.88, False), ("dia", 15.44, False), ("tak merapat", 15.60, True)]),
    (17.70, [("Pengaliran", 16.66, False), ("udara", 17.16, True)]),
    (18.74, [("lebih", 17.72, False), ("lancar", 18.00, True)]),
    (20.08, [("Jadinya", 18.76, False), ("pakaian", 19.54, False)]),
    (21.24, [("lagi", 20.10, False), ("cepat", 20.36, True), ("kering", 20.66, True)]),
    (22.38, [("Harga", 21.28, False), ("sangat", 21.66, False), ("murah", 21.98, True)]),
    (23.30, [("Berminat", 22.42, False), ("dengan", 22.84, False)]),
    (24.38, [("tali", 23.32, False), ("ampaian", 23.64, True), ("ini", 24.12, False)]),
    (25.80, [("dapatkan", 24.39, False), ("di beg", 24.74, True), ("kuning", 25.04, True)]),
]
HOOK = dict(end=5.76, y=100, kicker="tali ampaian", title="berlubang",
            options=[("Tali berlubang", "01"), ("Tali biasa", "02")], select_at=[1.78, 3.60])
SECTIONS = [
    (10.04, 14.84, "kelebihan", "1 / 3", "hanger tetap di tempat"),
    (14.88, 18.70, "kelebihan", "2 / 3", "udara lebih lancar"),
    (18.76, 21.24, "kelebihan", "3 / 3", "pakaian cepat kering"),
]
STICKERS = [
    (6.72, 9.98, "pakaian banyak", 50, 260, 2.0),
    (8.00, 9.98, "mengelenduk ✗", 80, 340, -1.5),
    (9.22, 9.98, "merapat ✗", 110, 420, 1.5),
    (11.28, 14.79, "pakaian banyak", 50, 260, 2.0),
    (13.04, 14.79, "hanger tetap ✓", 80, 340, -1.5),
    (15.60, 18.64, "tak merapat ✓", 50, 260, 2.0),
    (17.72, 18.64, "udara lancar ✓", 80, 340, -1.5),
    (20.36, 21.20, "cepat kering ✓", 50, 260, 2.0),
]
CIRCLES = []
PHOTOS = [  # gambar listing owner (video tali ampai sebelum ni)
    (12.34, 14.79, "tali_ampai_lubang_assets/hanger.jpg", 620, 1230, 380, 3.0),
    (19.54, 21.20, "tali_ampai_lubang_assets/jemur.jpg", 540, 1230, 460, -2.5),
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=27.2, name="Tali Ampaian Berlubang", lines=["Tali Ampaian", "Berlubang"], points=["tak merapat", "udara lancar", "cepat kering"], text_up=-380),
    dict(at=3.4, name="Tali Ampaian Berlubang", lines=["Tali Ampaian", "Berlubang"], points=["hanger tetap", "cepat kering", "harga murah"], text_up=-480),
]
CTA = dict(title="murah", title_at=21.98, title_y=200, card_at=22.42, card_y=1460,
           card_label="Tali Ampaian", name="Tali Ampaian Berlubang", tags="tak merapat · cepat kering",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
