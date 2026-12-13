# Set periuk stainless steel 5 pieces (Drive 1S9nD0gW4wqiWDX9RvYpMBLSMD1V65GV0)
REMOVE = [
    (5.70, 6.07),   # "aa" sebelum "ini set periuk"
    (7.33, 7.93),   # "a/ia" sebelum "stainless steel" (owner: buang a, aa, an)
    (13.35, 13.93), # "aa" sebelum "nak buat bubur"
    (17.80, 19.08), # "okey" + "aa" sebelum "siap ada penutup"
    (20.72, 23.57), # "harga memang sangat berbaloi" pertama (ulangan) + "haa"
]
SRC_END = 27.45     # "kuning" tamat ~26.85
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 20.27
CAPTION_Y = 655

CAPTIONS = [
    (1.28, [("Satu,", 0.01, ""), ("dua,", 0.45, ""), ("tiga,", 0.83, "")]),
    (2.44, [("empat,", 1.28, ""), ("lima.", 1.81, "serif")]),
    (3.41, [("Lima", 2.44, ""), ("pieces", 2.66, "box")]),
    (4.57, [("dalam", 3.00, ""), ("satu", 3.41, ""), ("set", 3.74, "serif")]),
    (5.61, [("dengan", 3.99, ""), ("satu", 4.57, ""), ("harga.", 4.95, "")]),
    (6.80, [("Ini", 5.61, ""), ("set", 5.97, ""), ("periuk,", 6.12, "box")]),
    (7.71, [("stainless steel,", 6.80, "serif")]),
    (8.62, [("tak", 7.71, ""), ("berkarat.", 7.88, "box")]),
    (9.89, [("Daripada", 8.62, ""), ("saiz", 9.04, ""), ("besar", 9.36, "serif")]),
    (10.93, [("ke", 9.89, ""), ("saiz", 9.98, ""), ("kecil.", 10.50, "box")]),
    (12.11, [("Nak", 10.93, ""), ("buat", 11.01, ""), ("bubur", 11.24, "box"), ("boleh,", 11.52, "")]),
    (13.00, [("nak", 12.11, ""), ("masak", 12.15, ""), ("nasi", 12.39, "serif"), ("boleh,", 12.58, "")]),
    (14.88, [("nak", 13.00, ""), ("gulai", 13.28, "box"), ("pun", 13.76, ""), ("boleh.", 14.05, "")]),
    (16.24, [("Siap", 14.88, ""), ("ada", 15.23, ""), ("penutup", 15.31, "serif"), ("lagi.", 15.74, "")]),
    (16.87, [("Harga", 16.24, ""), ("memang", 16.64, "")]),
    (17.84, [("sangat", 16.87, ""), ("berbaloi.", 17.31, "box")]),
    (18.75, [("Nak", 17.84, ""), ("tahu", 18.01, ""), ("berapa,", 18.24, "serif")]),
    (20.27, [("klik", 18.75, ""), ("beg kuning.", 18.97, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **set periuk**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=5.61, kicker="DAPAT 1 SET", title="5 pieces *satu set*",
         items=[("5 pieces", 2.66), ("Satu set", 3.74), ("Satu harga", 4.95)]),
    dict(kind="icon", start=5.61, end=8.62, kicker="01 · STAINLESS", title="Tak *berkarat*", icon="shield"),
    dict(kind="check", start=8.62, end=10.93, kicker="02 · SAIZ", title="Besar ke *kecil*",
         items=[("Saiz besar", 9.36), ("Saiz kecil", 10.50)]),
    dict(kind="check", start=10.93, end=14.88, kicker="03 · SESUAI", title="Semua *boleh*",
         items=[("Buat bubur", 11.24), ("Masak nasi", 12.39), ("Gulai", 13.28)]),
    dict(kind="icon", start=14.88, end=16.24, kicker="04 · PENUTUP", title="Siap *penutup*", icon="star"),
]
RAIL = dict(start=0.15, end=16.24, steps=[(0.15, "5 pieces"), (5.61, "Stainless"), (8.62, "Saiz"),
                                          (10.93, "Sesuai"), (14.88, "Penutup")])
CTA = dict(start=16.24, button_at=18.07, button="Tekan *beg kuning*",
           items=["5 pieces satu set", "Stainless, tak berkarat", "Siap ada penutup", "Harga sangat berbaloi"])
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 24.6 work/v1/cover.png --style 2 --kicker "5 pieces · satu set" --title "Set periuk *stainless*" --pills "Tak berkarat,Siap penutup,Besar ke kecil" --y 1450
