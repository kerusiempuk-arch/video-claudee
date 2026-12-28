# Pelekat Bismillah (Drive 1aLWc4fMKowhpCgn3UIqVSBaAQJB_KpLr)
# Cover: make_cover.py raw.mp4 17.8 --style 2 --kicker "kereta · rumah" --title "Pelekat *Bismillah*" --pills "Cermin belakang,Dinding rumah,Mana-mana tempat" --y 1300
REMOVE = [
    (0.0, 1.13),     # bunyi latar sebelum "Pelekat"
    (4.80, 5.54),    # "ok" + "a" sebelum "sesuai"
    (8.85, 9.475),   # "a" ... "a-" sebelum "cermin belakang"
    (11.98, 13.70),  # "dinding ke, mana-mana" kali pertama (diulang)
]
SRC_END = 23.35      # lepas ni dia melangkah ke kamera
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 18.45
CAPTION_Y = 1325      # muka & pelekat naik turun (kamera), pelekat y ~640-1165 -> caption di bawah pelekat, atas kad

CAPTIONS = [
    (0.70, [("Pelekat", 0.12, "")]),
    (2.50, [("Bismillahirrahmanirrahim,", 0.78, "box")]),
    (3.62, [("Allah,", 2.55, ""), ("Muhammad.", 3.03, "serif")]),
    (4.50, [("Sesuai", 3.66, ""), ("tampal", 4.11, "box")]),
    (5.80, [("pada", 4.53, ""), ("dalam", 4.80, ""), ("kereta,", 5.10, "serif")]),
    (6.72, [("pada", 5.91, ""), ("cermin,", 6.15, "box")]),
    (8.05, [("cermin", 6.75, ""), ("belakang", 7.20, "")]),
    (9.20, [("atau", 8.10, ""), ("di", 8.40, ""), ("rumah,", 8.52, "serif")]),
    (10.50, [("di", 9.24, ""), ("mana", 9.36, ""), ("dinding", 9.69, "box"), ("ke,", 10.17, "")]),
    (11.42, [("ataupun", 10.56, ""), ("mana-mana", 10.80, ""), ("tempat,", 11.19, "")]),
    (12.30, [("ia", 11.46, ""), ("sesuai.", 11.64, "serif")]),
    (13.45, [("Sebagai", 12.36, ""), ("tanda", 12.75, ""), ("peringatan", 13.02, "box")]),
    (14.45, [("sebelum", 13.50, ""), ("kita", 13.86, ""), ("nak", 14.25, "")]),
    (15.02, [("memulakan", 14.49, "serif")]),
    (16.30, [("sesuatu", 15.06, ""), ("perkara.", 15.63, "")]),
    (17.26, [("Berminat,", 16.35, ""), ("dapatkan", 16.98, "")]),
    (18.45, [("di", 17.28, ""), ("beg kuning.", 17.37, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **pelekat Bismillah**", x=290, y=1225)

CARDS = [
    dict(kind="check", start=0.2, end=3.62, kicker="01 · PELEKAT", title="Pelekat *Bismillah*",
         items=[("Bismillahirrahmanirrahim", 0.78), ("Allah", 2.55), ("Muhammad", 3.03)]),
    dict(kind="check", start=3.62, end=8.06, kicker="02 · KERETA", title="Tampal di *kereta*",
         items=[("Dalam kereta", 4.80), ("Pada cermin", 6.15), ("Cermin belakang", 7.20)]),
    dict(kind="check", start=8.06, end=12.30, kicker="03 · SESUAI", title="Mana-mana *tempat*",
         items=[("Di rumah", 8.52), ("Pada dinding", 9.69), ("Mana-mana tempat", 10.80)]),
    dict(kind="icon", start=12.30, end=14.45, kicker="04 · PERINGATAN", title="Tanda *peringatan*", icon="heart"),
]
RAIL = dict(start=0.2, end=14.45, steps=[(0.2, "Bismillah"), (3.62, "Kereta"), (8.06, "Rumah"), (12.30, "Peringatan")])
CTA = dict(start=14.45, button_at=16.25, button="Tekan *beg kuning*",
           items=["Pelekat Bismillah", "Kereta & rumah", "Mana-mana tempat"])
