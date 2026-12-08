# Kuali + penutup kaca (Drive 1JuhFaHpHYsAZpQmtn8Euj3dkJAVwsYar)
REMOVE = [
    (7.10, 7.52),   # "aa" sebelum "dia tebal"
    (8.40, 9.70),   # gagap "susah nak ke-" (kekal "susah nak kemik")
    (10.69, 11.83), # perkataan tak jelas "…spesialnya" – owner: ayat saat ke-10 cuma "dia tak melekat"
    (13.05, 13.58), # "eh/aa" selepas "melekat"
    (17.94, 19.86), # "bukan bulat macam biasa" (owner: buang) + "okey"
    # 21.59–21.80 = "-ci" dalam "dicuci" (bukan "okey") – dikekalkan (owner: sebutan tak habis)
    (24.92, 26.50), # "berminat" pertama (ulangan)
]
SRC_END = 28.7      # hujung klip (perkataan terakhir "ni" tamat 27.73)
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 19.98
CAPTION_Y = 655

CAPTIONS = [
    (1.17, [("Nak", 0.03, ""), ("masak", 0.33, ""), ("sayur,", 0.65, "box")]),
    (2.03, [("nak", 1.17, ""), ("goreng,", 1.41, "serif")]),
    (3.38, [("nak", 2.03, ""), ("goreng", 2.33, ""), ("ayam,", 2.74, "box")]),
    (4.20, [("semua", 3.38, ""), ("boleh.", 3.65, "serif")]),
    (5.98, [("Siap", 4.25, ""), ("bagi", 4.53, ""), ("penutup", 4.76, "box"), ("lagi.", 5.25, "")]),
    (6.70, [("Dia", 5.98, ""), ("tebal.", 6.13, "serif")]),
    (7.84, [("Susah", 6.70, ""), ("nak", 7.08, ""), ("kemik.", 7.31, "box")]),
    (9.00, [("Dia", 7.90, ""), ("tak", 8.46, ""), ("melekat.", 8.64, "serif")]),
    (10.84, [("Pemegang", 9.00, "box"), ("dia", 9.65, ""), ("pun", 9.87, ""), ("panjang.", 10.08, "serif")]),
    (12.08, [("Ini", 10.84, ""), ("penutup", 11.17, "box"), ("pun,", 11.61, "")]),
    (13.18, [("pemegang", 12.08, ""), ("dia", 12.44, ""), ("panjang.", 12.56, "serif")]),
    (14.85, [("Senang", 13.18, ""), ("nak", 13.65, ""), ("dicuci.", 13.89, "box")]),
    (16.40, [("Harga", 14.85, ""), ("pun", 15.13, ""), ("sangat", 15.31, ""), ("murah.", 15.76, "serif")]),
    (17.80, [("Ada", 16.40, ""), ("pelbagai", 16.63, ""), ("saiz.", 17.10, "box")]),
    (18.57, [("Berminat,", 17.80, ""), ("klik", 18.29, "")]),
    (19.98, [("beg kuning", 18.57, "serif"), ("ni.", 19.15, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **kuali**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=4.20, kicker="01 · SESUAI", title="Semua *boleh*",
         items=[("Masak sayur", 0.33), ("Goreng", 1.41), ("Goreng ayam", 2.74)]),
    dict(kind="icon", start=4.20, end=5.98, kicker="02 · PENUTUP", title="Siap *penutup*", icon="star"),
    dict(kind="icon", start=5.98, end=7.55, kicker="03 · TEBAL", title="Susah *kemik*", icon="shield"),
    dict(kind="icon", start=7.55, end=9.20, kicker="04 · MASAK", title="Tak *melekat*", icon="heart"),
    dict(kind="check", start=9.20, end=13.18, kicker="05 · PEMEGANG", title="Pemegang *panjang*",
         items=[("Kuali", 10.08), ("Penutup", 12.56)]),
    dict(kind="icon", start=13.18, end=14.85, kicker="06 · CUCI", title="Senang *dicuci*", icon="wind"),
    dict(kind="icon", start=14.85, end=16.40, kicker="07 · HARGA", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=0.15, end=16.40, steps=[(0.15, "Sesuai"), (4.20, "Penutup"), (5.98, "Tebal"), (7.55, "Tak melekat"),
                                          (9.20, "Pemegang"), (13.18, "Cuci"), (14.85, "Harga")])
CTA = dict(start=16.40, button_at=17.78, button="Tekan *beg kuning*",
           items=["Siap dengan penutup", "Tebal, susah kemik", "Tak melekat, senang dicuci", "Ada pelbagai saiz"])
