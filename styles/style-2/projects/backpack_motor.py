# Backpack naik motor waterproof (Drive 1iuXBYNFed8kSMiYx3JKcvgzL92SNblE4)
REMOVE = [
    (5.48, 5.85),   # "okay" selepas "poket pun sangat banyak"
    (6.62, 7.90),   # "naik, nak tengok ni" (arahan pada jurukamera)
    (10.15, 11.95), # "aa, tengok"
    (15.20, 15.70), # "okay" selepas "selesa"
    (17.45, 17.88), # "aa"
    (23.95, 24.45), # "okay" selepas "tak basah"
]
SRC_END = 29.0      # "kuning" tamat ~28.30, video habis 29.03
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 22.38
CAPTION_Y = 655

CAPTIONS = [
    (1.62, [("Backpack", 0.11, "box"), ("naik", 0.76, ""), ("motor", 1.14, "serif")]),
    (2.95, [("sangat", 1.62, ""), ("sesuai.", 2.20, "box")]),
    (4.03, [("Dia", 2.95, ""), ("waterproof.", 3.29, "box")]),
    (5.48, [("Poket", 4.03, "box"), ("pun", 4.34, ""), ("sangat", 4.55, ""), ("banyak,", 4.96, "serif")]),
    (6.33, [("Daripada", 5.48, ""), ("atas", 5.88, "serif")]),
    (7.36, [("sampai", 6.33, ""), ("ke", 6.71, ""), ("bawah.", 6.83, "box")]),
    (8.60, [("Ada", 7.36, ""), ("poket", 7.61, "box"), ("dia.", 8.02, "")]),
    (9.56, [("Tali", 8.70, "box"), ("dia", 8.97, ""), ("pun", 9.18, "")]),
    (11.06, [("sangat", 9.56, ""), ("selesa.", 9.96, "serif")]),
    (12.15, [("Macam", 11.06, ""), ("ni", 11.37, ""), ("tali", 11.51, ""), ("dia.", 11.78, "box")]),
    (13.22, [("Ada", 12.15, ""), ("span.", 12.70, "box")]),
    (13.83, [("Naik", 13.22, ""), ("motor", 13.45, "serif")]),
    (14.57, [("hujan-hujan,", 13.83, "box")]),
    (15.77, [("nak", 14.57, ""), ("ke", 14.85, ""), ("apa", 14.95, ""), ("semua.", 15.18, "serif")]),
    (16.72, [("Barang", 15.77, "box"), ("kat", 16.17, ""), ("dalam", 16.37, "")]),
    (17.18, [("selamat,", 16.72, "serif")]),
    (18.14, [("dia", 17.18, ""), ("tak", 17.38, ""), ("basah.", 17.58, "box")]),
    (19.31, [("Harga", 18.14, ""), ("sangat", 18.42, ""), ("murah.", 18.84, "serif")]),
    (20.62, [("Berminat", 19.31, ""), ("dengan", 19.71, ""), ("backpack", 20.19, "box"), ("ni,", 20.51, "")]),
    (22.38, [("dapatkan", 20.62, ""), ("di", 21.12, ""), ("beg kuning.", 21.19, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **backpack**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=4.03, kicker="01 · NAIK MOTOR", title="Sangat *sesuai*",
         items=[("Naik motor", 1.14), ("Waterproof", 3.29)]),
    dict(kind="check", start=4.03, end=8.60, kicker="02 · POKET", title="Poket *banyak*",
         items=[("Sangat banyak", 4.96), ("Atas sampai bawah", 6.83)]),
    dict(kind="check", start=8.60, end=13.22, kicker="03 · TALI", title="Tali *selesa*",
         items=[("Sangat selesa", 9.96), ("Ada span", 12.70)]),
    dict(kind="check", start=13.22, end=18.14, kicker="04 · KALIS AIR", title="Barang *tak basah*",
         items=[("Hujan-hujan", 13.83), ("Barang selamat", 16.72), ("Tak basah", 17.58)]),
]
RAIL = dict(start=0.15, end=18.14, steps=[(0.15, "Naik motor"), (4.03, "Poket"), (8.60, "Tali"), (13.22, "Kalis air")])
CTA = dict(start=18.14, button_at=20.18, button="Tekan *beg kuning*",
           items=["Sesuai naik motor", "Waterproof, tak basah", "Poket banyak", "Harga sangat murah"])
