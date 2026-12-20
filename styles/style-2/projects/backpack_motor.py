# Backpack naik motor waterproof (Drive 1iuXBYNFed8kSMiYx3JKcvgzL92SNblE4)
REMOVE = [
    (5.48, 5.85),   # "okay" selepas "poket pun sangat banyak"
    (7.12, 7.90),   # "naik, nak tengok ni" (arahan pada jurukamera) – "atas" tamat 7.09 (owner: atas tak habis)
    (10.15, 11.95), # "aa, tengok"
    (15.20, 15.70), # "okay" selepas "selesa"
    (17.45, 17.88), # "aa"
    (23.95, 24.45), # "okay" selepas "tak basah"
]
SRC_END = 29.0      # "kuning" tamat ~28.30, video habis 29.03
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 22.88
CAPTION_Y = 655

CAPTIONS = [
    (1.62, [("Backpack", 0.11, "box"), ("naik", 0.76, ""), ("motor", 1.14, "serif")]),
    (2.95, [("sangat", 1.62, ""), ("sesuai.", 2.20, "box")]),
    (4.03, [("Dia", 2.95, ""), ("waterproof.", 3.29, "box")]),
    (5.48, [("Poket", 4.03, "box"), ("pun", 4.34, ""), ("sangat", 4.55, ""), ("banyak,", 4.96, "serif")]),
    (6.83, [("Daripada", 5.48, ""), ("atas", 5.88, "serif")]),
    (7.86, [("sampai", 6.83, ""), ("ke", 7.21, ""), ("bawah.", 7.33, "box")]),
    (9.10, [("Ada", 7.86, ""), ("poket", 8.11, "box"), ("dia.", 8.52, "")]),
    (10.06, [("Tali", 9.20, "box"), ("dia", 9.47, ""), ("pun", 9.68, "")]),
    (11.56, [("sangat", 10.06, ""), ("selesa.", 10.46, "serif")]),
    (12.65, [("Macam", 11.56, ""), ("ni", 11.87, ""), ("tali", 12.01, ""), ("dia.", 12.28, "box")]),
    (13.72, [("Ada", 12.65, ""), ("span.", 13.20, "box")]),
    (14.33, [("Naik", 13.72, ""), ("motor", 13.95, "serif")]),
    (15.07, [("hujan-hujan,", 14.33, "box")]),
    (16.27, [("nak", 15.07, ""), ("ke", 15.35, ""), ("apa", 15.45, ""), ("semua.", 15.68, "serif")]),
    (17.22, [("Barang", 16.27, "box"), ("kat", 16.67, ""), ("dalam", 16.87, "")]),
    (17.68, [("selamat,", 17.22, "serif")]),
    (18.64, [("dia", 17.68, ""), ("tak", 17.88, ""), ("basah.", 18.08, "box")]),
    (19.81, [("Harga", 18.64, ""), ("sangat", 18.92, ""), ("murah.", 19.34, "serif")]),
    (21.12, [("Berminat", 19.81, ""), ("dengan", 20.21, ""), ("backpack", 20.69, "box"), ("ni,", 21.01, "")]),
    (22.88, [("dapatkan", 21.12, ""), ("di", 21.62, ""), ("beg kuning.", 21.69, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **backpack**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=4.03, kicker="01 · NAIK MOTOR", title="Sangat *sesuai*",
         items=[("Naik motor", 1.14), ("Waterproof", 3.29)]),
    dict(kind="check", start=4.03, end=9.10, kicker="02 · POKET", title="Poket *banyak*",
         items=[("Sangat banyak", 4.96), ("Atas sampai bawah", 7.33)]),
    dict(kind="check", start=9.10, end=13.72, kicker="03 · TALI", title="Tali *selesa*",
         items=[("Sangat selesa", 10.46), ("Ada span", 13.20)]),
    dict(kind="check", start=13.72, end=18.64, kicker="04 · KALIS AIR", title="Barang *tak basah*",
         items=[("Hujan-hujan", 14.33), ("Barang selamat", 17.22), ("Tak basah", 18.08)]),
]
RAIL = dict(start=0.15, end=18.64, steps=[(0.15, "Naik motor"), (4.03, "Poket"), (9.10, "Tali"), (13.72, "Kalis air")])
CTA = dict(start=18.64, button_at=20.68, button="Tekan *beg kuning*",
           items=["Sesuai naik motor", "Waterproof, tak basah", "Poket banyak", "Harga sangat murah"])
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 27.6 work/v1/cover.png --style 2 --kicker "naik motor · waterproof" --title "Backpack *kalis air*" --pills "Poket banyak,Tali selesa" --y 860
