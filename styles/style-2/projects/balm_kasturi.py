# Balm Bidara Kasturi Kijang (Drive 10T3MwzadYce1bw7Li-hos-VmUdlSoElI)
REMOVE = [
    (0.0, 0.42),      # senyap sebelum "Balm"
    (2.33, 2.535),    # "aa" melekat depan "masalah"
    (7.57, 7.84),     # "okey" sebelum "cara guna"
    (9.50, 10.05),    # "aa … a" sebelum "kalau sakit kepala"
    (11.47, 11.85),   # "okey" sebelum "kalau period"
    (14.12, 14.32),   # "aa" sebelum "terutama"
    (22.80, 26.64),   # "aa memang… aa sangat… okey aa" (cakap terputus), sambung "memang respon"
    (31.05, 32.24),   # "okey" + "hah" sebelum "sakit kepala"
]
VOICE_BOOST = [(14.32, 14.52, 9)]  # "teru-" disebut perlahan
SRC_END = 42.0
TAIL = 1.2
AUDIO_END = 41.40
END = 33.10
CAPTION_Y = 1330      # duduk di meja, balang dipegang paras dada -> kapsyen bawah produk
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.74, [("Balm", 0.10, ""), ("Bidara", 0.42, "box"), ("Kasturi", 1.00, ""), ("Kijang.", 1.45, "serif")]),
    (3.71, [("Masalah", 1.76, ""), ("pening", 2.75, "box"), ("kepala,", 3.15, "")]),
    (4.51, [("sakit", 3.75, "box"), ("kepala,", 4.09, "")]),
    (5.55, [("stres", 4.54, "serif"), ("apa", 4.89, ""), ("semua,", 5.14, "")]),
    (6.59, [("cuba", 5.59, "box"), ("benda", 6.12, ""), ("ni.", 6.39, "")]),
    (8.23, [("Cara guna,", 6.63, ""), ("kita", 7.25, ""), ("sapu", 7.47, "box"), ("saja.", 7.85, "serif")]),
    (9.68, [("Kalau", 8.27, ""), ("sakit kepala,", 8.47, "serif"), ("sapu", 8.97, "box"), ("kat sini.", 9.21, "")]),
    (10.96, [("Kalau", 9.71, ""), ("period", 9.96, ""), ("tak", 10.28, ""), ("teratur,", 10.45, "serif")]),
    (11.94, [("cuba", 10.99, ""), ("sapu", 11.29, "box"), ("kat", 11.49, ""), ("perut.", 11.65, "")]),
    (12.96, [("Terutama", 11.96, ""), ("sekali", 12.46, "")]),
    (14.07, [("kaum", 12.99, ""), ("perempuan tu,", 13.24, "serif")]),
    (15.36, [("sangat", 14.12, ""), ("membantu.", 14.52, "box")]),
    (16.86, [("Benda ni", 15.41, ""), ("aku", 15.97, ""), ("dah bagi.", 16.22, "box")]),
    (17.96, [("Aku", 16.90, ""), ("pada", 17.15, ""), ("isteri aku,", 17.42, "serif")]),
    (19.46, [("kepada", 18.00, ""), ("kawan-kawan,", 18.57, "box")]),
    (20.28, [("saudara", 19.52, ""), ("mara.", 19.90, "")]),
    (21.50, [("Memang", 20.32, ""), ("respon", 21.00, "")]),
    (23.46, [("memang", 21.54, ""), ("sangat", 21.95, ""), ("positif.", 22.40, "box")]),
    (24.72, [("Harga", 23.53, ""), ("sangat", 23.85, ""), ("murah.", 24.20, "box")]),
    (25.96, [("Sakit kepala,", 24.77, "serif"), ("drive", 25.17, ""), ("kereta,", 25.55, "")]),
    (26.86, [("apa", 26.00, ""), ("semua,", 26.30, "")]),
    (28.14, [("pakai", 26.90, "box"), ("macam", 27.25, ""), ("ni.", 27.60, "")]),
    (29.20, [("Berminat", 28.17, ""), ("dengan", 28.70, "")]),
    (31.40, [("Kasturi", 29.25, ""), ("Bidara", 30.14, "box"), ("Kijang ni,", 30.52, "")]),
    (33.10, [("dapatkan", 31.44, ""), ("di", 31.78, ""), ("beg kuning.", 31.88, "serif")]),
]
HOOK = dict(start=0.15, end=1.74, text="review **Balm Bidara**", x=500, y=1090)  # dada, kanan produk

CARDS = [
    dict(kind="check", start=1.79, end=6.58, kicker="MASALAH", title="Pening *kepala*?",
         items=[("Pening kepala", 2.75), ("Sakit kepala", 3.75), ("Stres", 4.54)]),
    dict(kind="check", start=6.59, end=9.65, kicker="01 · CARA GUNA", title="Kita *sapu saja*",
         items=[("Sapu saja", 7.47), ("Sakit kepala, sapu kat sini", 8.97)]),
    dict(kind="check", start=9.68, end=15.33, kicker="02 · PERUT", title="Kaum *perempuan*",
         items=[("Sapu kat perut", 11.29), ("Terutama kaum perempuan", 12.99), ("Sangat membantu", 14.52)]),
    dict(kind="check", start=15.38, end=23.46, kicker="03 · RESPON", title="Sangat *positif*",
         items=[("Isteri aku", 17.42), ("Kawan-kawan", 18.57), ("Saudara mara", 19.52)]),
    dict(kind="check", start=23.50, end=28.12, kicker="04 · MURAH", title="Harga *sangat murah*",
         items=[("Harga sangat murah", 24.20), ("Sakit kepala", 24.77), ("Drive kereta", 25.17)]),
]
RAIL = dict(start=1.79, end=28.12, hide=[(5.00, 8.35), (13.60, 15.35), (24.90, 28.12)],  # label kena muka/tangan
            steps=[(1.79, "Masalah"), (6.59, "Cara guna"), (9.68, "Perut"),
                                          (15.38, "Respon"), (23.50, "Murah")])
CTA = dict(start=28.14, button_at=30.80, button="Tekan *beg kuning*",
           items=["Sapu saja", "Respon sangat positif", "Harga sangat murah"])
