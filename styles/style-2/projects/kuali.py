# Kuali + penutup kaca (Drive 1JuhFaHpHYsAZpQmtn8Euj3dkJAVwsYar)
REMOVE = [
    (7.10, 7.52),   # "aa" sebelum "dia tebal"
    (8.40, 9.70),   # gagap "susah nak ke-" (kekal "susah nak kemik")
    (10.69, 11.42), # "Dayam" tak jelas – owner: "spesialnya" mesti penuh
    (13.05, 13.58), # "eh/aa" selepas "melekat"
    (17.94, 19.86), # "bukan bulat macam biasa" (owner: buang) + "okey"
    # 21.59–21.80 = "-ci" dalam "dicuci" (bukan "okey") – dikekalkan (owner: sebutan tak habis)
    (24.92, 26.50), # "berminat" pertama (ulangan)
]
SRC_END = 28.7      # hujung klip (perkataan terakhir "ni" tamat 27.73)
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 20.39
CAPTION_Y = 655

CAPTIONS = [
    (1.17, [("Nak", 0.03, ""), ("masak", 0.33, ""), ("sayur,", 0.65, "box")]),
    (2.03, [("nak", 1.17, ""), ("goreng,", 1.41, "serif")]),
    (3.38, [("nak", 2.03, ""), ("goreng", 2.33, ""), ("ayam,", 2.74, "box")]),
    (4.20, [("semua", 3.38, ""), ("boleh.", 3.65, "serif")]),
    (5.98, [("Siap", 4.25, ""), ("bagi", 4.53, ""), ("penutup", 4.76, "box"), ("lagi.", 5.25, "")]),
    (6.70, [("Dia", 5.98, ""), ("tebal.", 6.13, "serif")]),
    (7.84, [("Susah", 6.70, ""), ("nak", 7.08, ""), ("kemik.", 7.31, "box")]),
    (8.31, [("Spesialnya,", 7.84, "serif")]),
    (9.41, [("Dia", 8.31, ""), ("tak", 8.87, ""), ("melekat.", 9.05, "serif")]),
    (11.25, [("Pemegang", 9.41, "box"), ("dia", 10.06, ""), ("pun", 10.28, ""), ("panjang.", 10.49, "serif")]),
    (12.49, [("Ini", 11.25, ""), ("penutup", 11.58, "box"), ("pun,", 12.02, "")]),
    (13.59, [("pemegang", 12.49, ""), ("dia", 12.85, ""), ("panjang.", 12.97, "serif")]),
    (15.26, [("Senang", 13.59, ""), ("nak", 14.06, ""), ("dicuci.", 14.30, "box")]),
    (16.81, [("Harga", 15.26, ""), ("pun", 15.54, ""), ("sangat", 15.72, ""), ("murah.", 16.17, "serif")]),
    (18.21, [("Ada", 16.81, ""), ("pelbagai", 17.04, ""), ("saiz.", 17.51, "box")]),
    (18.98, [("Berminat,", 18.21, ""), ("klik", 18.70, "")]),
    (20.39, [("beg kuning", 18.98, "serif"), ("ni.", 19.56, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **kuali**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=4.20, kicker="01 · SESUAI", title="Semua *boleh*",
         items=[("Masak sayur", 0.33), ("Goreng", 1.41), ("Goreng ayam", 2.74)]),
    dict(kind="icon", start=4.20, end=5.98, kicker="02 · PENUTUP", title="Siap *penutup*", icon="star"),
    dict(kind="icon", start=5.98, end=7.55, kicker="03 · TEBAL", title="Susah *kemik*", icon="shield"),
    dict(kind="icon", start=7.55, end=9.61, kicker="04 · SPESIAL", title="Tak *melekat*", icon="heart"),
    dict(kind="check", start=9.61, end=13.59, kicker="05 · PEMEGANG", title="Pemegang *panjang*",
         items=[("Kuali", 10.49), ("Penutup", 12.97)]),
    dict(kind="icon", start=13.59, end=15.26, kicker="06 · CUCI", title="Senang *dicuci*", icon="wind"),
    dict(kind="icon", start=15.26, end=16.81, kicker="07 · HARGA", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=0.15, end=16.81, steps=[(0.15, "Sesuai"), (4.20, "Penutup"), (5.98, "Tebal"), (7.55, "Tak melekat"),
                                          (9.61, "Pemegang"), (13.59, "Cuci"), (15.26, "Harga")])
CTA = dict(start=16.81, button_at=18.19, button="Tekan *beg kuning*",
           items=["Siap dengan penutup", "Tebal, susah kemik", "Tak melekat, senang dicuci", "Ada pelbagai saiz"])
