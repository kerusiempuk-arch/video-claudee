# Balm Bidara Kasturi Kijang (Drive 10T3MwzadYce1bw7Li-hos-VmUdlSoElI)
REMOVE = [
    (0.0, 0.42),      # senyap sebelum "Balm"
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
END = 33.31
CAPTION_Y = 1330      # duduk di meja, balang dipegang paras dada -> kapsyen bawah produk
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.92, [("Balm", 0.10, ""), ("Bidara", 0.42, "box"), ("Kasturi", 1.00, ""), ("Kijang.", 1.45, "serif")]),
    (3.92, [("Masalah", 1.97, ""), ("pening", 2.95, "box"), ("kepala,", 3.35, "")]),
    (4.72, [("sakit", 3.95, "box"), ("kepala,", 4.30, "")]),
    (5.76, [("stres", 4.75, "serif"), ("apa", 5.10, ""), ("semua,", 5.35, "")]),
    (6.80, [("cuba", 5.80, "box"), ("benda", 6.32, ""), ("ni.", 6.60, "")]),
    (8.44, [("Cara guna,", 6.84, ""), ("kita", 7.45, ""), ("sapu", 7.68, "box"), ("saja.", 8.05, "serif")]),
    (9.88, [("Kalau", 8.47, ""), ("sakit kepala,", 8.68, "serif"), ("sapu", 9.18, "box"), ("kat sini.", 9.42, "")]),
    (11.16, [("Kalau", 9.91, ""), ("period", 10.17, ""), ("tak", 10.48, ""), ("teratur,", 10.65, "serif")]),
    (12.14, [("cuba", 11.20, ""), ("sapu", 11.50, "box"), ("kat", 11.70, ""), ("perut.", 11.86, "")]),
    (13.16, [("Terutama", 12.16, ""), ("sekali", 12.66, "")]),
    (14.28, [("kaum", 13.20, ""), ("perempuan tu,", 13.45, "serif")]),
    (15.56, [("sangat", 14.33, ""), ("membantu.", 14.72, "box")]),
    (17.06, [("Benda ni", 15.62, ""), ("aku", 16.18, ""), ("dah bagi.", 16.42, "box")]),
    (18.16, [("Aku", 17.10, ""), ("pada", 17.35, ""), ("isteri aku,", 17.62, "serif")]),
    (19.66, [("kepada", 18.20, ""), ("kawan-kawan,", 18.77, "box")]),
    (20.48, [("saudara", 19.72, ""), ("mara.", 20.10, "")]),
    (21.70, [("Memang", 20.52, ""), ("respon", 21.20, "")]),
    (23.66, [("memang", 21.74, ""), ("sangat", 22.15, ""), ("positif.", 22.60, "box")]),
    (24.92, [("Harga", 23.73, ""), ("sangat", 24.05, ""), ("murah.", 24.40, "box")]),
    (26.16, [("Sakit kepala,", 24.97, "serif"), ("drive", 25.37, ""), ("kereta,", 25.75, "")]),
    (27.06, [("apa", 26.20, ""), ("semua,", 26.50, "")]),
    (28.34, [("pakai", 27.10, "box"), ("macam", 27.45, ""), ("ni.", 27.80, "")]),
    (29.40, [("Berminat", 28.37, ""), ("dengan", 28.90, "")]),
    (31.60, [("Kasturi", 29.45, ""), ("Bidara", 30.34, "box"), ("Kijang ni,", 30.72, "")]),
    (33.31, [("dapatkan", 31.64, ""), ("di", 31.98, ""), ("beg kuning.", 32.08, "serif")]),
]
HOOK = dict(start=0.15, end=1.95, text="review **Balm Bidara**", x=500, y=1090)  # dada, kanan produk

CARDS = [
    dict(kind="check", start=2.00, end=6.78, kicker="MASALAH", title="Pening *kepala*?",
         items=[("Pening kepala", 2.95), ("Sakit kepala", 3.95), ("Stres", 4.75)]),
    dict(kind="check", start=6.80, end=9.86, kicker="01 · CARA GUNA", title="Kita *sapu saja*",
         items=[("Sapu saja", 7.68), ("Sakit kepala, sapu kat sini", 9.18)]),
    dict(kind="check", start=9.88, end=15.54, kicker="02 · PERUT", title="Kaum *perempuan*",
         items=[("Sapu kat perut", 11.50), ("Terutama kaum perempuan", 13.20), ("Sangat membantu", 14.72)]),
    dict(kind="check", start=15.58, end=23.66, kicker="03 · RESPON", title="Sangat *positif*",
         items=[("Isteri aku", 17.62), ("Kawan-kawan", 18.77), ("Saudara mara", 19.72)]),
    dict(kind="check", start=23.70, end=28.32, kicker="04 · MURAH", title="Harga *sangat murah*",
         items=[("Harga sangat murah", 24.40), ("Sakit kepala", 24.97), ("Drive kereta", 25.37)]),
]
RAIL = dict(start=2.00, end=28.32, hide=[(5.20, 8.55), (13.80, 15.55), (25.10, 28.32)],  # label kena muka/tangan
            steps=[(2.00, "Masalah"), (6.80, "Cara guna"), (9.88, "Perut"),
                                          (15.58, "Respon"), (23.70, "Murah")])
CTA = dict(start=28.34, button_at=31.00, button="Tekan *beg kuning*",
           items=["Sapu saja", "Respon sangat positif", "Harga sangat murah"])
