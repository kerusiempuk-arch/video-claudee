# Minyak gris sintetik jernih (engsel pintu kereta) (Drive 1slvcU6i6C_eCDQ39_2ueOEDb4AxdEIQy)
REMOVE = [
    (0.00, 0.86),   # "aa" pembuka
    (7.48, 7.92),   # "aa"
    (8.95, 13.61),  # "okey, aa, kita sapu pun tak perasan … ni, aa" (tak jelas)
    (14.55, 17.75), # "okey, ini sebab …" (tak jelas)
    (20.00, 20.19), # "aa"
    (22.56, 23.55), # "dia akan, apa eh,"
    (24.72, 30.45), # ayat pertama "tempat-tempat yang engsel ni … keluar gitu" (ulang, tak jelas)
    (31.95, 32.33), # "aa"
    (34.00, 34.85), # "okey, aa"
    (37.00, 40.35), # "aa" + "letak kat sini" pertama (ulang)
    (42.20, 45.10), # "aa, okey, aa, okey"
    (47.29, 47.73), # "nak buka" pertama (ulang)
]
SRC_END = 56.85
TAIL = 1.2
AUDIO_END = 56.06   # selepas "kuning", buang "ni"

# --- overlay, masa ikut video SELEPAS dipotong
END = 30.72
CAPTION_Y = 655

CAPTIONS = [
    (1.09, [("Buka", 0.02, ""), ("tutup", 0.35, ""), ("pintu", 0.70, "box")]),
    (2.20, [("dah", 1.09, ""), ("berbunyi,", 1.33, "serif")]),
    (3.72, [("krek,", 2.20, ""), ("krek,", 2.60, ""), ("krek,", 3.13, ""), ("krek,", 3.51, "")]),
    (4.24, [("macam-macam.", 3.72, "serif")]),
    (5.16, [("Apakah", 4.24, ""), ("ini?", 4.82, "serif")]),
    (6.40, [("Ini", 5.16, ""), ("gris,", 5.32, "box"), ("minyak", 5.64, ""), ("gris.", 5.96, "")]),
    (7.43, [("Dia", 6.40, ""), ("warna", 6.59, ""), ("jernih.", 6.98, "serif")]),
    (8.40, [("Sapu", 7.43, ""), ("je", 7.63, ""), ("kat", 7.88, ""), ("sini.", 8.07, "box")]),
    (9.73, [("Supaya", 8.40, ""), ("geseran", 9.02, "box")]),
    (11.54, [("atau", 9.73, ""), ("karat-karat,", 10.14, "box")]),
    (12.78, [("dia", 11.54, ""), ("akan", 11.82, ""), ("tanggal,", 11.99, "serif")]),
    (13.84, [("dia", 12.78, ""), ("akan", 12.83, ""), ("hilang.", 13.15, "serif")]),
    (14.87, [("Tempat-tempat", 13.84, ""), ("yang", 14.60, "")]),
    (15.63, [("engsel", 14.87, "box"), ("ni,", 15.25, "")]),
    (16.71, [("kita", 15.63, ""), ("letak", 15.93, ""), ("saja", 16.35, "")]),
    (17.44, [("macam", 16.71, ""), ("tu.", 16.99, "")]),
    (18.29, [("Macam-macam", 17.44, "serif")]),
    (19.28, [("boleh", 18.29, ""), ("buat.", 18.66, "")]),
    (20.20, [("Letak", 19.28, ""), ("kat", 19.63, ""), ("sini,", 19.86, "box")]),
    (21.48, [("banyak", 20.20, ""), ("lagi", 20.60, ""), ("tempat", 20.85, "box")]),
    (22.08, [("boleh", 21.48, ""), ("buat.", 21.57, "")]),
    (23.13, [("Jadinya", 22.08, ""), ("nak", 22.66, ""), ("buka,", 22.74, "box")]),
    (24.28, [("nak", 23.13, ""), ("tutup", 23.40, ""), ("pintu,", 23.66, "")]),
    (25.20, [("lebih", 24.28, ""), ("lancar.", 24.59, "serif")]),
    (26.34, [("Berminat", 25.20, ""), ("dengan", 25.85, "")]),
    (27.78, [("minyak", 26.34, ""), ("gris", 26.82, "box"), ("sintetik", 27.40, "")]),
    (28.97, [("ni,", 27.78, ""), ("warna", 28.16, ""), ("jernih,", 28.62, "serif")]),
    (29.68, [("dapatkan", 28.97, ""), ("di", 29.50, "")]),
    (30.72, [("beg kuning.", 29.68, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **Elephant Head grease**", x=230, y=860)

CARDS = [
    dict(kind="vs", start=3.0, end=6.40, kicker="PINTU BERBUNYI", old="Krek krek", new="Minyak gris", new_at=5.32),
    dict(kind="icon", start=6.40, end=8.40, kicker="01 · JERNIH", title="Warna *jernih*", icon="star"),
    dict(kind="check", start=8.40, end=13.84, kicker="02 · KARAT", title="Karat *hilang*",
         items=[("Kurang geseran", 9.02), ("Karat tanggal", 11.99), ("Karat hilang", 13.15)]),
    dict(kind="check", start=13.84, end=22.08, kicker="03 · SESUAI", title="Banyak *tempat*",
         items=[("Engsel pintu", 14.87), ("Macam-macam boleh buat", 17.44), ("Banyak lagi tempat", 20.20)]),
]
RAIL = dict(start=6.40, end=22.08, steps=[(6.40, "Jernih"), (8.40, "Karat"), (13.84, "Sesuai")])
CTA = dict(start=22.08, button_at=28.52, button="Tekan *beg kuning*",
           items=["Minyak gris sintetik", "Warna jernih", "Tanggal karat & geseran", "Buka tutup lebih lancar"])
IMAGES = [  # screenshot listing owner → scripts/crop-listing.py → assets/products/minyak_gris_elephant_head/ (semua 9 disimpan)
    dict(src="assets/products/minyak_gris_elephant_head/p2_produk.jpg", start=5.32, end=6.75),     # "gris, minyak gris"
    dict(src="assets/products/minyak_gris_elephant_head/p3_kebaikan.jpg", start=11.99, end=13.40), # "tanggal … hilang" (rust prevention)
    dict(src="assets/products/minyak_gris_elephant_head/p9_tempat.jpg", start=20.20, end=21.60),   # "banyak lagi tempat"
]   # tak guna: p1 listing, p4/p6 cara guna, p5 10 kelebihan (tak disebut), p7 krim, p8 masalah
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 53.4 work/v1/cover.png --style 2 --kicker "Engsel pintu · Lebih lancar" --title "Minyak *gris*" --pills "Sintetik,Warna jernih,Karat hilang"
