# Pad terapi garam panas (Drive 11Te9B4SKEXemBT-ruew2UzuIXr3OAT-c)
REMOVE = [
    (0.0, 1.15),    # "Nah, tak nak" – permulaan terputus
    (5.0, 5.45),    # "aa"
    (7.60, 8.22),   # "okay"
    (9.30, 9.58),   # "aa"
    (16.45, 16.99), # "aa"
    (22.60, 24.50), # "Haa, baik ni"
    (31.60, 32.33), # "okay"
    (45.50, 46.60), # "okay"
    (48.10, 48.60), # "haa"
    (52.32, 52.64), # "ah"
    (53.50, 53.77), # "a"
    (55.85, 56.31), # "aa"
    (56.95, 57.21), # "alat," – ulangan ("alat, alat beg dia")
    (59.60, 62.35), # "Dan kita letak kat bahagian badan kita" – ambil ulangan kedua
    (65.28, 65.95), # "haa"
]
SRC_END = 70.05
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong (cut.wav)
END = 52.25
CAPTION_Y = 655

CAPTIONS = [
    (0.87, [("Sangat", 0.08, ""), ("selesa", 0.43, "serif")]),
    (2.20, [("aku", 0.87, ""), ("pakai", 1.15, ""), ("benda", 1.53, ""), ("ni.", 1.82, "")]),
    (3.73, [("Lenguh-lenguh", 2.20, "box"), ("bahu,", 3.35, "")]),
    (5.12, [("memang", 3.73, ""), ("dia", 4.30, ""), ("akan", 4.51, ""), ("dapat", 4.77, "")]),
    (5.84, [("kurangkan.", 5.12, "serif")]),
    (7.03, [("Selain", 5.84, ""), ("pada", 6.28, ""), ("bahu,", 6.61, "box")]),
    (8.15, [("kita", 7.03, ""), ("juga", 7.37, ""), ("boleh", 7.67, "")]),
    (9.20, [("letak", 8.15, ""), ("di", 8.45, ""), ("pinggang", 8.61, "box"), ("ni.", 9.00, "")]),
    (10.52, [("Sakit-sakit", 9.20, ""), ("pinggang", 9.81, "serif"), ("ke", 10.22, ""), ("apa", 10.35, "")]),
    (12.08, [("semua,", 10.52, ""), ("lenguh-lenguh", 10.97, ""), ("pinggang.", 11.55, "box")]),
    (13.04, [("Sakit", 12.08, ""), ("perut,", 12.49, "box")]),
    (14.39, [("terutama", 13.04, ""), ("sekali", 13.68, "")]),
    (15.52, [("wanita", 14.39, ""), ("yang", 14.72, ""), ("period.", 14.92, "serif")]),
    (16.72, [("Sakit", 15.52, ""), ("lutut", 15.93, "box"), ("ke", 16.32, ""), ("apa", 16.48, "")]),
    (18.52, [("semua,", 16.72, ""), ("sangat", 17.12, ""), ("membantu.", 17.83, "serif")]),
    (20.60, [("Dalam", 18.52, ""), ("ni,", 19.12, ""), ("dia", 19.36, ""), ("garam,", 19.72, "box")]),
    (21.87, [("terapi", 20.60, ""), ("garam.", 21.04, "serif")]),
    (22.87, [("Dia", 21.87, ""), ("panaskan", 22.30, "")]),
    (24.08, [("menggunakan", 22.87, ""), ("elektrik.", 23.37, "box")]),
    (25.00, [("Kita", 24.08, ""), ("boleh", 24.32, ""), ("kawal", 24.62, "serif"), ("dia.", 24.90, "")]),
    (25.36, [("Ada", 25.00, ""), ("set", 25.18, "")]),
    (27.28, [("jangka", 25.36, ""), ("masa", 25.91, "box"), ("nak", 26.33, ""), ("guna,", 26.81, "")]),
    (28.66, [("30", 27.28, "box"), ("minit,", 27.92, "")]),
    (30.04, [("45", 28.66, "box"), ("minit,", 29.30, "")]),
    (31.28, [("60", 30.04, "box"), ("minit.", 30.68, "")]),
    (32.25, [("Dan", 31.28, ""), ("lagi", 31.50, ""), ("satu,", 31.80, "")]),
    (33.59, [("tahap", 32.25, ""), ("kepanasan", 32.62, "serif"), ("dia", 33.29, "")]),
    (35.08, [("daripada", 33.59, ""), ("level", 34.30, ""), ("1", 34.77, "box")]),
    (36.72, [("sampai", 35.08, ""), ("ke", 35.67, ""), ("level", 35.88, ""), ("9.", 36.42, "box")]),
    (37.77, [("Dia", 36.72, ""), ("membantu", 37.01, "")]),
    (39.03, [("melancarkan", 37.77, "serif")]),
    (40.32, [("pengaliran", 39.03, ""), ("darah.", 39.78, "box")]),
    (41.85, [("Sebabnya,", 40.32, ""), ("kalau", 41.08, ""), ("kita", 41.47, "")]),
    (43.21, [("pergi", 41.85, ""), ("fisioterapi,", 42.17, "box")]),
    (44.26, [("ada", 43.21, ""), ("juga", 43.41, ""), ("alat", 43.67, "")]),
    (45.47, [("beg", 44.26, "box"), ("dia", 44.45, ""), ("untuk", 44.72, ""), ("nak", 45.16, "")]),
    (46.20, [("panaskan.", 45.47, "serif")]),
    (47.37, [("Dah", 46.20, ""), ("letak", 46.39, ""), ("pada", 46.70, ""), ("bahagian", 46.97, "")]),
    (48.20, [("badan", 47.37, "box"), ("kita", 47.73, "")]),
    (49.75, [("yang", 48.20, ""), ("perlu", 48.54, ""), ("dirawat.", 48.98, "serif")]),
    (51.06, [("Berminat,", 49.75, ""), ("dapatkan", 50.51, "")]),
    (52.25, [("beg kuning", 51.06, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **terapi garam**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=2.20, end=5.84, kicker="01 · BAHU", title="Kurang *lenguh*", icon="heart"),
    dict(kind="check", start=5.84, end=18.52, kicker="02 · SESUAI", title="Pelbagai *sakit*",
         items=[("Sakit pinggang", 9.81), ("Sakit perut", 12.49), ("Sakit lutut", 15.93)]),
    dict(kind="check", start=18.52, end=24.08, kicker="03 · GARAM", title="Terapi *garam*",
         items=[("Garam dalam pad", 19.72), ("Panas guna elektrik", 23.37)]),
    dict(kind="check", start=24.08, end=31.28, kicker="04 · MASA", title="Boleh *kawal*",
         items=[("30 minit", 27.28), ("45 minit", 28.66), ("60 minit", 30.04)]),
    dict(kind="icon", start=31.28, end=36.72, kicker="05 · SUHU", title="Level *1 – 9*", icon="bolt"),
    dict(kind="icon", start=36.72, end=40.32, kicker="06 · DARAH", title="Lancar *darah*", icon="heart"),
    dict(kind="icon", start=40.32, end=47.73, kicker="07 · FISIOTERAPI", title="Macam *fisioterapi*", icon="shield"),
]
RAIL = dict(start=2.20, end=47.73, steps=[(2.20, "Bahu"), (5.84, "Sakit"), (18.52, "Garam"), (24.08, "Masa"),
                                          (31.28, "Suhu"), (36.72, "Darah"), (40.32, "Fisio")])
CTA = dict(start=47.73, button_at=50.05, button="Tekan *beg kuning*",
           items=["Terapi garam panas", "Masa 30 / 45 / 60 minit", "Suhu level 1 – 9", "Lancar pengaliran darah"])
