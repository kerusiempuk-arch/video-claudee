# Clog remover / pembuka saluran tersumbat (Drive 1hBuk72KlOj1hYX1vYwe9yPxL76ytMURZ)
# Bina: python3 -I styles/style-2/build.py work/v1hB/raw.mp4 styles/style-2/projects/clog_remover.py work/v1hB/hf
REMOVE = [
    (0.00, 8.82),    # "dah, dah, dah… mengelupur lah" + "haa" (sebelum mula)
    (10.80, 11.48),  # "okey?" selepas "remover"
    (19.74, 26.88),  # "haa, contoh ni, haa, rumah aku ni" (ambil yang kedua) + "hmm…" tak jelas
    (32.20, 32.56),  # "haa" sebelum "untuk nak"
    (35.03, 35.92),  # "okey? haa, a" selepas "pengaliran air"
    (36.80, 37.00),  # "a" sebelum "pakai"
]
SRC_END = 41.79       # klip habis terus selepas "beg kuning"
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 21.23
CAPTION_Y = 655

CAPTIONS = [
    (0.85, [("Ini", 0.11, ""), ("adalah", 0.30, "")]),
    (1.90, [("clog", 1.00, "box"), ("remover.", 1.30, "serif")]),
    (2.53, [("Untuk", 1.93, ""), ("dia,", 2.22, "")]),
    (3.45, [("fungsi", 2.66, ""), ("dia,", 3.05, "")]),
    (4.62, [("untuk", 3.45, ""), ("kita", 3.77, ""), ("nak", 4.04, ""), ("buang", 4.24, "serif")]),
    (5.58, [("kelodak-kelodak", 4.66, "box")]),
    (6.40, [("ataupun", 5.60, ""), ("apa-apa", 6.00, "")]),
    (7.20, [("yang", 6.40, ""), ("melekat", 6.62, "serif")]),
    (8.25, [("ke", 7.20, ""), ("dalam", 7.36, ""), ("saluran", 7.58, "box")]),
    (9.04, [("air", 8.30, ""), ("rumah", 8.50, ""), ("kita.", 8.80, "")]),
    (10.36, [("Contoh", 9.08, ""), ("rumah", 9.55, ""), ("aku", 9.95, ""), ("ni,", 10.12, "")]),
    (11.20, [("dah", 10.38, ""), ("tersumbat,", 10.75, "box")]),
    (12.33, [("dah", 11.20, ""), ("saluran", 11.42, ""), ("air", 11.93, ""), ("ni.", 12.15, "")]),
    (13.36, [("Aku", 12.35, ""), ("nak", 12.50, ""), ("menggunakan", 12.68, "")]),
    (13.85, [("benda", 13.36, ""), ("ni", 13.64, "")]),
    (15.02, [("untuk", 13.87, ""), ("nak", 14.19, ""), ("lancarkan", 14.44, "box")]),
    (16.30, [("balik", 15.04, ""), ("pengaliran", 15.44, ""), ("air.", 16.02, "serif")]),
    (17.20, [("Senang", 16.33, "box"), ("nak", 16.56, ""), ("buat,", 16.74, "")]),
    (18.36, [("pakai", 17.22, ""), ("ni", 17.62, ""), ("saja.", 17.81, "serif")]),
    (19.08, [("Terus", 18.38, ""), ("boleh", 18.60, ""), ("buat.", 18.80, "")]),
    (19.80, [("Berminat,", 19.10, "")]),
    (19.98, [("klik", 19.82, "")]),
    (21.23, [("beg kuning", 19.98, "serif")]),
]

HOOK = dict(start=0.15, end=1.90, text="review **clog remover**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.93, end=9.04, kicker="01 · FUNGSI", title="Buang *kelodak*",
         items=[("Kelodak-kelodak", 4.66), ("Apa-apa yang melekat", 6.62), ("Dalam saluran air", 7.58)]),
    dict(kind="vs", start=9.08, end=16.30, kicker="02 · CONTOH", old="Tersumbat", new="Mengalir", new_at=15.44),
    dict(kind="icon", start=16.33, end=18.36, kicker="03 · SENANG", title="Senang *buat*", icon="bolt"),
]
RAIL = dict(start=1.93, end=18.36, steps=[(1.93, "Fungsi"), (9.08, "Contoh"), (16.33, "Senang")])
CTA = dict(start=18.38, button_at=19.03,  # klip habis terus selepas "beg kuning" – mula CTA pada "Terus boleh buat"
           button="Tekan *beg kuning*",
           items=["Buang kelodak saluran", "Air mengalir balik", "Senang, terus boleh buat"])
