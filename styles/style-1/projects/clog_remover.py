# Clog Remover (Drive 1AWnv85iDX2DnPmAteT2wAJzU2Fo1QqRs)
# RAW = output tools/blur_plate_manual.py (PLATES di bawah)
PLATES = [  # plate 2 kereta di latar masa CTA (masa video ASAL)
    (54, 30, [(42.1, 835, 1137), (42.3, 853, 1097), (42.5, 881, 1067), (42.7, 916, 1036), (42.9, 938, 1004), (43.1, 967, 977), (43.3, 993, 960), (43.5, 1010, 946), (43.7, 1019, 935), (43.9, 1020, 923), (44.1, 1014, 907), (44.3, 1002, 891), (44.5, 993, 877), (44.8, 985, 860)]),
    (54, 30, [(42.0, 945, 1131), (42.1, 959, 1111), (42.3, 988, 1071), (42.5, 1025, 1030), (42.7, 1058, 997), (42.9, 1080, 967), (43.1, 1105, 940)]),
]
REMOVE = [
    (0.00, 0.84),     # senyap
    (3.02, 3.24),
    (7.36, 7.63),
    (11.00, 13.60),   # "okay, ha, …" tak jelas
    (14.25, 14.60),
    (19.05, 19.28),
    (22.25, 23.36),   # "ha, ha ni"
    (29.20, 31.97),   # bunyi drill + "ha"
    (33.28, 33.57),   # "ha"
    (37.22, 42.10),   # ulangan pertama "berminat dengan clog remover ni"
]
SRC_END = 44.62
TAIL = 0.0
PUNCH_Y = 0.4
END = 27.14
CAPTION_Y = 740       # muka turun ke ~700 masa CTA
CARD_Y = 1420
CAPTION_ACCENT = (255, 212, 59, 255)   # baju biru muda masa CTA (auto 9% – tak cukup)
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk air

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (0.76, W_(("Cara", 0.02, True), ("aku", 0.40, False), ("nak", 0.62, False))),
    (1.46, W_(("buang", 0.78, False), ("saluran", 1.04, False))),
    (2.24, W_(("yang", 1.46, False), ("tersumbat", 1.60, True))),
    (3.10, W_(("Punca", 2.28, True), ("ni", 2.66, False))),
    (4.25, W_(("aku masukkan", 3.14, True), ("dalam ni", 3.74, False))),
    (5.16, W_(("cucuk", 4.32, True), ("dulu", 4.56, False), ("setakat", 4.82, False))),
    (5.86, W_(("yang boleh", 5.18, False), ("pergi", 5.56, False))),
    (6.95, W_(("Kemudian", 5.92, False), ("ni", 6.56, False))),
    (7.50, W_(("punca ni", 7.00, False), ("kita", 7.32, False))),
    (8.30, W_(("sambung", 7.52, True), ("kat sini", 7.88, False))),
    (9.75, W_(("Nanti", 8.34, False), ("wire spring", 8.84, True), ("ni", 9.46, False))),
    (10.42, W_(("dia akan", 9.82, False), ("masuk", 10.06, True))),
    (11.56, W_(("dengan", 10.44, False), ("sendiri", 11.08, True))),
    (12.26, W_(("Makin", 11.62, False), ("lama", 12.06, False))),
    (12.96, W_(("makin", 12.28, False), ("dalam", 12.52, True))),
    (13.98, W_(("Mana yang", 13.02, False), ("tersumbat", 13.42, True))),
    (14.80, W_(("ke", 13.98, False), ("apa", 14.14, False), ("semua", 14.30, False))),
    (15.75, W_(("dia akan", 14.88, False), ("jalan", 15.22, True))),
    (16.12, W_(("Senang", 15.76, True),)),
    (16.84, W_(("Kalau", 16.14, False), ("kita nak", 16.34, False))),
    (18.35, W_(("keluarkan", 16.86, True), ("balik", 17.26, False), ("ni", 17.72, False))),
    (19.20, W_(("pusingan", 18.42, False), ("dia kita", 18.84, False))),
    (20.02, W_(("reverse", 19.22, True), ("semula", 19.54, False))),
    (21.14, W_(("dia", 20.05, False), ("akan", 20.40, False), ("keluar", 20.82, True))),
    (21.78, W_(("Tengok", 21.30, False),)),
    (22.98, W_(("air dah", 21.80, False), ("jalan", 22.04, True), ("dah sikit tu", 22.36, False))),
    (23.88, W_(("Aku", 23.28, False), ("belum", 23.46, False), ("buat", 23.68, False))),
    (24.72, W_(("sepenuhnya", 23.88, True), ("lagi", 24.44, False))),
    (25.42, W_(("Berminat", 24.76, False), ("dengan", 25.18, False))),
    (26.34, W_(("clog remover", 25.42, True), ("ni", 26.10, False))),
    (27.14, W_(("dapatkan", 26.38, False), ("di beg", 26.68, True), ("kuning", 26.80, True))),
]
HOOK = dict(end=5.86, y=100, kicker="clog remover · cara", title="guna",
            options=[("Masukkan", "01"), ("Cucuk dulu", "02")], select_at=[3.14, 4.32])
SECTIONS = [
    (5.90, 11.58, "tip", "1 / 3", "sambung & biar masuk sendiri"),
    (11.60, 15.74, "tip", "2 / 3", "makin lama makin dalam"),
    (15.76, 24.70, "tip", "3 / 3", "keluarkan balik"),
]
STICKERS = [
    (7.52, 11.50, "sambung ✓", 50, 260, 2.0),
    (10.06, 11.50, "masuk sendiri ✓", 80, 340, -1.5),
    (12.52, 15.68, "makin dalam ✓", 50, 260, 2.0),
    (15.22, 15.68, "jalan ✓", 80, 340, -1.5),
    (15.82, 21.95, "senang ✓", 50, 260, 2.0),
    (19.22, 21.95, "reverse semula ✓", 80, 340, -1.5),
    (20.82, 21.95, "keluar ✓", 110, 420, 1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = [(22.04, 23.24, "jalan", True)]
COVERS = [
    dict(at=43.6, text_up=-380, name="Clog Remover", points=["masuk sendiri", "air jalan", "senang"]),
    dict(at=8.6, text_up=-560, name="Clog Remover", points=["saluran tersumbat", "masuk sendiri", "boleh reverse"]),
]
# title_y 1110: atas baju (1230 tenggelam atas seluar hitam, 880 tutup drill)
CTA = dict(title="senang", title_at=25.18, title_y=1110, card_at=25.18, card_y=1460,
           card_label="Clog Remover", name="Clog Remover", tags="masuk sendiri · air jalan · senang",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
