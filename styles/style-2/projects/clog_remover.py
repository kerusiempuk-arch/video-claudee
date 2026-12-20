# Clog remover / spring pembersih saluran air dengan drill (Drive 1hBuk72KlOj1hYX1vYwe9yPxL76ytMURZ) — Style 2
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/clog_remover.py work/v1/hf

# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 37.5 work/v1/cover.png --style 2 --kicker "saluran air · tersumbat" --title "Clog *remover*" --pills "Buang kelodak,Lancar balik,Senang guna" --y 1300
REMOVE = [
    (0.00, 8.84),    # "dah, dah, dah… dah mengelupur lah" (arahan kamera) + "haa"
    (10.80, 11.45),  # "okey"
    (19.73, 26.90),  # "haa, contoh ni, haa rumah aku ni, hmm, … ada soal …, haa" (ulangan pertama + tak jelas)
    (32.00, 32.55),  # "haa"
    (35.00, 35.92),  # "okey, haa" (blob 35.74–35.87 juga "haa"; "senang" mula 35.95)
]
SRC_END = 41.79
TAIL = 1.2
AUDIO_END = 41.36    # selepas "beg kuning" (kuning penuh, -ning habis ~41.32)

END = 21.26
CAPTION_Y = 655

CAPTIONS = [
    (1.92, [("Ini", 0.08, ""), ("adalah", 0.28, ""), ("clog", 1.00, "box"), ("remover.", 1.24, "serif")]),
    (3.30, [("Untuk", 1.96, ""), ("dia", 2.22, ""), ("fungsi", 2.72, ""), ("dia,", 3.02, "")]),
    (4.70, [("untuk", 3.34, ""), ("kita", 3.54, ""), ("nak", 3.70, ""), ("buang", 3.88, "box")]),
    (5.60, [("kelodak-kelodak", 4.80, "serif")]),
    (6.48, [("ataupun", 5.60, ""), ("apa-apa", 6.16, "")]),
    (6.92, [("yang", 6.48, ""), ("melekat", 6.56, "box")]),
    (8.30, [("ke", 6.96, ""), ("dalam", 7.16, ""), ("saluran", 7.64, ""), ("air", 7.98, "")]),
    (9.04, [("rumah", 8.40, ""), ("kita.", 8.66, "serif")]),
    (10.30, [("Contoh", 9.10, ""), ("rumah", 9.54, ""), ("aku", 9.80, ""), ("ni,", 10.00, "")]),
    (11.34, [("dah", 10.40, ""), ("tersumbat,", 10.56, "box")]),
    (12.30, [("dah", 11.36, ""), ("saluran", 11.52, ""), ("air", 11.88, ""), ("ni.", 12.04, "")]),
    (13.18, [("Aku", 12.38, ""), ("nak", 12.52, ""), ("menggunakan", 12.66, "")]),
    (13.72, [("benda", 13.22, ""), ("ni", 13.46, "")]),
    (15.30, [("untuk", 13.76, ""), ("nak", 13.92, ""), ("lancarkan", 14.46, "box"), ("balik", 14.82, "")]),
    (16.14, [("pengaliran", 15.34, ""), ("air.", 15.80, "serif")]),
    (17.20, [("Senang", 16.16, ""), ("nak", 16.46, ""), ("buat,", 16.62, "box")]),
    (18.24, [("pakai", 17.30, ""), ("ni", 17.56, ""), ("sahaja.", 17.70, "serif")]),
    (19.10, [("Terus", 18.42, ""), ("boleh", 18.62, ""), ("buat.", 18.80, "")]),
    (20.00, [("Berminat,", 19.14, ""), ("klik", 19.82, "")]),
    (21.26, [("beg kuning", 20.02, "serif")]),
]

HOOK = dict(start=0.15, end=1.92, text="review **clog remover**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.96, end=9.04, kicker="01 · FUNGSI", title="Buang *kelodak*",
         items=[("Kelodak-kelodak", 4.80), ("Apa-apa yang melekat", 6.56), ("Saluran air rumah", 8.40)]),
    dict(kind="vs", start=9.10, end=16.14, kicker="02 · SALURAN AIR", old="Tersumbat", new="Lancar", new_at=14.46),
    dict(kind="icon", start=16.16, end=18.24, kicker="03 · SENANG", title="Pakai *ini saja*", icon="bolt"),
]
RAIL = dict(start=1.96, end=18.24, steps=[(1.96, "Buang kelodak"), (9.10, "Saluran lancar"), (16.16, "Senang")])
CTA = dict(start=18.24, button_at=19.06,  # video asal habis terus selepas "beg kuning" – CTA mula pada "Terus boleh buat"
           button="Tekan *beg kuning*",
           items=["Buang kelodak saluran", "Lancarkan pengaliran air", "Senang, terus boleh buat"])
