# Tai Chi Wellness Patch (Drive 1EaLq174A_ATSPQoEie8XxcZxziwXMyrJ)
REMOVE = [
    (2.40, 2.72),    # "okey"
    (2.94, 3.31),    # "ah" sebelum "untuk"
    (4.86, 5.22),    # "okay/ya" sebelum "Yang lemah-lemah"
    (14.95, 22.20),  # "Okay" + "Semenjak pakai ini, nak tahu…" (ayat tergantung; simpan "Apa pun yang nak tahu…")
    (26.35, 27.37),  # "okey" + "haa" sebelum "Cuba dapatkan"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.44
HEAD_Y = 80           # kepala dekat atas (duduk bersila, punch-in) – tiada pil label semasa tajuk
LABEL_Y = 46
PHOTO = dict(at=1.6, crop=(0, 975, 500, 400))   # bungkusan kuning "TAI CHI WELLNESS PATCH"
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.34, [("Tai", 0.00, True), ("Chi", 0.40, True), ("Wellness", 0.62, True), ("Patch", 1.10, True)]),
    (2.98, [("untuk", 1.34, False), ("tenaga", 1.76, True), ("lelaki", 2.28, True)]),
    (3.94, [("yang", 2.98, False), ("lemah-lemah", 3.30, False)]),
    (4.62, [("pakai", 3.94, False), ("ini", 4.38, False)]),
    (5.22, [("Cara", 4.62, False), ("dia", 4.90, False)]),
    (5.94, [("sebelum", 5.22, False), ("tidur", 5.60, True)]),
    (7.26, [("tampal", 5.94, False), ("ni", 6.40, False), ("kat", 6.56, False), ("pinggang", 6.68, True)]),
    (8.06, [("Bangun", 7.26, False), ("tidur", 7.56, True)]),
    (8.80, [("baru", 8.06, False), ("buka", 8.20, True)]),
    (9.58, [("Setiap", 8.80, False), ("patch", 9.12, True), ("ni", 9.34, False)]),
    (10.62, [("kita", 9.58, False), ("boleh", 9.88, False), ("guna", 10.08, False)]),
    (11.58, [("banyak", 10.62, True), ("kali", 10.96, True)]),
    (12.64, [("Apa", 11.58, False), ("pun", 11.78, False), ("yang", 12.00, False), ("nak", 12.34, False)]),
    (13.62, [("tahu", 12.64, False), ("dia", 13.06, False), ("punya", 13.28, False)]),
    (14.95, [("potensi", 13.62, True), ("dia", 14.22, False), ("macam", 14.32, False), ("mana", 14.54, False)]),
]
HOOK = dict(end=2.95, x=40, y=440, kicker="Wellness patch", title="Tai Chi.", title_at=0.20,
            sub=[(G(("Untuk ", False), ("tenaga lelaki", True), (".", False)), 1.34)])
LABELS = [  # (mula, tamat, teks)
    # tiada pil label: tajuk panjang bertindih pil

]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.98, 4.60, G(("Lemah? ", False), ("Pakai ini.", True))),
    (11.58, 14.95, G(("Nak tahu ", False), ("potensi?", True))),
]
PANELS = [
    dict(start=4.62, end=11.50, label="cara guna", title=("Cara", "pakai."),
         items=[(5.94, "01", G(("Tampal di ", False), ("pinggang", True))),
                (7.26, "02", G(("Buka bila ", False), ("bangun", True))),
                (10.08, "03", G(("Guna ", False), ("banyak kali", True)))]),
]
CTA = dict(at=14.98, y=1150, kicker="TENAGA LELAKI", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
           desc=G(("Tampal sebelum tidur. ", False), ("Guna banyak kali", True), (".", False)),
           button="Tekan beg kuning", button_at=15.08)
COVERS = [  # at = masa video ASAL
    dict(at=1.6, label="tenaga lelaki", kicker="Untuk tenaga lelaki", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[G(("Tampal ", False), ("sebelum tidur", True))]),
    dict(at=13.0, label="cara guna", kicker="Tampal kat pinggang", name=[G(("Tai Chi", False)), G(("Wellness Patch", True))],
         points=[G(("Guna ", False), ("banyak kali", True))]),
]
