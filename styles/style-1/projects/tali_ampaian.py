# Tali ampaian berlubang windproof (Drive 1f23R-3n-7FT_b3gji_ejzRn5UweUrxvc). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.75),   # "ha" pembuka
    (5.95, 6.52),   # "okay"
    (19.68, 20.30), # bunyi pendek selepas "cepat kering"
    (21.90, 23.15), # "kalau yang ni" (mula semula -> "Berbanding, ini tali biasa")
    (24.45, 24.72), # "ha"
]
SRC_END = 38.10       # selepas "beg kuning"
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.96
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.80, W_(("Ini", 0.10, False), ("tali", 0.74, False), ("ampaian", 1.08, True))),
    (2.70, W_(("berlubang", 1.80, True))),
    (3.70, W_(("windproof", 2.78, True))),
    (4.80, W_(("rintang", 3.74, False), ("angin", 4.22, True))),
    (5.60, W_(("Tali", 4.88, False), ("ini", 5.14, False))),
    (6.90, W_(("kita", 6.00, False), ("jemur", 6.16, False), ("pakai", 6.48, True))),
    (7.68, W_(("yang", 6.74, False), ("banyak-banyak", 6.92, True))),
    (8.58, W_(("pun", 7.52, False), ("kita", 7.68, False), ("sangkut", 7.98, True))),
    (9.72, W_(("ikut", 8.30, False), ("celah-celah", 8.58, False), ("lubang", 9.08, True))),
    (10.84, W_(("walaupun", 9.72, False), ("dia", 10.12, False), ("menggelenduk", 10.30, True))),
    (12.10, W_(("dia", 10.84, False), ("tak akan", 11.00, False), ("merapat", 11.32, True))),
    (13.74, W_(("Jadinya", 12.18, False), ("pengaliran", 12.74, False), ("udara", 13.14, True))),
    (14.74, W_(("lebih", 13.74, False), ("lancar", 14.06, True))),
    (15.28, W_(("Pakaian", 14.78, False), ("akan", 15.12, False))),
    (16.30, W_(("cepat", 15.28, False), ("kering", 15.54, True))),
    (17.24, W_(("Berbanding", 16.34, False))),
    (18.20, W_(("ini", 17.20, False), ("tali", 17.26, False), ("biasa", 17.62, True))),
    (19.60, W_(("Bila", 18.26, False), ("pakai", 18.50, False), ("yang banyak", 18.90, False))),
    (21.20, W_(("hanger", 19.66, True), ("dia", 20.02, False), ("akan", 20.24, False), ("merapat", 20.40, True))),
    (22.00, W_(("Jadinya", 21.26, False))),
    (23.30, W_(("angin", 22.00, True), ("susah", 22.32, False), ("masuk", 22.72, False))),
    (24.70, W_(("pakaian", 23.40, False), ("lambat", 23.94, True), ("kering", 24.22, False))),
    (25.68, W_(("Berminat", 24.82, False), ("dengan", 25.20, False))),
    (27.00, W_(("tali", 25.68, False), ("windproof", 26.38, True))),
    (27.98, W_(("berlubang", 27.00, True), ("ini", 27.60, False))),
    (28.96, W_(("dapatkan", 27.98, False), ("di", 28.42, False), ("beg kuning", 28.52, True))),
]
HOOK = dict(end=4.80, y=100, kicker="tali ampaian", title="windproof",
            options=[("Berlubang", "01"), ("Rintang angin", "02")], select_at=[1.80, 3.74])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (4.88, 12.10, "kelebihan", "1 / 3", "sangkut ikut lubang"),
    (12.18, 16.30, "kelebihan", "2 / 3", "udara lebih lancar"),
    (16.34, 24.70, "kelebihan", "3 / 3", "berbanding tali biasa"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.92, 12.00, "pakaian banyak", 50, 260, 2.0),
    (8.58, 12.00, "ikut lubang", 80, 340, -1.5),
    (11.00, 12.00, "tak merapat ✓", 110, 420, 1.5),
    (15.28, 16.25, "cepat kering ✓", 50, 250, 2.0),
    (19.66, 24.65, "hanger merapat ✗", 50, 260, 2.0),
    (22.00, 24.65, "angin susah masuk ✗", 80, 340, -1.5),
    (23.94, 24.65, "lambat kering ✗", 110, 420, 1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=37.5, name="Tali Ampaian Windproof", lines=["Tali Ampaian", "Windproof"], points=["berlubang", "rintang angin", "cepat kering"]),
    dict(at=23.5, name="Tali Ampaian Windproof", lines=["Tali Ampaian", "Windproof"], points=["hanger tak merapat", "udara lancar", "cepat kering"]),
]
PHOTOS = []
BIG_WORDS = [(14.06, 15.20, "lancar.", True)]
CTA = dict(title="berlubang", title_at=24.82, title_y=230, card_at=25.00, card_y=1180,
           card_label="Tali Ampaian", name="Tali Ampaian Windproof", tags="berlubang · rintang angin · cepat kering",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
