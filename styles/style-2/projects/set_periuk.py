# Set periuk stainless steel 5 pieces (Drive 1S9nD0gW4wqiWDX9RvYpMBLSMD1V65GV0)
REMOVE = [
    (5.70, 6.07),   # "aa" sebelum "ini set periuk"
    (17.80, 19.08), # "okey" + "aa" sebelum "siap ada penutup"
    (20.72, 23.57), # "harga memang sangat berbaloi" pertama (ulangan) + "haa"
]
SRC_END = 27.45     # "kuning" tamat ~26.85
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 21.33
CAPTION_Y = 655

CAPTIONS = [
    (1.19, [("Satu,", 0.01, ""), ("dua,", 0.42, ""), ("tiga,", 0.77, "")]),
    (2.21, [("empat,", 1.19, ""), ("lima.", 1.76, "serif")]),
    (3.67, [("Lima", 2.21, ""), ("pieces", 2.63, "box")]),
    (4.76, [("dalam", 3.36, ""), ("satu", 3.67, ""), ("set", 4.03, "serif")]),
    (5.46, [("dengan", 4.48, ""), ("satu", 4.76, ""), ("harga.", 5.05, "")]),
    (6.95, [("Ini", 5.46, ""), ("set", 5.82, ""), ("periuk,", 6.09, "box")]),
    (8.00, [("dia", 6.77, ""), ("stainless steel,", 6.95, "serif")]),
    (9.15, [("tak", 8.00, ""), ("berkarat.", 8.28, "box")]),
    (10.43, [("Daripada", 9.15, ""), ("saiz", 9.90, ""), ("besar", 10.05, "serif")]),
    (11.32, [("ke", 10.43, ""), ("saiz", 10.58, ""), ("kecil.", 10.96, "box")]),
    (12.82, [("Nak", 11.32, ""), ("buat", 11.68, ""), ("bubur", 11.95, "box"), ("boleh,", 12.25, "")]),
    (14.44, [("nak", 12.82, ""), ("masak", 13.09, ""), ("nasi", 13.51, "serif"), ("boleh,", 13.84, "")]),
    (15.84, [("nak", 14.44, ""), ("gulai", 14.68, "box"), ("pun", 15.14, ""), ("boleh.", 15.35, "")]),
    (17.44, [("Siap", 15.84, ""), ("ada", 16.19, ""), ("penutup", 16.47, "serif"), ("lagi.", 16.88, "")]),
    (18.08, [("Harga", 17.44, ""), ("memang", 17.82, "")]),
    (18.98, [("sangat", 18.08, ""), ("berbaloi.", 18.42, "box")]),
    (19.89, [("Nak", 18.98, ""), ("tahu", 19.20, ""), ("berapa,", 19.38, "serif")]),
    (21.33, [("klik", 19.89, ""), ("beg kuning.", 20.11, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **set periuk**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=5.46, kicker="DAPAT 1 SET", title="5 pieces *satu set*",
         items=[("5 pieces", 2.63), ("Satu set", 3.67), ("Satu harga", 4.76)]),
    dict(kind="icon", start=5.46, end=9.10, kicker="01 · STAINLESS", title="Tak *berkarat*", icon="shield"),
    dict(kind="check", start=9.10, end=11.32, kicker="02 · SAIZ", title="Besar ke *kecil*",
         items=[("Saiz besar", 10.05), ("Saiz kecil", 10.96)]),
    dict(kind="check", start=11.32, end=15.84, kicker="03 · SESUAI", title="Semua *boleh*",
         items=[("Buat bubur", 11.95), ("Masak nasi", 13.51), ("Gulai", 14.68)]),
    dict(kind="icon", start=15.84, end=17.44, kicker="04 · PENUTUP", title="Siap *penutup*", icon="star"),
]
RAIL = dict(start=0.15, end=17.44, steps=[(0.15, "5 pieces"), (5.46, "Stainless"), (9.10, "Saiz"),
                                          (11.32, "Sesuai"), (15.84, "Penutup")])
CTA = dict(start=17.44, button_at=19.13, button="Tekan *beg kuning*",
           items=["5 pieces satu set", "Stainless, tak berkarat", "Siap ada penutup", "Harga sangat berbaloi"])
