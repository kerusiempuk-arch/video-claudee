# Pelekat Lipas & Cicak (Drive 1hl2TjWFZGNBgS9E1Mo7Q31uYZgOfuxhl)
# Bina: python3 -I styles/style-2/build.py work/pelekat_lipas/raw.mp4 styles/style-2/projects/pelekat_lipas.py work/pelekat_lipas/hf
# Cover: python3 -I tools/cover/make_cover.py <raw> 6.3 cover.png --style 2 --kicker "lipas · cicak" --title "Pelekat lipas & *cicak*" --pills "10 pieces,Umpan disediakan,Harga murah" --y 1350

REMOVE = [
    (0.00, 0.42),    # senyap pembuka
    (2.64, 3.12),    # "aa, ni"
    (8.74, 9.36),    # "aa" sebelum "nanti"
    (11.38, 12.46),  # "okey, aa"
    (15.98, 16.17),  # "aa" sebelum "umpan"
    (18.72, 20.62),  # "okey. Satu," – simpan "satu pek"
]
SRC_END = 31.66
AUDIO_END = 30.75    # selepas "kuning" penuh
TAIL = 1.2

END = 25.25
CAPTION_Y = 1330      # mencangkung, muka rendah (dagu ~740) & produk 870–1310 → kapsyen bawah produk, bukan 655 (tutup mulut)

CAPTIONS = [
    (1.49, [("Pelekat", 0.15, ""), ("lipas", 0.79, "box")]),
    (2.22, [("dan", 1.54, ""), ("cicak.", 1.73, "serif")]),
    (3.32, [("Aku", 2.28, ""), ("nak", 2.52, ""), ("tampal", 2.76, "box"), ("kat", 3.20, "")]),
    (4.70, [("bawah", 3.37, ""), ("dapur", 3.52, "serif"), ("rumah", 3.90, ""), ("aku.", 4.36, "")]),
    (6.24, [("Mana", 4.80, ""), ("tahu", 5.17, ""), ("takut", 5.59, ""), ("ada", 5.96, "")]),
    (7.70, [("lipas", 6.29, "box"), ("ataupun", 6.64, ""), ("cicak", 7.18, "box"), ("ke.", 7.50, "")]),
    (8.92, [("Nanti", 7.79, ""), ("dia", 8.30, ""), ("melekat", 8.50, "serif")]),
    (9.55, [("kat", 8.94, ""), ("sini.", 9.13, "")]),
    (11.12, [("Kita", 9.62, ""), ("buka", 9.90, ""), ("pelekat", 10.20, "box"), ("dia ni,", 10.66, "")]),
    (11.95, [("nanti", 11.20, ""), ("kita", 11.44, ""), ("letak", 11.71, "")]),
    (13.05, [("umpan", 12.00, "serif"), ("dia", 12.36, ""), ("kat", 12.55, ""), ("sini.", 12.73, "")]),
    (14.16, [("Umpan", 12.93, "box"), ("beli", 13.81, ""), ("ni,", 14.01, "")]),
    (15.56, [("dia", 14.21, ""), ("sediakan", 14.41, ""), ("sekali.", 14.94, "serif")]),
    (16.61, [("Satu", 15.61, ""), ("pek,", 16.11, "")]),
    (18.76, [("dia", 16.71, ""), ("bagi", 16.91, ""), ("10 pieces", 17.31, "box"), ("semua.", 18.24, "")]),
    (20.21, [("Harga", 18.81, ""), ("pun", 19.03, ""), ("sangat", 19.23, ""), ("murah.", 19.65, "serif")]),
    (21.23, [("Berminat", 20.27, ""), ("dengan", 20.78, "")]),
    (23.11, [("pelekat", 21.31, ""), ("cicak", 21.91, "box"), ("dan", 22.31, ""), ("lipas ni,", 22.64, "")]),
    (25.25, [("dapatkan", 23.21, ""), ("di", 23.61, ""), ("beg kuning", 23.76, "serif")]),
]

HOOK = dict(start=0.15, end=2.28, text="review **pelekat lipas & cicak**", x=290, y=1470)  # bawah kapsyen

CARDS = [
    dict(kind="check", start=2.28, end=9.55, kicker="01 · TAMPAL", title="Bawah *dapur*",
         items=[("Lipas", 6.29), ("Cicak", 7.18), ("Dia melekat", 8.50)]),
    dict(kind="check", start=9.55, end=15.56, kicker="02 · CARA GUNA", title="Buka & *letak*",
         items=[("Buka pelekat", 9.90), ("Letak umpan", 12.00), ("Umpan disediakan sekali", 14.94)]),
    dict(kind="check", start=15.56, end=20.22, kicker="03 · MURAH", title="Sangat *murah*",
         items=[("Satu pek 10 pieces", 17.31), ("Harga sangat murah", 19.65)]),
]
RAIL = dict(start=2.28, end=20.22, steps=[(2.28, "Tampal"), (9.55, "Cara guna"), (15.56, "Murah")])
CTA = dict(start=20.22, button_at=23.01, button="Tekan *beg kuning*",
           items=["Lipas & cicak melekat", "Umpan disediakan sekali", "Satu pek 10 pieces", "Harga sangat murah"])
