# Soldering iron set dalam beg (Drive 17vOpHy6NwSz0OXwkGdw7q0omj4O8gr-Q) — produk sama pernah diedit Style 1 (soldering_iron.py, video lain)
# Cover: make_cover.py raw.mp4 39.3 --style 2 --kicker "SET LENGKAP · SIAP BEG" --title "Soldering *iron*" --pills "5 pieces mata,Vakum timah" --y 560
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>
REMOVE = [
    (5.70, 6.88),    # "sangat sesuai" (owner: potong)
    (7.70, 8.50),    # "okay" + "aa" sebelum "letak"
    (12.82, 13.32),  # "aa ini" (melekat) – mula terus "dia punya stand"
    (15.07, 15.95),  # "ini, aa" sebelum "pengepit"
    (18.88, 19.56),  # "aa mata" (ulang) – terus "kita nak pasang"
    (22.90, 25.55),  # "okay, aa ini" (aa melekat pada "ini") – mula terus "dia punya spring"
    (28.00, 30.20),  # "aa ini, kita nak," – mula terus "dia punya vakum"
    (31.05, 31.50),  # "aa" sebelum "vakum"
    (35.45, 35.98),  # "okay" sebelum "berminat"
]
SRC_END = 40.85
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong (pulau suara cut.wav)
END = 29.38
CAPTION_Y = 655

CAPTIONS = [
    (1.55, [("Soldering", 0.45, "box"), ("iron,", 1.00, "serif")]),
    (2.98, [("dengan", 1.60, ""), ("complete", 1.95, ""), ("satu", 2.50, ""), ("set", 2.70, "box")]),
    (3.85, [("macam", 3.15, ""), ("ni,", 3.45, "")]),
    (4.92, [("dengan", 3.88, ""), ("siap", 4.20, ""), ("beg", 4.50, "box"), ("dia", 4.75, "")]),
    (5.72, [("macam", 4.92, ""), ("ni", 5.15, ""), ("lagi.", 5.30, "")]),
    (6.51, [("Sangat", 5.73, ""), ("menarik.", 6.08, "serif")]),
    (7.51, [("Letak", 6.55, ""), ("dalam", 6.98, ""), ("beg", 7.28, "box")]),
    (8.51, [("lepas", 7.53, ""), ("guna,", 7.88, "")]),
    (9.51, [("nampak", 8.56, ""), ("lebih", 8.88, ""), ("kemas,", 9.13, "box")]),
    (10.59, [("lebih", 9.55, ""), ("tersusun.", 9.83, "serif")]),
    (11.79, [("Dia", 10.65, ""), ("punya", 10.85, ""), ("stand", 11.13, "box"), ("dia.", 11.38, "")]),
    (12.77, [("Pengepit,", 11.84, "box")]),
    (13.51, [("pencuci,", 12.82, "box")]),
    (14.05, [("ini", 13.56, ""), ("mata", 13.73, "serif"), ("dia.", 13.88, "")]),
    (15.03, [("Kita", 14.08, ""), ("nak", 14.33, ""), ("pasang", 14.53, "")]),
    (16.13, [("kat", 15.03, ""), ("hujung", 15.28, "box"), ("ni,", 15.68, "")]),
    (18.19, [("ada", 16.19, ""), ("lima", 16.84, "box"), ("pieces.", 17.33, "serif")]),
    (19.31, [("Dia", 18.23, ""), ("punya", 18.43, ""), ("spring", 18.73, "box"), ("dia,", 19.03, "")]),
    (20.07, [("kita", 19.35, ""), ("nak", 19.48, ""), ("letak", 19.61, ""), ("macam tu.", 19.78, "")]),
    (21.55, [("Dia", 20.13, ""), ("punya", 20.43, ""), ("vakum", 21.00, "box")]),
    (22.77, [("untuk", 21.58, ""), ("kita", 21.88, ""), ("nak", 22.13, ""), ("tarik", 22.38, "")]),
    (23.41, [("timah", 22.78, "serif")]),
    (24.89, [("yang", 23.48, ""), ("dah", 23.73, ""), ("tak", 23.98, ""), ("pakai.", 24.18, "")]),
    (26.45, [("Berminat", 24.93, ""), ("dengan", 25.68, "")]),
    (27.71, [("soldering iron", 26.59, "box"), ("ni,", 27.33, "")]),
    (28.31, [("dapatkan", 27.73, ""), ("di", 28.18, "")]),
    (29.38, [("beg kuning", 28.31, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **soldering iron**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.60, end=6.51, kicker="DAPAT SET", title="Lengkap *satu set*",
         items=[("Complete satu set", 2.70), ("Siap beg", 4.50), ("Sangat menarik", 6.08)]),
    dict(kind="check", start=6.55, end=10.59, kicker="01 · SIMPAN", title="Lebih *kemas*",
         items=[("Letak dalam beg", 7.28), ("Lebih kemas", 9.13), ("Lebih tersusun", 9.83)]),
    dict(kind="check", start=10.65, end=13.51, kicker="02 · AKSESORI", title="Siap *aksesori*",
         items=[("Stand", 11.13), ("Pengepit", 11.84), ("Pencuci", 12.82)]),
    dict(kind="check", start=13.56, end=18.19, kicker="03 · MATA", title="5 pieces *mata*",
         items=[("Pasang kat hujung", 15.28), ("Ada 5 pieces", 17.33)]),
    dict(kind="icon", start=18.23, end=20.07, kicker="04 · SPRING", title="Tempat *letak*", icon="star"),
    dict(kind="check", start=20.13, end=24.89, kicker="05 · VAKUM", title="Tarik *timah*",
         items=[("Vakum", 21.00), ("Timah tak pakai", 23.48)]),
]
RAIL = dict(start=6.55, end=24.89, steps=[(6.55, "Kemas"), (10.65, "Aksesori"), (13.56, "5 mata"),
                                         (18.23, "Spring"), (20.13, "Vakum")])
CTA = dict(start=24.93, button_at=27.18,  # video asal habis ~0.7 s selepas "kuning" – CTA mula pada "Berminat"
           button="Tekan *beg kuning*",
           items=["Complete satu set", "Siap beg simpan", "5 pieces mata", "Vakum tarik timah"])
