# Bekas ais silikon (Drive 1mKpgRV0LnY0TrNvjiKJAcwo2fKg4-rcJ)
REMOVE = [
    (0.24, 0.57),    # "Aaa,"
    (3.26, 3.64),    # "Haa,"
    (6.58, 13.30),   # "haa" + "Aku, aa, ni letak, ni letak. Nah ni, aku siap," (serpihan tak habis)
    (14.74, 20.60),  # "Okay, letak saja dalam peti kat rumah kita. Tak payah tunjuk dah. Lepas, okey" (ulang -> simpan "letak saja dalam peti bahagian beku")
    (23.25, 26.90),  # "Okay, nanti air ni akan menge-" (cubaan pertama)
    (30.44, 30.80),  # "Nah,"
    (33.76, 34.00),  # "haa,"
    (36.05, 36.23),  # "Okay,"
    (39.48, 39.93),  # "Haa,"
    (44.92, 46.30),  # "Nah, bekas pun dah s-" (cubaan pertama)
]
SRC_END = 53.2
TAIL = 1.2
PUNCH_Y = 0.25

END = 28.72
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk air / ais

C_ = lambda end, *ws: (end, [(w, t, h) for w, t, h in ws])
CAPTIONS = [
    C_(0.94, ("Aku", 0.00, False), ("dah", 0.22, False), ("siap", 0.38, False)),
    C_(1.86, ("isi", 0.94, False), ("air", 1.42, True), ("kat", 1.64, False)),
    C_(2.45, ("dalam", 1.86, False), ("ni", 2.16, False)),
    C_(3.24, ("Sekarang", 2.50, False), ("aku", 3.00, False)),
    C_(3.96, ("nak", 3.24, False), ("letak", 3.36, True)),
    C_(4.66, ("dalam", 3.96, False), ("peti", 4.28, True)),
    C_(5.20, ("rumah", 4.66, False), ("aku", 4.88, False)),
    C_(5.66, ("Buat", 5.20, False), ("dua", 5.44, True)),
    C_(6.35, ("bekas", 5.66, False), ("ni", 6.06, False)),
    C_(7.08, ("Letak", 6.40, False), ("saja", 6.58, False), ("dalam", 6.82, False)),
    C_(7.94, ("peti", 7.08, False), ("bahagian", 7.64, False)),
    C_(8.70, ("beku", 7.94, True)),
    C_(9.44, ("Nanti", 8.74, False), ("air", 8.92, False), ("ni", 9.24, False)),
    C_(10.36, ("akan", 9.44, False), ("mengeras", 9.74, True)),
    C_(11.12, ("dan", 10.36, False), ("akan", 10.58, False), ("menjadi", 10.76, False)),
    C_(11.80, ("ais", 11.12, True)),
    C_(12.66, ("Jadinya", 11.82, False), ("nak", 12.02, False), ("minum", 12.28, False)),
    C_(13.64, ("ais", 12.66, False), ("sejuk", 13.18, True)),
    C_(14.20, ("ini", 13.64, False), ("saja", 13.90, False)),
    C_(15.22, ("Sangat", 14.22, False), ("sesuai", 14.68, True)),
    C_(16.32, ("setakat", 15.22, False), ("nak", 15.90, False), ("minum", 16.06, False)),
    C_(17.30, ("sendiri", 16.32, False), ("kat", 16.62, False), ("rumah", 16.84, True)),
    C_(18.10, ("Tak", 17.32, False), ("ada", 17.40, False), ("masalah", 17.54, True)),
    C_(19.36, ("Ada", 18.14, False), ("kuning", 18.72, True)),
    C_(20.48, ("ada", 19.36, False), ("biru", 19.70, True)),
    C_(21.48, ("ada", 20.48, False), ("ungu", 20.90, True)),
    C_(22.80, ("ada", 21.48, False), ("pink", 22.12, True)),
    C_(23.44, ("Bekas", 22.84, False), ("pun", 23.12, False), ("dah", 23.28, False)),
    C_(24.50, ("nampak", 23.44, False), ("sangat", 23.68, False), ("menarik", 23.92, True)),
    C_(25.28, ("Berminat", 24.54, False), ("dengan", 24.90, False)),
    C_(26.26, ("bekas", 25.28, True), ("untuk", 25.96, False)),
    C_(27.20, ("ais", 26.26, False), ("cute", 26.60, True), ("ni", 26.78, False)),
    C_(28.72, ("Dapatkan", 27.20, False), ("di", 27.50, False), ("beg", 27.60, True), ("kuning", 27.76, True)),
]
HOOK = dict(end=5.20, y=100, kicker="bekas ais paling", title="senang",
            options=[("Isi air", "01"), ("Letak dalam peti", "02")], select_at=[0.94, 3.36])
SECTIONS = [
    (5.20, 11.80, "kelebihan", "1 / 3", "terus jadi ais"),
    (11.80, 18.10, "kelebihan", "2 / 3", "minum di rumah"),
    (18.10, 24.50, "kelebihan", "3 / 3", "banyak warna"),
]
STICKERS = [
    (5.44, 8.70, "2 bekas", 80, 260, 2.0),
    (7.64, 8.70, "peti beku ❄", 130, 340, -1.5),
    (12.66, 14.20, "ais sejuk ✓", 700, 260, 2.0),
    (14.68, 18.05, "sesuai di rumah", 80, 260, 2.0),
    (17.40, 18.05, "tak ada masalah ✓", 130, 340, -1.5),
    (18.72, 22.80, "kuning · biru", 50, 260, 2.0),
    (20.90, 22.80, "ungu", 110, 340, -1.5),
    (22.12, 22.80, "pink ✓", 80, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [
    (10.76, 11.78, "ais", True),
]
CTA = dict(title="menarik", title_at=24.50, title_y=840, card_at=24.70, card_y=1460,
           card_label="Bekas Ais", name="Bekas Ais", tags="senang · ais sejuk · 4 warna",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))

# ---------- cover photo (tools/cover.py) – `at` ikut masa video ASAL
COVERS = [
    dict(at=49.5, name="Bekas Ais", points=["Senang buat ais", "Ais sejuk", "4 warna"]),
    dict(at=1.5, name="Bekas Ais", points=["Isi air", "Letak peti beku", "Terus jadi ais"]),
]
