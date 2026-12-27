# Cover motor (Drive 1WxzGsDkq7rrBuXZ5KpWdEHfkafnZkz6C) — bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
# RAW = raw_voice.mp4: suara kanak-kanak diasingkan (speechbrain sepformer-whamr16k) pada 27.70-28.62, 31.84-32.08, 36.92-37.75,
#   38.92-41.40, 41.95-43.50, 49.20-49.44, 50.48-51.22; yang sendirian dipotong dalam REMOVE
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
    (28.80, 29.47),  # suara kanak-kanak
    (30.32, 31.44),  # "ha"
    (32.80, 33.42),  # "ha"
    (35.54, 35.94),  # jeda
    (37.08, 38.96),  # suara kanak-kanak + senyap
    (39.78, 40.18),  # jeda
    (41.32, 41.98),  # jeda
    (42.86, 43.40),  # suara kanak-kanak
    (45.98, 48.28),  # ayat tak jelas sebelum "berminat"
    (49.02, 49.42),  # suara kanak-kanak
    (50.50, 50.62),  # suara kanak-kanak
]
SRC_END = 51.7       # terus selepas "beg kuning"
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.75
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
    (14.11, [("apa", 13.26, False), ("semua", 13.50, False)]),
    (14.85, [("tak terbang", 14.11, True)]),
    (15.51, [("Cover", 14.85, True), ("saja", 15.21, False)]),
    (16.19, [("kat", 15.51, False), ("motor", 15.67, True)]),
    (17.03, [("Ni", 16.19, False), ("tali", 16.59, True)]),
    (17.73, [("kat", 17.03, False), ("bawah", 17.21, True)]),
    (18.33, [("bawah", 17.73, False), ("body", 18.03, True)]),
    (19.07, [("Kita", 18.33, False), ("ikat", 18.69, True)]),
    (19.43, [("kat", 19.07, False), ("sini", 19.23, False)]),
    (20.27, [("lagi", 19.43, False), ("kemas", 19.71, True)]),
    (21.41, [("lagi", 20.27, False), ("tertutup", 20.59, True)]),
    (22.28, [("Belah", 21.41, False), ("dalam", 21.75, True)]),
    (23.03, [("dia", 22.28, False), ("lembut", 22.61, True)]),
    (23.77, [("macam", 23.03, False), ("ni", 23.39, False)]),
    (24.03, [("motor", 23.77, False)]),
    (24.87, [("tak tercalar", 24.03, True)]),
    (25.33, [("Berminat", 24.87, True)]),
    (25.91, [("dengan", 25.33, False), ("cover", 25.61, True)]),
    (26.69, [("untuk", 25.91, False), ("motor", 26.17, True), ("ni", 26.55, False)]),
    (27.05, [("tekan", 26.69, False)]),
    (27.75, [("beg", 27.05, True), ("kuning", 27.23, True)]),
]
HOOK = dict(end=4.02, y=100, kicker="cover untuk", title="motor",
            options=[("Hujan", "01"), ("Panas", "02")], select_at=[1.56, 2.11])
SECTIONS = [
    (4.06, 6.54, "kelebihan", "1 / 3", "pantulan cahaya waktu malam"),
    (6.56, 19.43, "kelebihan", "2 / 3", "boleh lock & ikat"),
    (19.44, 24.84, "kelebihan", "3 / 3", "kemas & lembut di dalam"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.88, 6.52, "cerah malam ✓", 740, 260, 2.0),
    (10.68, 14.79, "boleh lock ✓", 640, 260, 2.0),
    (11.66, 14.79, "boleh ikat ✓", 670, 340, -1.5),
    (14.11, 14.79, "tak terbang ✓", 640, 420, 1.5),
    (16.59, 19.42, "tali di bawah ✓", 600, 260, 2.0),
    (19.71, 21.37, "lagi kemas ✓", 50, 260, 2.0),
    (20.59, 21.37, "tertutup ✓", 80, 340, -1.5),
    (22.61, 24.83, "lembut ✓", 50, 260, 2.0),
    (24.03, 24.83, "tak calar ✓", 80, 340, -1.5),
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
CTA = dict(title="motor", title_at=24.87, title_y=880, card_at=25.02, card_y=1460,
           card_label="Cover Motor", name="Cover Motor", tags="boleh lock · boleh ikat · lembut",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
