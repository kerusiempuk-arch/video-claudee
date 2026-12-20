# Teapot TYESO 1000ml (Drive 1kuuwcRjuXPnrOOfrg2CmqVx-H3a7gyMW)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)

REMOVE = [
    (4.10, 4.80),    # "aaa" selepas "1000ml"
    (9.55, 10.015),  # "aa" sebelum "rumah"
    (17.05, 17.75),  # "okay" selepas "tak tumpah"
]
SRC_END = 26.3
TAIL = 1.2
AUDIO_END = 25.60   # bunyi lain pada 26.17 selepas "kuning"

END = 23.96
CAPTION_Y = 655

CAPTIONS = [
    (1.41, [("Teapot", 0.32, "box"), ("daripada", 0.66, "")]),
    (2.90, [("TYESO.", 1.41, "serif"), ("Yang", 2.13, ""), ("aku", 2.30, ""), ("ni", 2.55, "")]),
    (4.25, [("saiz", 2.90, ""), ("1000ml.", 3.04, "box")]),
    (5.24, [("Nak", 4.25, ""), ("tuang", 4.42, ""), ("air,", 4.76, ""), ("kena", 5.05, "")]),
    (6.10, [("tekan", 5.24, ""), ("picu,", 5.50, "box")]),
    (7.00, [("baru", 6.10, ""), ("keluar.", 6.25, "serif")]),
    (7.95, [("Kalau", 7.00, ""), ("tak", 7.28, ""), ("tekan,", 7.45, "")]),
    (8.83, [("air", 7.95, ""), ("tak", 8.20, ""), ("keluar.", 8.39, "box")]),
    (9.94, [("Rumah", 8.83, ""), ("yang", 9.13, ""), ("ada", 9.37, ""), ("anak", 9.59, "")]),
    (10.58, [("kecil", 9.94, "box"), ("tu,", 10.23, "")]),
    (11.47, [("pakai", 10.58, ""), ("ini", 10.90, "")]),
    (12.37, [("lagi", 11.47, ""), ("selamat,", 11.63, "serif")]),
    (13.06, [("sebab", 12.37, ""), ("apa,", 12.67, "")]),
    (14.63, [("kalau", 13.06, ""), ("terbalik", 13.29, "box"), ("ke", 13.85, ""), ("apa", 13.99, "")]),
    (15.70, [("air", 14.63, ""), ("tak", 14.78, ""), ("tumpah.", 14.99, "serif")]),
    (16.91, [("Material", 15.70, ""), ("dia", 16.09, ""), ("pun", 16.31, ""), ("sangat", 16.52, "")]),
    (18.06, [("berkualiti,", 16.91, "box")]),
    (19.66, [("design", 18.06, ""), ("sangat", 18.38, ""), ("menarik.", 18.83, "serif")]),
    (20.70, [("Berminat", 19.66, ""), ("dengan", 20.30, "")]),
    (22.45, [("teapot", 20.70, ""), ("daripada", 20.96, ""), ("TYESO", 21.36, "box"), ("ni,", 21.72, "")]),
    (23.96, [("klik", 22.45, ""), ("beg", 22.68, ""), ("kuning.", 22.81, "serif")]),
]
HOOK = dict(start=0.15, end=2.85, text="review **teapot TYESO**", x=350, y=860)
CARDS = [
    dict(kind="icon", start=2.90, end=4.25, kicker="SAIZ", title="Muat *1000ml*", icon="tag"),
    dict(kind="check", start=4.25, end=8.83, kicker="01 · TEKAN PICU", title="Tekan *baru keluar*",
         items=[("Tekan picu", 5.24), ("Air keluar", 6.25), ("Tak tekan, tak keluar", 8.20)]),
    dict(kind="check", start=8.83, end=15.70, kicker="02 · SELAMAT", title="Lagi *selamat*",
         items=[("Rumah ada anak kecil", 9.59), ("Kalau terbalik", 13.29), ("Air tak tumpah", 14.99)]),
    dict(kind="check", start=15.70, end=19.66, kicker="03 · KUALITI", title="Cantik & *berkualiti*",
         items=[("Material berkualiti", 16.91), ("Design menarik", 18.83)]),
]
RAIL = dict(start=4.25, end=19.66, steps=[(4.25, "Tekan picu"), (8.83, "Selamat"), (15.70, "Berkualiti")])
CTA = dict(start=19.66, button_at=21.76, button="Tekan *beg kuning*",
           items=["Teapot TYESO 1000ml", "Tekan picu, air keluar", "Air tak tumpah"])
