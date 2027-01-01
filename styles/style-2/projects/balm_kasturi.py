# Balm Bidara Kasturi Kijang (Drive 10T3MwzadYce1bw7Li-hos-VmUdlSoElI)
REMOVE = [
    (0.0, 0.42),      # senyap sebelum "Balm"
    (2.33, 2.535),    # "aa" melekat depan "masalah"
    (7.57, 7.84),     # "okey" sebelum "cara guna"
    (9.50, 10.05),    # "aa … a" sebelum "kalau sakit kepala"
    (11.47, 17.65),   # "okey" + ayat "period tak teratur… sangat membantu" (dakwaan kesihatan – owner: buang)
    (22.80, 26.64),   # "aa memang… aa sangat… okey aa" (cakap terputus), sambung "memang respon"
    (31.05, 32.24),   # "okey" + "hah" sebelum "sakit kepala"
]
SRC_END = 42.0
TAIL = 1.2
AUDIO_END = 41.40
END = 27.50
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
    (11.26, [("Benda ni", 9.81, ""), ("aku", 10.37, ""), ("dah bagi.", 10.62, "box")]),
    (12.36, [("Aku", 11.30, ""), ("pada", 11.55, ""), ("isteri aku,", 11.82, "serif")]),
    (13.86, [("kepada", 12.40, ""), ("kawan-kawan,", 12.97, "box")]),
    (14.68, [("saudara", 13.92, ""), ("mara.", 14.30, "")]),
    (15.90, [("Memang", 14.72, ""), ("respon", 15.40, "")]),
    (17.86, [("memang", 15.94, ""), ("sangat", 16.35, ""), ("positif.", 16.80, "box")]),
    (19.12, [("Harga", 17.93, ""), ("sangat", 18.25, ""), ("murah.", 18.60, "box")]),
    (20.36, [("Sakit kepala,", 19.17, "serif"), ("drive", 19.57, ""), ("kereta,", 19.95, "")]),
    (21.26, [("apa", 20.40, ""), ("semua,", 20.70, "")]),
    (22.54, [("pakai", 21.30, "box"), ("macam", 21.65, ""), ("ni.", 22.00, "")]),
    (23.60, [("Berminat", 22.57, ""), ("dengan", 23.10, "")]),
    (25.80, [("Kasturi", 23.65, ""), ("Bidara", 24.54, "box"), ("Kijang ni,", 24.92, "")]),
    (27.50, [("dapatkan", 25.84, ""), ("di", 26.18, ""), ("beg kuning.", 26.28, "serif")]),
]
HOOK = dict(start=0.15, end=1.74, text="review **Balm Bidara**", x=500, y=1090)  # dada, kanan produk

CARDS = [
    dict(kind="check", start=1.79, end=6.58, kicker="MASALAH", title="Pening *kepala*?",
         items=[("Pening kepala", 2.75), ("Sakit kepala", 3.75), ("Stres", 4.54)]),
    dict(kind="check", start=6.59, end=9.65, kicker="01 · CARA GUNA", title="Kita *sapu saja*",
         items=[("Sapu saja", 7.47), ("Sakit kepala, sapu kat sini", 8.97)]),
    dict(kind="check", start=9.78, end=17.86, kicker="02 · RESPON", title="Sangat *positif*",
         items=[("Isteri aku", 11.82), ("Kawan-kawan", 12.97), ("Saudara mara", 13.92)]),
    dict(kind="check", start=17.90, end=22.52, kicker="03 · MURAH", title="Harga *sangat murah*",
         items=[("Harga sangat murah", 18.60), ("Sakit kepala", 19.17), ("Drive kereta", 19.57)]),
]
RAIL = dict(start=1.79, end=22.52, hide=[(5.00, 8.35), (19.30, 22.52)],  # label kena muka/tangan
            steps=[(1.79, "Masalah"), (6.59, "Cara guna"),
                                          (9.78, "Respon"), (17.90, "Murah")])
CTA = dict(start=22.54, button_at=25.20, button="Tekan *beg kuning*",
           items=["Sapu saja", "Respon sangat positif", "Harga sangat murah"])
# Cover: python3 -I tools/cover/make_cover.py work/balm_kasturi/raw.mp4 1.0 work/balm_kasturi/cover.png --style 2 --kicker "sapu saja" \
#   --title "Balm Bidara *Kasturi Kijang*" --pills "Sapu saja,Respon positif,Harga murah" --y 1330
