# Clog remover / pembuka saluran tersumbat (Drive 1hBuk72KlOj1hYX1vYwe9yPxL76ytMURZ)
# Bina: python3 -I styles/style-2/build.py work/v1hB/raw.mp4 styles/style-2/projects/clog_remover.py work/v1hB/hf
REMOVE = [
    (0.00, 8.82),    # "dah, dah, dah… mengelupur lah" + "haa" (sebelum mula)
    (10.80, 12.32),  # "okey? untuk dia," selepas "remover" (owner: buang "untuk dia")
    (19.25, 26.88),  # "rumah kita" (owner: buang) + "haa, contoh ni, haa, rumah aku ni" (ambil yang kedua) + "hmm…" tak jelas
    (32.20, 32.56),  # "haa" sebelum "untuk nak"
    (35.03, 35.92),  # "okey? haa, a" selepas "pengaliran air"
    (36.80, 37.00),  # "a" sebelum "pakai"
]
SRC_END = 41.79       # klip habis terus selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 20.06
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
    (7.89, [("air.", 7.55, "")]),
    (9.19, [("Contoh", 7.91, ""), ("rumah", 8.38, ""), ("aku", 8.78, ""), ("ni,", 8.95, "")]),
    (10.03, [("dah", 9.21, ""), ("tersumbat,", 9.58, "box")]),
    (11.16, [("dah", 10.03, ""), ("saluran", 10.25, ""), ("air", 10.76, ""), ("ni.", 10.98, "")]),
    (12.19, [("Aku", 11.18, ""), ("nak", 11.33, ""), ("menggunakan", 11.51, "")]),
    (12.68, [("benda", 12.19, ""), ("ni", 12.47, "")]),
    (13.85, [("untuk", 12.70, ""), ("nak", 13.02, ""), ("lancarkan", 13.27, "box")]),
    (15.13, [("balik", 13.87, ""), ("pengaliran", 14.27, ""), ("air.", 14.85, "serif")]),
    (16.03, [("Senang", 15.16, "box"), ("nak", 15.39, ""), ("buat,", 15.57, "")]),
    (17.19, [("pakai", 16.05, ""), ("ni", 16.45, ""), ("saja.", 16.64, "serif")]),
    (17.91, [("Terus", 17.21, ""), ("boleh", 17.43, ""), ("buat.", 17.63, "")]),
    (18.63, [("Berminat,", 17.93, "")]),
    (18.81, [("klik", 18.65, "")]),
    (20.06, [("beg kuning", 18.81, "serif")]),
]

HOOK = dict(start=0.15, end=1.96, text="review **clog remover**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.98, end=7.89, kicker="01 · FUNGSI", title="Buang *kelodak*",
         items=[("Kelodak-kelodak", 3.98), ("Apa-apa yang melekat", 5.94), ("Dalam saluran air", 6.90)]),
    dict(kind="vs", start=7.91, end=15.13, kicker="02 · CONTOH", old="Tersumbat", new="Mengalir", new_at=14.27),
    dict(kind="icon", start=15.16, end=17.19, kicker="03 · SENANG", title="Senang *buat*", icon="bolt"),
]
RAIL = dict(start=1.98, end=17.19, steps=[(1.98, "Fungsi"), (7.91, "Contoh"), (15.16, "Senang")])
CTA = dict(start=17.21, button_at=17.86,  # klip habis terus selepas "beg kuning" – mula CTA pada "Terus boleh buat"
           button="Tekan *beg kuning*",
           items=["Buang kelodak saluran", "Air mengalir balik", "Senang, terus boleh buat"])
IMAGES = [  # screenshot listing owner → scripts/crop-listing.py → assets/products/clog_remover/ (semua 9 disimpan)
    dict(src="assets/products/clog_remover/p4_tandas.jpg", start=3.98, end=5.38),     # "buang kelodak-kelodak" (sumbatan paip rumah)
    dict(src="assets/products/clog_remover/p3_tersumbat.jpg", start=9.58, end=10.98), # "dah tersumbat, dah saluran air ni"
    dict(src="assets/products/clog_remover/p2_sinki.jpg", start=13.27, end=14.67),    # "lancarkan balik pengaliran air"
]   # tak guna: p1 listing (5M/10M, manganese tak disebut), p5 spring, p6 kepala putar (tahan karat tak disebut),
    # p7 pemasangan, p8 selekoh S, p9 maklumat (35–100 mm, 5/10 m tak disebut)
