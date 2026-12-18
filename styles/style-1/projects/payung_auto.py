# Payung auto (Drive 1cupaRQQUZOT3DfqWbfjPcEzAUkCutasy) — Style 1
# RAW = raw_blur.mp4 – plat kereta biru (latar) dikaburkan ikut warna biru setiap frame (blur_plate_car tak jumpa, kereta jauh/kecil)
# Bina: python3 -I styles/style-1/build.py work/v1/raw_blur.mp4 styles/style-1/projects/payung_auto.py work/v1/hf
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.95, 3.45),    # "tengok, ya aku ni warna ..." (tak jelas) — tinggal "Payung. Sangat menarik payung ni"
    (4.85, 6.90),    # "okay, aku ter.. buka" (tak jelas / tak habis)
    (7.90, 8.32),    # "okay"
    (10.20, 10.70),  # "ha"
    (11.78, 12.72),  # "okay"
    (15.40, 15.98),  # "ha"
    (17.85, 18.48),  # "ha"
    (20.85, 22.22),  # "ha, macam tu"
    (26.38, 26.62),  # "ha" selepas "pemegang dia"
    (29.40, 36.20),  # "berminat dengan... payung ni" ×2 (cubaan awal) — simpan take terakhir
]
SRC_END = 39.65      # "… klik beg kuning"
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 22.39
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.60, [("Payung", 0.00, True)]),
    (1.56, [("sangat", 0.60, False), ("menarik", 0.94, True)]),
    (2.10, [("payung", 1.66, False), ("ni", 1.76, False)]),
    (2.48, [("kita", 2.14, False), ("tengok", 2.18, False)]),
    (3.08, [("nak", 2.48, False), ("buka", 2.60, True)]),
    (3.80, [("tekan", 3.14, True), ("kat", 3.42, False), ("sini", 3.60, False)]),
    (4.36, [("saja", 3.80, False)]),
    (4.74, [("dia", 4.38, False), ("buka", 4.44, True)]),
    (5.62, [("dengan", 4.74, False), ("sendiri", 4.96, True)]),
    (6.44, [("dia", 5.64, False), ("punya", 5.74, False), ("jejari", 5.94, True)]),
    (7.40, [("dia", 6.44, False), ("pun", 6.66, False), ("tengok", 6.76, False)]),
    (8.48, [("ada", 7.90, False), ("spring", 8.08, True)]),
    (9.72, [("setiap", 8.48, False), ("jejari", 8.96, True)]),
    (10.56, [("nak", 9.76, False), ("tutup", 9.80, True)]),
    (11.28, [("dia", 10.58, False), ("akan", 10.74, False), ("lipat", 10.96, True)]),
    (12.10, [("dengan", 11.28, False), ("sendiri", 11.52, True)]),
    (12.94, [("sangat", 12.18, False), ("mudah", 12.42, True)]),
    (13.27, [("dan", 12.98, False), ("ini", 13.12, False)]),
    (14.60, [("kita", 13.28, False), ("ikat", 13.62, True), ("saja", 14.00, False)]),
    (15.27, [("bahagian", 15.06, False)]),
    (16.20, [("pemegang", 15.28, True), ("dia", 15.76, False)]),
    (16.53, [("tengok", 16.28, False)]),
    (17.22, [("dia", 16.54, False), ("ada", 16.72, False), ("cangkuk", 16.90, True)]),
    (17.90, [("macam", 17.22, False), ("ni", 17.48, False)]),
    (18.98, [("kita", 17.92, False), ("boleh", 18.12, False), ("gantung", 18.32, True)]),
    (19.60, [("yang", 19.00, False)]),
    (20.60, [("berminat", 19.60, False), ("dengan", 20.16, False)]),
    (21.64, [("payung", 20.62, False), ("auto", 21.00, True), ("ni", 21.40, False)]),
    (22.39, [("klik", 21.88, False), ("beg", 21.94, True), ("kuning", 22.08, True)]),
]
HOOK = dict(end=5.50, y=100, kicker="payung", title="auto",
            options=[("Tekan sini", "01"), ("Buka sendiri", "02")], select_at=[3.14, 4.44])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.50, 9.72, "kelebihan", "1 / 3", "spring setiap jejari"),
    (9.72, 14.90, "kelebihan", "2 / 3", "tutup sendiri"),
    (14.90, 18.98, "kelebihan", "3 / 3", "pemegang bercangkuk"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.08, 9.62, "ada spring ✓", 50, 260, 2.0),
    (10.96, 14.80, "lipat sendiri ✓", 50, 260, 2.0),
    (12.42, 14.80, "sangat mudah ✓", 80, 340, -1.5),
    (13.62, 14.80, "ikat saja ✓", 110, 420, 1.5),
    (16.90, 18.90, "ada cangkuk ✓", 50, 260, 2.0),
    (18.32, 18.90, "boleh gantung ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = [  # screenshot listing dari owner (asal penuh dalam payung_auto_assets/asal/)
    (3.14, 5.40, "payung_auto_assets/buka_tekan.jpg", 520, 770, 520, -2.5),     # "tekan kat sini saja, dia buka dengan sendiri"
    (8.48, 9.70, "payung_auto_assets/rangka_jejari.jpg", 640, 770, 380, 3.0),   # "setiap jejari dia"
    (10.96, 12.90, "payung_auto_assets/tutup_sendiri.jpg", 580, 770, 460, -2.5), # "dia akan lipat dengan sendiri, sangat mudah"
    (16.90, 18.95, "payung_auto_assets/cangkuk.jpg", 520, 770, 520, 2.5),       # "ada cangkuk macam ni, kita boleh gantung"
]
# Dilangkau: LEXUZ / 4 model, saiz 95/105 cm, UV, batang besi, one-piece cap, 3 jenis — tak disebut dalam video
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=37.0, name="Payung Auto", points=["Buka sendiri", "Tutup sendiri", "Boleh gantung"]),
    dict(at=15.0, name="Payung Auto", points=["Ada spring", "Sangat mudah", "Ada cangkuk"]),
]
CTA = dict(title="auto", title_at=19.00, title_y=840,  # muka tinggi dalam frame masa CTA
           card_at=19.60, card_y=1180,
           card_label="Payung Auto", name="Payung Auto", tags="buka sendiri · tutup sendiri · cangkuk",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
