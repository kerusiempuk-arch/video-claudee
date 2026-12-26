# Botol air Tyeso 1500 ml, video ke-2 (Drive 1bHGtgS16_xHd5v1B4eswfBQE2ihKEQ4M) — produk sama: botol_tyeso.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan – masa ikut video ASAL
REMOVE = [
    (8.15, 8.80),    # "okey" selepas "pelbagai warna"
    (13.55, 15.36),  # "okey … haa" selepas "1500 ml"
    (21.42, 21.98),  # "okey" sebelum "berminat"
    (23.72, 25.24),  # ulangan "… botol …" dalam ayat CTA
]
SRC_END = 27.32
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay – masa SELEPAS dipotong
END = 18.62
CAPTION_Y = 740       # 680 kena janggut masa tunduk
CAPTION_ACCENT = (255, 212, 59, 255)   # biru tenggelam atas baju kelabu
CARD_Y = 1420
ZOOM = 0.04

CAPTIONS = [
    (0.86, [("Nak", 0.00, False), ("buka", 0.44, False)]),
    (1.72, [("tekan", 0.88, True), ("saja", 1.26, True)]),
    (2.30, [("dia", 1.76, False), ("buka", 2.00, False)]),
    (3.12, [("dengan", 2.30, False), ("sendiri", 2.52, True)]),
    (4.22, [("Ini", 3.18, False), ("botol", 3.56, False), ("air", 3.98, False)]),
    (5.40, [("daripada", 4.22, False), ("Tyeso", 4.70, True)]),
    (7.02, [("Ada", 5.50, False), ("pelbagai", 5.92, False), ("warna", 6.40, True)]),
    (7.92, [("Yang", 7.10, False), ("aku", 7.24, False), ("ni", 7.58, False)]),
    (8.52, [("saiz", 7.98, False), ("dia", 8.22, False)]),
    (10.10, [("1500 ml", 8.55, True)]),
    (11.32, [("Untuk", 10.16, False), ("seharian", 10.62, True)]),
    (12.08, [("keluar", 11.32, False), ("rumah", 11.66, False)]),
    (13.06, [("dengan", 12.08, False), ("bekal", 12.40, False), ("air", 12.84, False)]),
    (14.20, [("dalam", 13.06, False), ("bekas", 13.38, False), ("ni", 13.82, False)]),
    (15.06, [("memang", 14.22, False), ("cukup", 14.54, True)]),
    (15.86, [("Berminat", 15.08, False), ("dengan", 15.48, False)]),
    (16.58, [("botol", 15.86, False), ("air", 16.28, False)]),
    (17.74, [("daripada", 16.58, False), ("Tyeso", 17.00, True), ("ni", 17.54, False)]),
    (18.62, [("dapatkan", 17.76, False), ("di beg", 18.12, True), ("kuning", 18.36, True)]),
]
HOOK = dict(end=5.42, y=100,
            kicker="botol air Tyeso · nak buka", title="tekan",
            options=[("Tekan saja", "01"), ("Buka sendiri", "02")], select_at=[0.88, 2.00])
SECTIONS = [
    (5.42, 10.12, "kelebihan", "1 / 2", "warna & saiz"),
    (10.12, 15.06, "kelebihan", "2 / 2", "bekal air seharian"),
]
STICKERS = [  # muka di kiri/tengah → sticker ke kanan
    (6.40, 10.05, "pelbagai warna ✓", 600, 260, 2.0),
    (8.55, 10.05, "1500 ml ✓", 720, 340, -1.5),
    (10.62, 15.0, "seharian ✓", 720, 260, 2.0),
    (14.54, 15.0, "memang cukup ✓", 640, 340, -1.5),
]
CIRCLES = []
COVERS = [
    dict(at=25.5, name="Botol Air Tyeso", lines=["Botol Air", "Tyeso"], points=["Tekan, terus buka", "1500 ml", "Pelbagai warna"], text_up=-560),
    dict(at=3.6, name="Botol Air Tyeso", lines=["Botol Air", "Tyeso"], points=["Pelbagai warna", "1500 ml", "Cukup seharian"], text_up=-600),
]
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="cukup",
           title_at=15.08, title_y=200, card_at=15.5, card_y=1460,
           card_label="Botol Air Tyeso", name="Botol Air Tyeso", tags="tekan buka · 1500 ml · seharian",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
