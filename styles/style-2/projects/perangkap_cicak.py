# Perangkap Cicak (Drive 16HFryLxAk5tTtMD59F8visDOjZkZ3Qqd)
# Bina: python3 -I styles/style-2/build.py work/v16HF/raw.mp4 styles/style-2/projects/perangkap_cicak.py work/v16HF/hf

REMOVE = [
    (0.00, 0.49),    # "Aa," pembuka
    (1.45, 2.16),    # "perangkap" pertama (ulang) – simpan "perangkap cicak"
    (8.40, 9.70),    # "nak guna," pertama – simpan "cara nak guna"
    (11.45, 11.94),  # "Aa,"
    (13.00, 13.62),  # "aa"
    (6.76, 7.03),    # "Aa" sebelum "ini umpan dia"
    (26.30, 28.60),  # "Dengan harga, harga" – ulang, simpan "Harga pun sangat murah"
]
SRC_END = 38.36
TAIL = 1.2
AUDIO_END = 37.32   # selepas "kuning" penuh, sebelum "ni"

END = 30.77
CAPTION_Y = 655       # muka rendah dalam frame – 545 tutup mulut

CAPTIONS = [
    (0.99, [("Tengok", 0.04, ""), ("banyak", 0.50, "")]),
    (2.40, [("perangkap", 0.99, ""), ("cicak,", 1.75, "serif")]),
    (3.75, [("ataupun", 2.40, ""), ("lipas", 3.18, "box"), ("pun,", 3.48, "")]),
    (4.93, [("kita", 3.75, ""), ("boleh", 4.13, ""), ("ke,", 4.66, "")]),
    (5.65, [("dia", 4.93, ""), ("melekat.", 5.16, "serif")]),
    (6.65, [("Ini", 5.65, ""), ("umpan", 5.81, "box"), ("dia,", 6.22, "")]),
    (7.47, [("cara", 6.65, ""), ("nak", 7.05, ""), ("guna", 7.25, "")]),
    (8.40, [("sangat", 7.47, ""), ("senang.", 7.92, "serif")]),
    (9.44, [("Kita", 8.40, ""), ("buka", 8.63, ""), ("saja", 8.90, ""), ("ini.", 9.08, "")]),
    (10.26, [("Ini", 9.44, ""), ("seal", 9.69, "box"), ("dia,", 9.95, "")]),
    (11.05, [("kita", 10.26, ""), ("buka", 10.53, ""), ("seal", 10.80, "")]),
    (11.58, [("dan", 11.05, ""), ("kita", 11.24, "")]),
    (12.46, [("letak", 11.58, ""), ("umpan", 11.88, "serif"), ("ini.", 12.14, "")]),
    (13.45, [("Nanti", 12.46, ""), ("cicak", 12.96, "box")]),
    (14.24, [("ataupun", 13.45, ""), ("lipas,", 13.95, "box")]),
    (15.98, [("atau", 14.24, ""), ("apa-apa", 14.57, ""), ("serangga,", 15.13, "serif")]),
    (16.98, [("dia", 15.98, ""), ("akan", 16.17, ""), ("datang", 16.52, ""), ("kat", 16.80, "")]),
    (17.80, [("sini,", 16.98, ""), ("dia", 17.30, ""), ("terus", 17.48, "")]),
    (18.38, [("melekat.", 17.80, "box")]),
    (19.62, [("Sangat", 18.38, ""), ("berkesan.", 18.79, "serif")]),
    (20.33, [("Getah", 19.62, "box"), ("dia,", 20.12, "")]),
    (21.37, [("sangat", 20.33, ""), ("kuat.", 20.77, "")]),
    (22.96, [("Harga", 21.37, ""), ("pun", 21.69, ""), ("sangat", 22.02, ""), ("murah.", 22.49, "serif")]),
    (23.95, [("Tengok", 22.96, ""), ("dengan", 23.46, ""), ("banyak", 23.61, "")]),
    (24.71, [("macam", 23.95, ""), ("ini,", 24.25, "")]),
    (25.46, [("sepuluh pek.", 24.71, "box")]),
    (26.88, [("Memang", 25.46, ""), ("sangat", 25.96, ""), ("berbaloi.", 26.19, "serif")]),
    (27.87, [("Berminat", 26.92, ""), ("dengan", 27.44, "")]),
    (29.26, [("perangkap", 27.87, ""), ("cicak", 28.56, "box"), ("ni,", 28.87, "")]),
    (30.77, [("klik", 29.26, ""), ("beg kuning", 29.48, "serif")]),
]

HOOK = dict(start=0.15, end=2.40, text="review **perangkap cicak**", x=350, y=1330)  # pek dipegang paras dada → hook bawah kipas pek

CARDS = [
    dict(kind="check", start=2.40, end=5.65, kicker="01 · TANGKAP", title="Cicak & *lipas*",
         items=[("Cicak", 2.60), ("Lipas", 3.18), ("Terus melekat", 5.16)]),
    dict(kind="check", start=5.65, end=12.46, kicker="02 · CARA GUNA", title="Sangat *senang*",
         items=[("Sangat senang", 7.92), ("Buka seal", 10.53), ("Letak umpan", 11.88)]),
    dict(kind="check", start=12.46, end=18.38, kicker="03 · MELEKAT", title="Semua *serangga*",
         items=[("Cicak", 12.96), ("Lipas", 13.95), ("Apa-apa serangga", 15.13)]),
    dict(kind="check", start=18.38, end=21.37, kicker="04 · GETAH", title="Sangat *kuat*",
         items=[("Sangat berkesan", 18.79), ("Getah sangat kuat", 20.77)]),
    dict(kind="check", start=21.37, end=26.92, kicker="05 · MURAH", title="Sangat *berbaloi*",
         items=[("Harga sangat murah", 22.49), ("Sepuluh pek", 24.71), ("Memang berbaloi", 26.19)]),
]
RAIL = dict(start=2.40, end=26.92, steps=[(2.40, "Tangkap"), (5.65, "Cara guna"), (12.46, "Melekat"),
                                          (18.38, "Getah"), (21.37, "Murah")])
CTA = dict(start=26.92, button_at=28.56, button="Tekan *beg kuning*",
           items=["Cicak & lipas melekat", "Senang guna", "Getah sangat kuat", "Sepuluh pek, murah"])
