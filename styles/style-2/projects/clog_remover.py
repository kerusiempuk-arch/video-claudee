# Clog remover / pembuka saluran tersumbat (Drive 1hBuk72KlOj1hYX1vYwe9yPxL76ytMURZ)
# Bina: python3 -I styles/style-2/build.py work/v1hB/raw.mp4 styles/style-2/projects/clog_remover.py work/v1hB/hf
# Cover: make_cover.py raw.mp4 37.5 --style 2 --kicker "PEMBUKA SALURAN · TERSUMBAT" --title "Clog *remover*" --pills "Buang kelodak,Air mengalir balik,Senang buat" --y 1300 (dril + spring paras dada, kad di kaki)
REMOVE = [
    (0.00, 8.82),    # "dah, dah, dah… mengelupur lah" + "haa" (sebelum mula)
    (10.80, 12.32),  # "okey? untuk dia," selepas "remover" (owner: buang "untuk dia")
    (19.37, 26.88),  # "rumah kita" (owner: buang; 19.25 potong "air" – owner: "air sebutan tak habis") + "haa, contoh ni, haa, rumah aku ni" (ambil yang kedua) + "hmm…" tak jelas
    (32.20, 32.56),  # "haa" sebelum "untuk nak"
    (35.03, 35.92),  # "okey? haa, a" selepas "pengaliran air"
    (36.80, 37.00),  # "a" sebelum "pakai"
]
SRC_END = 41.79       # klip habis terus selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 20.18
CAPTION_Y = 655

CAPTIONS = [
    (0.85, [("Ini", 0.11, ""), ("adalah", 0.30, "")]),
    (1.96, [("clog", 1.00, "box"), ("remover.", 1.30, "serif")]),
    (2.77, [("Fungsi", 1.98, ""), ("dia,", 2.37, "")]),
    (3.94, [("untuk", 2.77, ""), ("kita", 3.09, ""), ("nak", 3.36, ""), ("buang", 3.56, "serif")]),
    (4.90, [("kelodak-kelodak", 3.98, "box")]),
    (5.72, [("ataupun", 4.92, ""), ("apa-apa", 5.32, "")]),
    (6.52, [("yang", 5.72, ""), ("melekat", 5.94, "serif")]),
    (7.55, [("ke", 6.52, ""), ("dalam", 6.68, ""), ("saluran", 6.90, "box")]),
    (8.01, [("air.", 7.55, "")]),
    (9.31, [("Contoh", 8.03, ""), ("rumah", 8.50, ""), ("aku", 8.90, ""), ("ni,", 9.07, "")]),
    (10.15, [("dah", 9.33, ""), ("tersumbat,", 9.70, "box")]),
    (11.28, [("dah", 10.15, ""), ("saluran", 10.37, ""), ("air", 10.88, ""), ("ni.", 11.10, "")]),
    (12.31, [("Aku", 11.30, ""), ("nak", 11.45, ""), ("menggunakan", 11.63, "")]),
    (12.80, [("benda", 12.31, ""), ("ni", 12.59, "")]),
    (13.97, [("untuk", 12.82, ""), ("nak", 13.14, ""), ("lancarkan", 13.39, "box")]),
    (15.25, [("balik", 13.99, ""), ("pengaliran", 14.39, ""), ("air.", 14.97, "serif")]),
    (16.15, [("Senang", 15.28, "box"), ("nak", 15.51, ""), ("buat,", 15.69, "")]),
    (17.31, [("pakai", 16.17, ""), ("ni", 16.57, ""), ("saja.", 16.76, "serif")]),
    (18.03, [("Terus", 17.33, ""), ("boleh", 17.55, ""), ("buat.", 17.75, "")]),
    (18.75, [("Berminat,", 18.05, "")]),
    (18.93, [("klik", 18.77, "")]),
    (20.18, [("beg kuning", 18.93, "serif")]),
]

HOOK = dict(start=0.15, end=1.96, text="review **clog remover**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.98, end=8.01, kicker="01 · FUNGSI", title="Buang *kelodak*",
         items=[("Kelodak-kelodak", 3.98), ("Apa-apa yang melekat", 5.94), ("Dalam saluran air", 6.90)]),
    dict(kind="vs", start=8.03, end=15.25, kicker="02 · CONTOH", old="Tersumbat", new="Mengalir", new_at=14.39),
    dict(kind="icon", start=15.28, end=17.31, kicker="03 · SENANG", title="Senang *buat*", icon="bolt"),
]
RAIL = dict(start=1.98, end=17.31, steps=[(1.98, "Fungsi"), (8.03, "Contoh"), (15.28, "Senang")])
CTA = dict(start=17.33, button_at=17.98,  # klip habis terus selepas "beg kuning" – mula CTA pada "Terus boleh buat"
           button="Tekan *beg kuning*",
           items=["Buang kelodak saluran", "Air mengalir balik", "Senang, terus boleh buat"])
IMAGES = [  # screenshot listing owner → scripts/crop-listing.py → assets/products/clog_remover/ (semua 9 disimpan)
    dict(src="assets/products/clog_remover/p4_tandas.jpg", start=3.98, end=5.38),     # "buang kelodak-kelodak" (sumbatan paip rumah)
    dict(src="assets/products/clog_remover/p3_tersumbat.jpg", start=9.70, end=11.10), # "dah tersumbat, dah saluran air ni"
    dict(src="assets/products/clog_remover/p2_sinki.jpg", start=13.39, end=14.79),    # "lancarkan balik pengaliran air"
]   # tak guna: p1 listing (5M/10M, manganese tak disebut), p5 spring, p6 kepala putar (tahan karat tak disebut),
    # p7 pemasangan, p8 selekoh S, p9 maklumat (35–100 mm, 5/10 m tak disebut)
