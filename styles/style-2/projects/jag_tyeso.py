# Jag / teko termos Tyeso 2.5 liter (Drive 1hrn6wYAUVbvsUCFNWXZSNDkyt1r6chcG) — produk sama pernah diedit: style-1/projects/teko.py
REMOVE = [
    (2.22, 2.68),    # "aa" selepas "teko"
    (13.10, 14.52),  # "okey, aa, ya" sebelum "aku ni size dia"
    (21.34, 21.57),  # "aa" sebelum "satu jag ni"
]
SRC_END = 37.00      # "kuning" tamat ~36.27
TAIL = 1.2
AUDIO_END = 36.36    # bisukan bunyi selepas "beg kuning"

END = 33.22
CAPTION_Y = 655

CAPTIONS = [
    (0.86, [("Ini", 0.16, ""), ("jag", 0.29, "box")]),
    (1.97, [("ataupun", 0.86, ""), ("teko", 1.54, "serif")]),
    (3.77, [("yang", 1.97, ""), ("terbaru", 2.32, "box"), ("daripada", 3.00, "")]),
    (4.72, [("Tyeso.", 3.77, "serif")]),
    (6.08, [("Ini", 4.72, ""), ("rumah", 5.09, ""), ("aku", 5.71, "")]),
    (7.08, [("yang", 6.08, ""), ("lama.", 6.69, "box")]),
    (8.66, [("Ini,", 7.08, ""), ("kalau", 7.80, ""), ("terbalik", 8.13, "box")]),
    (9.34, [("ke", 8.66, ""), ("apa", 8.79, ""), ("semua,", 9.00, "")]),
    (10.16, [("ini", 9.34, ""), ("tak", 9.48, ""), ("tumpah.", 9.68, "serif")]),
    (11.07, [("Ini", 10.16, ""), ("terbalik,", 10.44, "box")]),
    (12.12, [("habis", 11.07, ""), ("tumpah.", 11.42, "serif")]),
    (13.16, [("Aku", 12.12, ""), ("ni", 12.40, ""), ("saiz", 12.60, ""), ("dia", 12.90, "")]),
    (14.09, [("2.5", 13.16, "box"), ("liter,", 13.66, "")]),
    (15.00, [("sangat", 14.09, ""), ("besar.", 14.54, "serif")]),
    (16.54, [("Tetamu", 15.00, ""), ("datang", 15.46, ""), ("ke", 15.93, ""), ("rumah,", 16.09, "")]),
    (17.73, [("untuk", 16.54, ""), ("keluarga", 16.99, "box")]),
    (18.60, [("sama", 17.73, ""), ("ramai,", 18.22, "serif")]),
    (19.40, [("satu", 18.60, ""), ("jag", 19.08, "box"), ("ni", 19.20, "")]),
    (20.52, [("dah", 19.40, ""), ("cukup", 19.64, ""), ("dah.", 20.03, "")]),
    (21.53, [("Ketahanannya,", 20.52, "serif")]),
    (22.68, [("kalau", 21.53, ""), ("air", 21.93, ""), ("panas,", 22.12, "box")]),
    (23.51, [("dia", 22.68, ""), ("boleh", 22.87, ""), ("pergi", 23.19, "")]),
    (24.48, [("sampai", 23.51, ""), ("12 jam.", 23.89, "box")]),
    (25.62, [("Kalau", 24.48, ""), ("air", 24.86, ""), ("sejuk,", 25.09, "serif")]),
    (26.56, [("24 jam.", 25.62, "box")]),
    (28.24, [("Design", 26.56, ""), ("sangat", 26.96, ""), ("menarik.", 27.41, "serif")]),
    (29.62, [("Ada", 28.24, ""), ("pelbagai", 28.36, ""), ("warna,", 29.00, "box")]),
    (31.12, [("ada", 29.62, ""), ("pelbagai", 29.82, ""), ("saiz.", 30.49, "serif")]),
    (31.84, [("Berminat,", 31.12, "")]),
    (33.22, [("klik", 31.84, ""), ("beg kuning.", 32.16, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **jag Tyeso**", x=350, y=860)

CARDS = [
    dict(kind="vs", start=0.15, end=7.08, kicker="ZAMAN SEKARANG", old="Teko lama", new="Jag Tyeso", new_at=3.77),
    dict(kind="check", start=7.08, end=12.12, kicker="01 · TERBALIK", title="Tak *tumpah*",
         items=[("Jag Tyeso tak tumpah", 9.48), ("Teko lama habis tumpah", 11.07)]),
    dict(kind="icon", start=12.12, end=15.00, kicker="02 · SAIZ", title="2.5 liter *besar*", icon="star"),
    dict(kind="check", start=15.00, end=20.52, kicker="03 · SESUAI", title="Keluarga *ramai*",
         items=[("Tetamu datang", 15.46), ("Keluarga ramai", 18.22), ("Satu jag cukup", 19.64)]),
    dict(kind="check", start=20.52, end=26.56, kicker="04 · TAHAN", title="Tahan *lama*",
         items=[("Air panas 12 jam", 23.89), ("Air sejuk 24 jam", 25.62)]),
    dict(kind="icon", start=26.56, end=28.24, kicker="05 · DESIGN", title="Sangat *menarik*", icon="heart"),
]
RAIL = dict(start=0.15, end=28.24, steps=[(0.15, "Tyeso"), (7.08, "Tak tumpah"), (12.12, "2.5 liter"),
                                          (15.00, "Keluarga"), (20.52, "Tahan"), (26.56, "Design")])
CTA = dict(start=28.24, button_at=31.02, button="Tekan *beg kuning*",
           items=["Terbalik tak tumpah", "2.5 liter, sangat besar", "Panas 12 jam, sejuk 24 jam", "Pelbagai warna & saiz"])
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 1.0 work/v1/cover.png --style 2 --kicker "2.5 liter · terbalik tak tumpah" --title "Jag *Tyeso*" --pills "Panas 12 jam,Sejuk 24 jam,Pelbagai warna" --y 1450
