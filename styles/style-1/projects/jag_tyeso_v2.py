# Jag air Tyeso 2500 ml – picu tekan, boleh berpusing (Drive 1ruJWn48Ru0nTv2xJ2PHCO21W0qhKPs9j). Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# Produk sama pernah diedit: jag_tyeso.py (style 1, 2, 3), teko_tyeso.py (style 2)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.50),      # senyap sebelum "Jag"
    (2.78, 3.32),     # "okey" selepas "Tyeso" ("-so" = 2.45–2.68, jangan potong)
    (11.00, 11.98),   # "okey" + "aa" sebelum "yang spesialnya"
    (22.62, 23.12),   # "okey" selepas "tak tumpah"
    (25.65, 26.25),   # "nah" sebelum "tengok"
    (31.10, 32.10),   # "air" cubaan pertama
    (33.27, 34.62),   # "okey" selepas "keluar"
]
SRC_END = 45.15
TAIL = 0.45
PUNCH_Y = 0.05

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 35.49
CAPTION_Y = 900
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)
SFX_WHOOSH = "drop"

CAPTIONS = [
    (0.86, [("Jag", 0.04, False), ("air", 0.36, False)]),
    (2.32, [("daripada", 1.05, False), ("Tyeso", 1.55, True)]),
    (3.38, [("Bawah", 2.34, False), ("dia", 3.02, False)]),
    (4.14, [("dia", 3.40, False), ("macam", 3.75, False)]),
    (5.70, [("boleh", 4.42, False), ("berpusing", 4.84, True)]),
    (6.58, [("Jadinya", 5.70, False), ("kita", 6.15, False), ("nak", 6.45, False)]),
    (7.15, [("pusing", 6.62, True)]),
    (7.92, [("senang", 7.16, True)]),
    (9.05, [("lebih", 7.93, False), ("lancar", 8.24, True)]),
    (9.98, [("Yang", 9.05, False), ("spesialnya", 9.36, False)]),
    (10.42, [("jag", 9.98, False), ("ni", 10.18, False)]),
    (11.38, [("ketahanan", 10.42, True)]),
    (12.32, [("Kalau", 11.40, False), ("air", 11.62, False), ("panas", 11.76, True)]),
    (13.10, [("dia", 12.34, False), ("boleh", 12.52, False), ("simpan", 12.68, False)]),
    (14.22, [("sampai", 13.10, False), ("12", 13.35, True), ("jam", 13.70, True)]),
    (15.18, [("Kalau", 14.24, False), ("air", 14.54, False), ("sejuk", 14.74, True)]),
    (16.30, [("24", 15.20, True), ("jam", 15.62, True)]),
    (16.98, [("satu", 16.30, True), ("hari", 16.54, True)]),
    (17.58, [("Terbalik", 16.98, False)]),
    (18.48, [("dia", 17.58, False), ("tak tumpah", 17.78, True)]),
    (19.58, [("Kalau nak", 18.48, False), ("tuang", 18.92, False), ("air", 19.16, False)]),
    (20.50, [("kita", 19.58, False), ("tekan", 19.80, True), ("picu", 20.05, True)]),
    (20.95, [("dia", 20.50, False), ("ni", 20.68, False)]),
    (21.32, [("Tengok", 20.95, False)]),
    (22.26, [("aku", 21.32, False), ("tekan", 21.55, True)]),
    (23.40, [("baru", 22.28, False), ("air", 22.58, False), ("keluar", 22.76, True)]),
    (24.52, [("Kalau", 23.42, False), ("aku", 23.68, False), ("tak tekan", 23.84, True)]),
    (25.60, [("air", 24.52, False), ("tak akan keluar", 24.72, True)]),
    (26.74, [("Saiz", 25.62, False), ("pun", 25.94, False), ("besar", 26.12, True)]),
    (27.48, [("Yang", 26.74, False), ("aku", 27.05, False), ("ni", 27.25, False)]),
    (28.12, [("saiz", 27.48, False), ("dia", 27.78, False)]),
    (29.70, [("2500 ml", 28.14, True)]),
    (31.18, [("Ada", 29.72, False), ("pelbagai", 30.08, False), ("warna", 30.52, True)]),
    (32.24, [("Berminat", 31.20, False), ("dengan", 31.74, False)]),
    (32.92, [("jag", 32.26, False), ("air", 32.52, False)]),
    (34.22, [("daripada", 32.92, False), ("Tyeso", 33.42, True), ("ni", 33.92, False)]),
    (34.62, [("dapatkan", 34.24, False)]),
    (35.49, [("di beg", 34.62, True), ("kuning", 34.76, True)]),
]
HOOK = dict(end=5.66, y=70,  # tamat sebelum muka naik (tajuk akan tutup mata selepas ~6 s)
            kicker="jag air boleh", title="berpusing",
            options=[("Jag Air Tyeso", "01"), ("Boleh berpusing", "02")], select_at=[0.40, 4.42])
SECTIONS = [
    (5.66, 9.0, "kelebihan", "1 / 4", "senang nak pusing"),
    (9.0, 16.95, "kelebihan", "2 / 4", "ketahanan panas & sejuk"),
    (16.95, 25.60, "kelebihan", "3 / 4", "tekan baru air keluar"),
    (25.60, 31.18, "kelebihan", "4 / 4", "saiz besar"),
]
STICKERS = [
    (7.16, 8.95, "senang ✓", 50, 260, 2.0),
    (8.24, 8.95, "lebih lancar ✓", 50, 340, -1.5),
    (13.35, 16.90, "panas 12 jam ✓", 640, 260, 2.0),
    (15.20, 16.90, "sejuk 24 jam ✓", 670, 340, -1.5),
    (17.78, 19.50, "tak tumpah ✓", 700, 260, 2.0),
    (19.80, 23.30, "tekan picu ✓", 700, 260, 2.0),
    (23.84, 25.57, "tak tekan, tak keluar ✓", 520, 260, 2.0),
    (28.14, 31.12, "2500 ml ✓", 700, 260, 2.0),
    (30.08, 31.12, "pelbagai warna ✓", 640, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="besar", title_at=31.24, title_y=200, card_at=32.26, card_y=1460,
           card_label="Jag Air Tyeso", name="Jag Air Tyeso", tags="2500 ml · tak tumpah · berpusing",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
COVERS = [
    dict(at=37.6, name="Jag Air Tyeso", points=["2500 ml", "Panas 12 jam", "Sejuk 24 jam"], text_up=-560),
    dict(at=28.3, name="Jag Air Tyeso", points=["Tekan picu", "Tak tumpah", "Boleh berpusing"], text_up=-560),
]
