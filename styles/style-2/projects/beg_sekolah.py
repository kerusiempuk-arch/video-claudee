# Beg sekolah "You Are My Destiny" (Drive 1QHI3ehQnFlVSvYCd0UjyZ599HcW8JXd9)
# Cover: make_cover.py raw.mp4 36.5 --style 2 --kicker "SESUAI · ANAK SEKOLAH" --title "Beg sekolah *bergaya*" --pills "Tali boleh laras,Ruang besar" --y 1440
REMOVE = [
    (0.00, 0.53),   # "ah" sebelum "Beg"
    (2.15, 3.32),   # "nak buat riadah" – yang pertama (ulangan)
    (5.68, 6.12),   # "okay"
    (7.70, 8.92),   # "siap ada tali," – ulangan, kekal "siap ada tali belakang"
    (20.42, 21.20), # "okay" selepas "dan"
]
SRC_END = 37.86       # klip habis ~0.3 s selepas "kuning"
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 30.18
CAPTION_Y = 655

CAPTIONS = [
    (1.70, [("Beg", 0.07, ""), ("sekolah,", 0.22, "box"), ("sangat", 0.79, ""), ("sesuai.", 1.17, "serif")]),
    (2.53, [("Nak", 1.70, ""), ("buat", 1.89, ""), ("ride,", 2.17, "box")]),
    (4.11, [("pergi", 2.53, ""), ("jalan-jalan", 2.66, "serif"), ("pun", 3.00, ""), ("boleh,", 3.69, "")]),
    (5.48, [("sesuai", 4.11, ""), ("untuk", 4.40, ""), ("anak-anak", 4.64, "box"), ("sekolah.", 5.14, "")]),
    (6.92, [("Siap", 5.48, ""), ("ada", 5.74, ""), ("tali", 5.94, "box"), ("belakang,", 6.27, "")]),
    (7.97, [("boleh", 6.92, ""), ("nak", 7.23, ""), ("laras,", 7.42, "serif")]),
    (9.17, [("nak", 7.97, ""), ("panjang,", 8.04, "box"), ("nak", 8.60, ""), ("pendek", 8.79, "box")]),
    (10.84, [("ikut", 9.17, ""), ("kesesuaian.", 9.40, "serif")]),
    (12.96, [("Ada", 10.84, ""), ("zip", 10.95, "box"), ("depan,", 11.08, "")]),
    (14.95, [("ada", 12.96, ""), ("zip", 13.30, "box"), ("tengah,", 14.00, "")]),
    (16.53, [("dan", 14.95, ""), ("ada", 15.18, ""), ("ruang", 15.71, ""), ("besar", 16.07, "serif")]),
    (17.67, [("macam", 16.53, ""), ("ni,", 16.97, ""), ("nak", 17.16, ""), ("letak", 17.35, "")]),
    (18.51, [("buku", 17.67, "box"), ("sekolah.", 17.96, "")]),
    (19.80, [("Kat", 18.51, ""), ("dalam,", 18.70, "box"), ("dia", 19.16, ""), ("ada", 19.35, "")]),
    (20.32, [("lagi", 19.65, ""), ("dia", 19.80, ""), ("punya", 19.99, "")]),
    (22.87, [("kompartmen", 20.32, "serif"), ("dia.", 20.85, "")]),
    (24.28, [("Kat", 22.87, ""), ("tepi", 23.00, ""), ("kanan", 23.17, "box"), ("dan", 23.67, ""), ("kiri", 23.97, "box")]),
    (25.34, [("pun", 24.28, ""), ("ada", 24.56, ""), ("poket.", 24.84, "serif")]),
    (26.91, [("Berminat", 25.34, ""), ("dengan", 25.95, ""), ("beg", 26.51, "")]),
    (27.98, [("yang", 26.91, ""), ("bergaya", 27.15, "box"), ("ni,", 27.80, "")]),
    (28.91, [("dapatkan", 27.98, ""), ("di", 28.73, "")]),
    (30.18, [("beg kuning", 28.91, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **beg sekolah**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.17, end=5.48, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Ride", 2.17), ("Jalan-jalan", 2.66), ("Anak sekolah", 4.64)]),
    dict(kind="check", start=5.48, end=10.84, kicker="02 · TALI", title="Boleh *laras*",
         items=[("Tali belakang", 5.94), ("Panjang / pendek", 8.04), ("Ikut kesesuaian", 9.40)]),
    dict(kind="check", start=10.84, end=14.95, kicker="03 · ZIP", title="Banyak *zip*",
         items=[("Zip depan", 11.08), ("Zip tengah", 14.00)]),
    dict(kind="check", start=14.95, end=18.51, kicker="04 · RUANG", title="Ruang *besar*",
         items=[("Ruang besar", 16.07), ("Muat buku sekolah", 17.67)]),
    dict(kind="icon", start=18.51, end=22.87, kicker="05 · DALAM", title="Ada *kompartmen*", icon="star"),
    dict(kind="check", start=22.87, end=25.34, kicker="06 · POKET", title="Poket *tepi*",
         items=[("Kanan", 23.17), ("Kiri", 23.97)]),
]
RAIL = dict(start=1.17, end=25.34, steps=[(1.17, "Sesuai"), (5.48, "Tali"), (10.84, "Zip"), (14.95, "Ruang"),
                                         (18.51, "Dalam"), (22.87, "Poket")])
CTA = dict(start=25.34, button_at=27.98, button="Tekan *beg kuning*",
           items=["Sesuai ride & sekolah", "Tali boleh laras", "Zip depan & tengah", "Ruang besar + poket"])
