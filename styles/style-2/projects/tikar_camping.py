# Tikar camping kalis air (Drive 1JGRTLgyrwqH3Inzaua2H0sHwXcgt0h-D)
# Bina: python3 -I styles/style-2/build.py work/v1jg/raw.mp4 styles/style-2/projects/tikar_camping.py work/v1jg/hf
# Cover: make_cover.py raw.mp4 25.8 --style 2 --kicker "WATERPROOF · SAIZ BESAR" --title "Tikar *camping*" --pills "Atas tak basah,Hijau & kuning,Satu family" --y 1300 (tikar besar terbuka di tengah)
REMOVE = [
    (3.34, 5.07),   # "aa, tengok, aa" selepas "sangat besar"
    (9.47, 9.77),   # "aa" selepas "pantai"
    (11.89, 12.39), # "aa" selepas "sesuai"
    (16.95, 18.33), # "aa, tengok, aa" sebelum "ada warna hijau"
    (25.08, 26.81), # "kita tikkan dia" (tak jelas) + "okey"
    (28.80, 30.48), # "aa ... okey" selepas "saiz dia"
    (20.90, 21.25), # "okey" sebelum "boleh pilih"
    (36.17, 36.70), # "ia/okey" sebelum "sangat, sangat"
    (39.12, 39.36), # "aa" selepas "tikar ini"
    (40.40, 42.76), # "aa, tengok, besar, okey" sebelum "berminat"
]
SRC_END = 47.50
TAIL = 1.2

END = 36.18
CAPTION_Y = 655

CAPTIONS = [
    (0.92, [("Camping", 0.39, ""), ("mat,", 0.66, "box")]),
    (2.00, [("tengok", 0.92, ""), ("aku", 1.40, ""), ("buka,", 1.72, "")]),
    (3.22, [("sangat", 2.00, ""), ("besar.", 2.54, "serif")]),
    (5.00, [("Nak", 3.22, ""), ("betul", 3.45, ""), ("pergi", 3.89, ""), ("camping", 4.32, "box")]),
    (6.00, [("ke,", 5.00, ""), ("berkelah", 5.16, "serif")]),
    (7.12, [("kat", 6.00, ""), ("tepi", 6.20, ""), ("sungai,", 6.45, "box")]),
    (7.59, [("kat", 6.67, ""), ("tepi", 6.86, ""), ("pantai,", 7.12, "box")]),
    (8.71, [("dengan", 7.59, ""), ("satu", 7.99, ""), ("family", 8.37, "")]),
    (10.00, [("sangat", 8.71, ""), ("sesuai.", 9.20, "serif")]),
    (11.33, [("Dia", 10.00, ""), ("buat", 10.20, ""), ("waterproof.", 10.47, "box")]),
    (13.11, [("Belah", 11.33, ""), ("bawah", 11.82, ""), ("basah,", 12.42, "")]),
    (14.32, [("belah", 13.11, ""), ("atas", 13.31, ""), ("dia", 13.50, ""), ("tak basah.", 13.62, "serif")]),
    (15.52, [("Ada", 14.32, ""), ("warna", 14.60, ""), ("hijau,", 15.06, "box")]),
    (16.70, [("ada", 15.52, ""), ("warna", 15.80, ""), ("kuning", 16.02, "box"), ("ada,", 16.35, "")]),
    (17.86, [("boleh", 16.70, ""), ("pilih.", 17.19, "serif")]),
    (19.67, [("Nak", 17.86, ""), ("simpan", 18.22, "box"), ("pun", 18.75, ""), ("senang,", 18.98, "serif")]),
    (20.68, [("kita", 19.67, ""), ("lipat", 19.89, "box"), ("dari", 20.16, ""), ("ni.", 20.38, "")]),
    (21.64, [("Tengok", 20.68, ""), ("aku", 21.05, ""), ("buka,", 21.24, "")]),
    (23.18, [("kita", 21.64, ""), ("tengok", 21.96, ""), ("size", 22.43, "box"), ("dia.", 22.75, "")]),
    (24.42, [("Untuk", 23.18, ""), ("nak", 23.44, ""), ("satu", 23.59, ""), ("family,", 24.00, "box")]),
    (26.71, [("nak", 25.65, ""), ("makan-makan,", 25.85, "serif")]),
    (28.05, [("nak", 26.71, ""), ("buat", 26.91, ""), ("hidangan", 27.18, "box"), ("apa", 27.80, "")]),
    (28.93, [("semua.", 28.05, "")]),
    (29.94, [("Sangat,", 28.93, ""), ("sangat", 29.28, ""), ("besar", 29.55, "serif")]),
    (30.56, [("tikar", 29.94, "box"), ("ini,", 30.30, "")]),
    (31.72, [("tak", 30.56, ""), ("ada", 30.76, ""), ("masalah.", 31.11, "serif")]),
    (32.91, [("Berminat", 31.72, ""), ("dengan", 32.33, ""), ("tikar", 32.63, "box")]),
    (33.96, [("untuk", 32.91, ""), ("camping", 33.26, ""), ("ini,", 33.76, "")]),
    (34.66, [("dapatkan", 33.96, ""), ("di", 34.52, "")]),
    (36.18, [("beg kuning.", 34.66, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **tikar camping**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.22, end=10.00, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Camping", 4.32), ("Berkelah tepi sungai", 6.45), ("Tepi pantai", 7.12)]),
    dict(kind="icon", start=10.00, end=14.32, kicker="02 · WATERPROOF", title="Atas *tak basah*", icon="shield"),
    dict(kind="check", start=14.32, end=17.86, kicker="03 · PILIHAN", title="Pilih *warna*",
         items=[("Warna hijau", 15.06), ("Warna kuning", 16.02), ("Boleh pilih", 17.19)]),
    dict(kind="check", start=17.86, end=20.68, kicker="04 · SIMPAN", title="Senang *simpan*",
         items=[("Senang simpan", 18.98), ("Lipat sahaja", 19.89)]),
    dict(kind="check", start=20.68, end=28.93, kicker="05 · SAIZ", title="Satu *family*",
         items=[("Satu family", 24.00), ("Makan-makan", 25.85), ("Buat hidangan", 27.18)]),
    dict(kind="icon", start=28.93, end=31.72, kicker="BESAR", title="Tak ada *masalah*", icon="star"),
]
RAIL = dict(start=3.22, end=28.93, steps=[(3.22, "Sesuai"), (10.00, "Waterproof"), (14.32, "Warna"), (17.86, "Simpan"), (20.68, "Saiz")])
CTA = dict(start=31.72, button_at=33.96, button="Tekan *beg kuning*",
           items=["Camping, sungai & pantai", "Waterproof – atas tak basah", "Hijau & kuning", "Besar untuk satu family"])

# Gambar listing (semua 9 disimpan dalam assets/products/tikar_camping/ untuk video akan datang)
IMAGES = [
    dict(src="assets/products/tikar_camping/p3_family.jpg", start=7.59, end=8.99),             # "dengan satu family sangat sesuai"
    dict(src="assets/products/tikar_camping/p5_lapisan_kalis_air.jpg", start=11.33, end=12.73), # "belah bawah basah, belah atas tak basah"
    dict(src="assets/products/tikar_camping/p1_utama_hijau.jpg", start=18.22, end=19.62),      # "nak simpan pun senang, kita lipat"
]
