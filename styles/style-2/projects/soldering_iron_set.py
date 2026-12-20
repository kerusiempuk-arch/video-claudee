# Soldering iron set dalam beg (Drive 17vOpHy6NwSz0OXwkGdw7q0omj4O8gr-Q) — produk sama pernah diedit Style 1 (soldering_iron.py, video lain)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>
REMOVE = [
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
END = 30.45
CAPTION_Y = 655

CAPTIONS = [
    (1.55, [("Soldering", 0.45, "box"), ("iron,", 1.00, "serif")]),
    (2.98, [("dengan", 1.60, ""), ("complete", 1.95, ""), ("satu", 2.50, ""), ("set", 2.70, "box")]),
    (3.85, [("macam", 3.15, ""), ("ni,", 3.45, "")]),
    (4.92, [("dengan", 3.88, ""), ("siap", 4.20, ""), ("beg", 4.50, "box"), ("dia", 4.75, "")]),
    (5.72, [("macam", 4.92, ""), ("ni", 5.15, ""), ("lagi.", 5.30, "")]),
    (6.75, [("Sangat", 5.76, ""), ("sesuai,", 6.10, "serif")]),
    (7.58, [("sangat", 6.80, ""), ("menarik.", 7.15, "serif")]),
    (8.58, [("Letak", 7.62, ""), ("dalam", 8.05, ""), ("beg", 8.35, "box")]),
    (9.58, [("lepas", 8.60, ""), ("guna,", 8.95, "")]),
    (10.58, [("nampak", 9.63, ""), ("lebih", 9.95, ""), ("kemas,", 10.20, "box")]),
    (11.66, [("lebih", 10.62, ""), ("tersusun.", 10.90, "serif")]),
    (12.86, [("Dia", 11.72, ""), ("punya", 11.92, ""), ("stand", 12.20, "box"), ("dia.", 12.45, "")]),
    (13.84, [("Pengepit,", 12.91, "box")]),
    (14.58, [("pencuci,", 13.89, "box")]),
    (15.12, [("ini", 14.63, ""), ("mata", 14.80, "serif"), ("dia.", 14.95, "")]),
    (16.10, [("Kita", 15.15, ""), ("nak", 15.40, ""), ("pasang", 15.60, "")]),
    (17.20, [("kat", 16.10, ""), ("hujung", 16.35, "box"), ("ni,", 16.75, "")]),
    (19.26, [("ada", 17.26, ""), ("lima", 17.91, "box"), ("pieces.", 18.40, "serif")]),
    (20.38, [("Dia", 19.30, ""), ("punya", 19.50, ""), ("spring", 19.80, "box"), ("dia,", 20.10, "")]),
    (21.14, [("kita", 20.42, ""), ("nak", 20.55, ""), ("letak", 20.68, ""), ("macam tu.", 20.85, "")]),
    (22.62, [("Dia", 21.20, ""), ("punya", 21.50, ""), ("vakum", 22.07, "box")]),
    (23.84, [("untuk", 22.65, ""), ("kita", 22.95, ""), ("nak", 23.20, ""), ("tarik", 23.45, "")]),
    (24.48, [("timah", 23.85, "serif")]),
    (25.96, [("yang", 24.55, ""), ("dah", 24.80, ""), ("tak", 25.05, ""), ("pakai.", 25.25, "")]),
    (27.52, [("Berminat", 26.00, ""), ("dengan", 26.75, "")]),
    (28.78, [("soldering iron", 27.66, "box"), ("ni,", 28.40, "")]),
    (29.38, [("dapatkan", 28.80, ""), ("di", 29.25, "")]),
    (30.45, [("beg kuning", 29.38, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **soldering iron**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.60, end=7.58, kicker="DAPAT SET", title="Lengkap *satu set*",
         items=[("Complete satu set", 2.70), ("Siap beg", 4.50), ("Sangat menarik", 7.15)]),
    dict(kind="check", start=7.62, end=11.66, kicker="01 · SIMPAN", title="Lebih *kemas*",
         items=[("Letak dalam beg", 8.35), ("Lebih kemas", 10.20), ("Lebih tersusun", 10.90)]),
    dict(kind="check", start=11.72, end=14.58, kicker="02 · AKSESORI", title="Siap *aksesori*",
         items=[("Stand", 12.20), ("Pengepit", 12.91), ("Pencuci", 13.89)]),
    dict(kind="check", start=14.63, end=19.26, kicker="03 · MATA", title="5 pieces *mata*",
         items=[("Pasang kat hujung", 16.35), ("Ada 5 pieces", 18.40)]),
    dict(kind="icon", start=19.30, end=21.14, kicker="04 · SPRING", title="Tempat *letak*", icon="star"),
    dict(kind="check", start=21.20, end=25.96, kicker="05 · VAKUM", title="Tarik *timah*",
         items=[("Vakum", 22.07), ("Timah tak pakai", 24.55)]),
]
RAIL = dict(start=7.62, end=25.96, steps=[(7.62, "Kemas"), (11.72, "Aksesori"), (14.63, "5 mata"),
                                         (19.30, "Spring"), (21.20, "Vakum")])
CTA = dict(start=26.00, button_at=28.25,  # video asal habis ~0.7 s selepas "kuning" – CTA mula pada "Berminat"
           button="Tekan *beg kuning*",
           items=["Complete satu set", "Siap beg simpan", "5 pieces mata", "Vakum tarik timah"])
