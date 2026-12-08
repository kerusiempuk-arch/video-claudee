# Kuali + penutup kaca (Drive 1JuhFaHpHYsAZpQmtn8Euj3dkJAVwsYar)
REMOVE = [
    (8.40, 9.70),   # gagap "susah nak ke-" (kekal "susah nak kemik")
    (13.15, 13.58), # "aa"
    (19.17, 19.86), # "okey"
    (21.48, 21.98), # "okey"
    (24.92, 26.50), # "berminat" pertama (ulangan)
]
SRC_END = 28.7      # hujung klip (perkataan terakhir "ni" tamat 27.73)
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 22.23
CAPTION_Y = 655

CAPTIONS = [
    (1.20, [("Nak", 0.03, ""), ("masak", 0.33, ""), ("sayur,", 0.65, "box")]),
    (2.08, [("nak", 1.20, ""), ("goreng,", 1.44, "serif")]),
    (3.39, [("nak", 2.08, ""), ("goreng", 2.33, ""), ("ayam,", 2.80, "box")]),
    (4.20, [("semua", 3.39, ""), ("boleh.", 3.69, "serif")]),
    (6.00, [("Siap", 4.20, ""), ("bagi", 4.57, ""), ("penutup", 4.97, "box"), ("lagi.", 5.58, "")]),
    (7.20, [("Dia", 6.00, ""), ("tebal.", 6.33, "serif")]),
    (8.24, [("Susah", 7.20, ""), ("nak", 7.58, ""), ("kemik.", 7.81, "box")]),
    (9.90, [("Spesialnya,", 8.24, "serif")]),
    (11.14, [("dia", 9.90, ""), ("tak", 10.24, ""), ("melekat.", 10.57, "box")]),
    (12.44, [("Pemegang", 11.14, "box"), ("dia", 11.55, ""), ("pun", 11.62, ""), ("panjang.", 11.70, "serif")]),
    (13.34, [("Ini", 12.44, ""), ("penutup", 12.77, "box"), ("pun,", 13.09, "")]),
    (14.77, [("pemegang", 13.34, ""), ("dia", 13.88, ""), ("panjang.", 14.06, "serif")]),
    (16.24, [("Buka", 14.77, ""), ("pula", 15.01, ""), ("macam", 15.29, ""), ("biasa.", 15.80, "serif")]),
    (17.36, [("Senang", 16.24, ""), ("nak", 16.62, ""), ("dicuci.", 16.81, "box")]),
    (18.72, [("Harga", 17.36, ""), ("pun", 17.60, ""), ("sangat", 17.79, ""), ("murah.", 18.24, "serif")]),
    (20.00, [("Ada", 18.72, ""), ("pelbagai", 19.05, ""), ("saiz.", 19.49, "box")]),
    (20.72, [("Berminat,", 20.00, ""), ("klik", 20.38, "")]),
    (22.23, [("beg kuning", 20.72, "serif"), ("ni.", 21.30, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **kuali**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=4.20, kicker="01 · SESUAI", title="Semua *boleh*",
         items=[("Masak sayur", 0.33), ("Goreng", 1.44), ("Goreng ayam", 2.33)]),
    dict(kind="icon", start=4.20, end=6.00, kicker="02 · PENUTUP", title="Siap *penutup*", icon="star"),
    dict(kind="icon", start=6.00, end=8.24, kicker="03 · TEBAL", title="Susah *kemik*", icon="shield"),
    dict(kind="icon", start=8.24, end=11.14, kicker="04 · SALUTAN", title="Tak *melekat*", icon="heart"),
    dict(kind="check", start=11.14, end=16.24, kicker="05 · PEMEGANG", title="Pemegang *panjang*",
         items=[("Kuali", 11.70), ("Penutup", 14.06)]),
    dict(kind="icon", start=16.24, end=17.36, kicker="06 · CUCI", title="Senang *dicuci*", icon="wind"),
    dict(kind="icon", start=17.36, end=18.72, kicker="07 · HARGA", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=0.15, end=18.72, steps=[(0.15, "Sesuai"), (4.20, "Penutup"), (6.00, "Tebal"), (8.24, "Tak melekat"),
                                          (11.14, "Pemegang"), (16.24, "Cuci"), (17.36, "Harga")])
CTA = dict(start=18.72, button_at=20.03, button="Tekan *beg kuning*",
           items=["Siap dengan penutup", "Tebal, susah kemik", "Tak melekat, senang dicuci", "Ada pelbagai saiz"])
