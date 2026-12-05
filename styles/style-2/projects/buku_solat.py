# Buku Solat (Drive 1QQa5hAeK0VCs4PPEDg3rM1Yw-s3ieG_b)
# Cover: make_cover.py raw.mp4 1.5 --style 2 --kicker "BUKU SOLAT · 3 HARI" --title "Buku *Solat*" --pills "Beginner–advanced,Cetakan berwarna" --y 1360 (buku paras pinggang, kad di kaki)
REMOVE = [
    (4.85, 5.30),   # "okey"
    (14.82, 17.00), # "okey, aa"
    (23.00, 23.72), # "okey"
    (26.75, 27.20), # "aa"
    (29.05, 29.37), # "aa"
    (33.94, 34.45), # "okey"
    (36.90, 37.50), # "aa"
    (39.04, 39.28), # "aa"
    (39.80, 41.70), # "aa"
    (44.75, 45.41), # "aa"
    (49.88, 50.00), # "aa"
]
SRC_END = 54.40
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 42.80
CAPTION_Y = 655       # buku dipegang paras pinggang (~920–1320 px)

CAPTIONS = [
    (1.98, [("Buku", 0.02, ""), ("Solat,", 0.55, "box"), ("sempurnakan", 0.88, "")]),
    (3.62, [("solat", 1.98, "serif"), ("anda", 2.42, ""), ("dalam", 3.05, ""), ("masa", 3.29, "")]),
    (5.11, [("tiga", 3.62, ""), ("hari,", 3.93, "box"), ("dengan", 4.34, "")]),
    (7.23, [("membaca", 5.11, ""), ("dan", 6.08, ""), ("mengamalkan", 6.33, "serif")]),
    (8.46, [("buku", 7.23, ""), ("ini,", 7.58, ""), ("kita", 7.60, ""), ("boleh", 7.98, "")]),
    (10.29, [("belajar,", 8.46, ""), ("sangat", 9.13, ""), ("banyak", 9.78, "")]),
    (11.24, [("manfaatnya.", 10.29, "serif")]),
    (12.57, [("Solat", 11.24, ""), ("adalah", 11.79, "")]),
    (13.56, [("tiang", 12.57, ""), ("agama.", 12.95, "box")]),
    (14.89, [("Levelnya", 13.56, ""), ("daripada", 14.20, "")]),
    (16.61, [("beginner,", 14.89, "box"), ("intermediate", 15.52, "")]),
    (18.08, [("sampai", 16.61, ""), ("level", 17.18, ""), ("3,", 17.60, "")]),
    (18.84, [("advanced.", 18.08, "serif")]),
    (20.36, [("Dalamnya", 18.84, ""), ("kita", 19.51, ""), ("tengok", 19.85, "")]),
    (21.76, [("cetakan", 20.36, ""), ("berwarna,", 21.02, "box")]),
    (23.09, [("sangat", 21.76, ""), ("cantik,", 22.15, "serif")]),
    (23.51, [("sangat", 22.67, ""), ("menarik.", 23.09, "")]),
    (24.53, [("Tak", 23.51, ""), ("jemu", 23.71, "box"), ("belajar", 24.08, "")]),
    (25.78, [("menggunakan", 24.53, ""), ("buku", 25.25, ""), ("ini.", 25.50, "")]),
    (27.09, [("Kertas", 25.78, ""), ("dia", 26.31, ""), ("pun", 26.42, ""), ("sangat", 26.64, "")]),
    (27.97, [("berkualiti,", 27.09, "serif")]),
    (29.31, [("dia", 27.97, ""), ("mengajar", 28.19, ""), ("di", 28.81, ""), ("dalam", 28.94, "")]),
    (30.40, [("buku", 29.31, ""), ("ini,", 29.61, ""), ("kita", 30.10, "")]),
    (31.77, [("dapat", 30.40, ""), ("belajar", 30.80, ""), ("dari", 31.36, "")]),
    (32.96, [("segi", 31.77, ""), ("permulaan.", 32.00, "box")]),
    (34.29, [("Dengan", 32.96, ""), ("buku", 33.36, ""), ("ini,", 33.62, ""), ("kita", 33.95, "")]),
    (35.28, [("dapat", 34.29, ""), ("belajar", 34.61, ""), ("cara", 35.01, "")]),
    (36.58, [("berwuduk,", 35.28, "box"), ("solat,", 36.01, "")]),
    (37.60, [("rukun", 36.58, ""), ("solat,", 36.97, "serif")]),
    (39.29, [("doa,", 37.60, ""), ("sujud", 38.32, ""), ("sahwi,", 38.71, "box")]),
    (40.68, [("dah", 39.29, ""), ("banyak", 39.54, ""), ("lagi.", 40.05, "")]),
    (40.96, [("Berminat,", 40.68, "")]),
    (41.67, [("dapatkan", 40.96, ""), ("di", 41.53, "")]),
    (42.80, [("beg kuning", 41.67, "serif")]),
]

HOOK = dict(start=0.15, end=2.4, text="review **buku solat**", x=350, y=1360)  # bawah buku (buku paras pinggang)

CARDS = [
    dict(kind="check", start=2.42, end=13.56, kicker="01 · 3 HARI", title="Solat *sempurna*",
         items=[("Dalam masa 3 hari", 3.93), ("Baca & amalkan", 6.33), ("Banyak manfaat", 10.29)]),
    dict(kind="check", start=13.56, end=18.84, kicker="02 · LEVEL", title="Semua *level*",
         items=[("Beginner", 14.89), ("Intermediate", 15.52), ("Advanced", 18.08)]),
    dict(kind="check", start=18.84, end=25.78, kicker="03 · CETAKAN", title="Cetakan *berwarna*",
         items=[("Sangat cantik", 22.15), ("Sangat menarik", 23.09), ("Tak jemu belajar", 23.71)]),
    dict(kind="icon", start=25.78, end=27.97, kicker="04 · KERTAS", title="Sangat *berkualiti*", icon="shield"),
    dict(kind="check", start=27.97, end=39.29, kicker="05 · ISI", title="Belajar *solat*",
         items=[("Cara berwuduk", 35.28), ("Rukun solat", 36.58), ("Doa & sujud sahwi", 38.32)]),
]
RAIL = dict(start=2.42, end=39.29, steps=[(2.42, "3 Hari"), (13.56, "Level"), (18.84, "Cetakan"), (25.78, "Kertas"), (27.97, "Isi")])
CTA = dict(start=39.29, button_at=40.60,  # mula awal: video habis ~0.25 s selepas "kuning", senarai CTA perlu >= 2 s
           button="Tekan *beg kuning*",
           items=["Solat sempurna 3 hari", "Beginner hingga advanced", "Cetakan berwarna", "Kertas berkualiti"])
