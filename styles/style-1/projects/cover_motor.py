# Cover motor (Drive 1WxzGsDkq7rrBuXZ5KpWdEHfkafnZkz6C) — bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
SILENCE_DB = -90      # audio asal perlahan: potong senyap auto (-38) termakan perkataan -> semua jeda dipotong manual di bawah
REMOVE = [
    (0.00, 0.22),  # senyap
    (2.85, 4.95),  # perkataan tak jelas ("sama"?) + "ha"
    (6.36, 13.62),  # jalan + "apa ni…" ayat tak jelas
    (16.12, 18.24),  # "okey"
    (19.60, 20.68),  # senyap
    (21.06, 22.40),  # gagap + senyap
    (24.06, 24.46),  # jeda
    (27.16, 27.48),  # jeda
    (28.80, 28.98),  # jeda
    (30.32, 31.44),  # "ha"
    (32.80, 33.42),  # "ha"
    (35.54, 35.94),  # jeda
    (37.76, 38.90),  # "ha" + senyap
    (39.78, 40.18),  # jeda
    (41.32, 41.98),  # jeda
    (45.98, 48.28),  # ayat tak jelas sebelum "berminat"
    (49.02, 49.30),  # jeda
]
SRC_END = 51.7       # terus selepas "beg kuning"
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.76
CAPTION_Y = 760
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)  # baju biru gelap + kain hitam -> kuning

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.62, [("Cover", 0.02, True)]),
    (1.56, [("untuk", 0.62, False), ("motor", 1.04, True)]),
    (2.66, [("hujan,", 1.56, True), ("panas", 2.11, True)]),
    (3.28, [("Ni", 2.66, False), ("lain", 2.94, True)]),
    (4.06, [("daripada", 3.28, False), ("lain", 3.66, True)]),
    (4.54, [("Malam,", 4.06, True)]),
    (4.88, [("dia", 4.54, False), ("ada", 4.72, False)]),
    (5.86, [("pantulan", 4.88, True), ("cahaya", 5.28, True)]),
    (6.56, [("dia", 5.86, False), ("akan", 6.00, False), ("cerah", 6.16, True)]),
    (7.94, [("Dia", 6.56, False), ("special", 6.94, True), ("lagi", 7.50, False)]),
    (8.30, [("Ni", 7.94, False)]),
    (9.20, [("dia", 8.30, False), ("macam", 8.56, False)]),
    (10.00, [("lubang", 9.20, True), ("ni", 9.72, False)]),
    (10.44, [("untuk", 10.00, False), ("kita", 10.20, False)]),
    (11.16, [("nak", 10.44, False), ("lock", 10.68, True)]),
    (12.10, [("kita", 11.16, False), ("nak", 11.44, False), ("ikat", 11.66, True)]),
    (12.68, [("Jadinya", 12.10, False)]),
    (13.26, [("angin", 12.68, True), ("ke", 13.14, False)]),
    (13.98, [("apa", 13.26, False), ("semua", 13.50, False)]),
    (15.34, [("dia", 13.98, False), ("tak terbang", 14.60, True)]),
    (16.00, [("Cover", 15.34, True), ("saja", 15.70, False)]),
    (16.68, [("kat", 16.00, False), ("motor", 16.16, True)]),
    (17.52, [("Ni", 16.68, False), ("tali", 17.08, True)]),
    (18.22, [("kat", 17.52, False), ("bawah", 17.70, True)]),
    (18.82, [("bawah", 18.22, False), ("body", 18.52, True)]),
    (19.56, [("Kita", 18.82, False), ("ikat", 19.18, True)]),
    (20.20, [("kat", 19.56, False), ("sini", 19.72, False)]),
    (20.62, [("Jadinya", 20.20, False)]),
    (21.50, [("lagi", 20.62, False), ("kemas", 20.94, True)]),
    (22.64, [("lagi", 21.50, False), ("tertutup", 21.82, True)]),
    (23.99, [("Belah", 22.64, False), ("dalam", 22.98, True)]),
    (24.80, [("dia", 23.99, False), ("lembut", 24.38, True)]),
    (25.54, [("macam", 24.80, False), ("ni", 25.16, False)]),
    (25.80, [("motor", 25.54, False)]),
    (26.64, [("tak tercalar", 25.80, True)]),
    (27.10, [("Berminat", 26.64, True)]),
    (27.80, [("dengan", 27.10, False), ("cover", 27.38, True)]),
    (28.68, [("untuk", 27.80, False), ("motor", 28.06, True), ("ni", 28.44, False)]),
    (29.06, [("tekan", 28.68, False)]),
    (29.76, [("beg", 29.06, True), ("kuning", 29.24, True)]),
]
HOOK = dict(end=4.02, y=100, kicker="cover untuk", title="motor",
            options=[("Hujan", "01"), ("Panas", "02")], select_at=[1.56, 2.11])
SECTIONS = [
    (4.06, 6.54, "kelebihan", "1 / 3", "pantulan cahaya waktu malam"),
    (6.56, 20.18, "kelebihan", "2 / 3", "boleh lock & ikat"),
    (20.2, 26.61, "kelebihan", "3 / 3", "kemas & lembut di dalam"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.88, 6.52, "cerah malam ✓", 740, 260, 2.0),
    (10.68, 15.28, "boleh lock ✓", 640, 260, 2.0),
    (11.66, 15.28, "boleh ikat ✓", 670, 340, -1.5),
    (14.6, 15.28, "tak terbang ✓", 640, 420, 1.5),
    (17.08, 20.16, "tali di bawah ✓", 600, 260, 2.0),
    (20.94, 22.6, "lagi kemas ✓", 50, 260, 2.0),
    (21.82, 22.6, "tertutup ✓", 80, 340, -1.5),
    (24.38, 26.6, "lembut ✓", 50, 260, 2.0),
    (25.8, 26.6, "tak calar ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=50.8, name="Cover Motor", points=["hujan & panas", "boleh lock & ikat", "lembut di dalam"]),
    dict(at=14.2, text_up=-420, name="Cover Motor", points=["pantulan cahaya", "tali di bawah", "tak calar"]),
]
# Tajuk CTA duduk atas kain hitam -> putihkan selepas build: lihat arahan sed di bawah (hanya video ini)
#   sed -i 's|</style>|#ct-title, #ct-title * { color: #fff; }</style>|' <work_dir>/compositions/cta.html
CTA = dict(title="motor", title_at=26.64, title_y=880, card_at=26.79, card_y=1460,
           card_label="Cover Motor", name="Cover Motor", tags="boleh lock · boleh ikat · lembut",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
