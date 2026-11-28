# Pencakar mini / penggembur tanah (Drive 17UunrScUAnRi4fIa31gAJHZNLTmhmppr)
REMOVE = [
    (0.0, 0.49),     # "Haa,"
    (2.70, 3.71),    # "Okay, aa,"
    (6.16, 6.90),    # "okay."
    (9.16, 10.15),   # "okay. Aa,"
    (11.18, 11.55),  # "okay."
    (16.02, 16.47),  # "Okay,"
    (20.10, 20.77),  # "aa,"
    (23.30, 24.27),  # "okay. Aa,"
    (28.74, 29.37),  # "okay. Aa,"
    (31.10, 31.60),  # "aa,"
    (35.45, 36.07),  # "aa,"
    (36.82, 38.50),  # "okay."
    (39.62, 44.62),  # "Sesuai tu nak gembur pokok bunga, pokok-pokok sayur." – diulang, simpan ayat kedua
    (46.05, 46.31),  # "aa," sebelum "tanah"
]
SRC_END = 51.97
TAIL = 0.7
# --- overlay, masa ikut video SELEPAS dipotong
END = 34.10
CAPTION_Y = 655

CAPTIONS = [
    (1.18, [("Tengok", 0.05, ""), ("pencakar", 0.37, "box"), ("kecil", 0.87, "")]),
    (2.25, [("saja", 1.18, ""), ("saiz", 1.56, "serif"), ("dia.", 1.90, "")]),
    (3.46, [("Pemegang", 2.25, "box"), ("dia", 2.90, ""), ("pun", 3.17, "")]),
    (4.74, [("selesa,", 3.46, "serif"), ("anti slip.", 4.00, "box")]),
    (6.04, [("Dia", 4.74, ""), ("ada", 5.00, ""), ("bagi", 5.22, ""), ("atas", 5.60, "box")]),
    (7.00, [("dan", 6.04, ""), ("bahagian", 6.25, ""), ("bawah.", 6.63, "serif")]),
    (8.05, [("Bawah", 7.00, ""), ("ni", 7.35, ""), ("dia", 7.49, ""), ("tajam.", 7.74, "box")]),
    (9.04, [("Nak", 8.05, ""), ("gembur", 8.26, "serif"), ("pokok,", 8.61, "")]),
    (10.60, [("nak", 9.04, ""), ("buang", 9.28, ""), ("rumput-rumput", 9.56, "box"), ("kecil", 10.27, "")]),
    (11.46, [("sekitar", 10.60, ""), ("pokok,", 11.05, "")]),
    (12.00, [("sangat", 11.46, ""), ("sesuai.", 11.71, "serif")]),
    (13.18, [("Tengok", 12.00, ""), ("cara", 12.36, "box"), ("aku", 12.74, ""), ("guna,", 12.79, "")]),
    (14.31, [("macam", 13.18, ""), ("ni", 13.46, ""), ("saja.", 13.58, "serif")]),
    (16.05, [("Aku", 14.31, ""), ("nak", 14.62, ""), ("gembur", 14.93, "box"), ("tanah", 15.47, "")]),
    (17.00, [("sekitar", 16.05, ""), ("pokok", 16.36, ""), ("ni.", 16.81, "")]),
    (18.00, [("Aku", 17.00, ""), ("buat", 17.13, ""), ("macam", 17.33, ""), ("tu", 17.51, ""), ("saja.", 17.59, "serif")]),
    (19.07, [("Bahagian", 18.00, ""), ("atas", 18.57, "box"), ("ni", 18.97, "")]),
    (20.42, [("untuk", 19.07, ""), ("nak", 19.54, ""), ("pecahkan", 19.74, "serif")]),
    (22.00, [("batu-batu", 20.42, "box"), ("yang", 21.16, ""), ("kecil.", 21.48, "")]),
    (23.59, [("Kita", 22.00, ""), ("ketuk", 22.33, "box"), ("macam", 22.49, ""), ("tu", 22.83, ""), ("saja.", 23.00, "")]),
    (25.00, [("Batu-batu", 23.59, ""), ("yang", 24.25, ""), ("besar", 24.56, "box")]),
    (26.00, [("ataupun", 25.00, ""), ("tanah", 25.17, ""), ("yang", 25.46, ""), ("mengeras,", 25.74, "serif")]),
    (26.89, [("dia", 26.00, ""), ("akan", 26.14, ""), ("jadi", 26.33, ""), ("hancur.", 26.52, "box")]),
    (27.49, [("Agak", 26.89, ""), ("sangat", 26.95, ""), ("murah.", 27.18, "serif")]),
    (28.54, [("Sesuai", 27.49, ""), ("untuk", 27.77, ""), ("nak", 28.04, ""), ("gemburkan", 28.15, "box")]),
    (29.67, [("pokok,", 28.54, ""), ("tanah", 29.14, "")]),
    (31.02, [("sekitar", 29.67, ""), ("pokok-pokok", 29.92, ""), ("bunga,", 30.59, "serif")]),
    (31.94, [("pokok", 31.02, ""), ("sayur.", 31.33, "box")]),
    (32.90, [("Berminat,", 31.94, ""), ("dapatkan", 32.34, "")]),
    (34.10, [("di", 32.90, ""), ("beg kuning", 32.95, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **pencakar mini**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=0.37, end=2.25, kicker="01 · SAIZ", title="Saiz *kecil*", icon="star"),
    dict(kind="check", start=2.25, end=4.74, kicker="02 · PEMEGANG", title="Grip *selesa*",
         items=[("Pemegang selesa", 3.46), ("Anti slip", 4.00)]),
    dict(kind="check", start=4.74, end=8.05, kicker="03 · DUA FUNGSI", title="Atas & *bawah*",
         items=[("Bahagian atas", 5.60), ("Bahagian bawah", 6.63), ("Bawah tajam", 7.74)]),
    dict(kind="check", start=8.05, end=12.00, kicker="04 · SESUAI", title="Jaga *pokok*",
         items=[("Gembur pokok", 8.26), ("Buang rumput kecil", 9.56)]),
    dict(kind="icon", start=12.00, end=18.00, kicker="05 · CARA GUNA", title="Gembur *tanah*", icon="bolt"),
    dict(kind="check", start=18.00, end=27.49, kicker="06 · BAHAGIAN ATAS", title="Pecah *batu*",
         items=[("Batu-batu kecil", 20.42), ("Batu besar & tanah keras", 24.56), ("Jadi hancur", 26.52)]),
    dict(kind="check", start=27.49, end=31.24, kicker="07 · SESUAI", title="Bunga & *sayur*",
         items=[("Gembur tanah", 28.15), ("Pokok bunga", 30.59), ("Pokok sayur", 31.33)]),
]
RAIL = dict(start=0.37, end=31.24, steps=[(0.37, "Saiz"), (2.25, "Pemegang"), (4.74, "Dua fungsi"), (8.05, "Pokok"),
                                          (12.00, "Cara guna"), (18.00, "Pecah batu"), (27.49, "Bunga & sayur")])
CTA = dict(start=31.24, button_at=32.34, button="Tekan *beg kuning*",
           items=["Pemegang selesa, anti slip", "Atas & bawah – bawah tajam", "Pecah batu & tanah keras", "Agak sangat murah"])
