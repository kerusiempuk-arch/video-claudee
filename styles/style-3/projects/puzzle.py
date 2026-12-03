# Puzzle Magic / Puzzle Nombor Matematik (Drive 10Zs90k5WHWQrQIPzo6t7erL3xbO2krZW) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/puzzle.py work/v1/hf

REMOVE = [
    (0.00, 0.66),    # "aa"
    (4.62, 5.07),    # "aa"
    (8.90, 9.50),    # "okay"
    (18.10, 18.59),  # "aa"
    (19.85, 20.33),  # "nah"
]
SRC_END = 32.05
TAIL = 0.1
# Produk dipegang di separuh atas frame → tajuk & CTA di BAWAH.
POSITION = "bottom"

END = 27.19  # dari --plan
HEADS = [  # masa SELEPAS potong
    dict(start=0.0, end=4.0, kicker="Anak-anak", title="Kenal nombor.",
         pills=[(1.44, "Baru nak kenal nombor"), (3.08, "Sangat sesuai")]),
    dict(start=4.0, end=7.95, kicker="Ini dia", title="Puzzle Magic.",
         pills=[(6.09, "Puzzle Nombor Matematik")]),
    dict(start=7.95, end=11.3, kicker="Tertulis", title="Nombor asas."),
    dict(start=11.3, end=13.3, kicker="Nombor · hingga", big=[(11.37, "0"), (12.52, "9")],
         sub="kosong sampai sembilan."),
    dict(start=13.3, end=16.15, kicker="Design", title="Warna-warni.", pills=[(15.4, "Sangat menarik")]),
    dict(start=16.15, end=23.9, kicker="Operasi asas", title="Kira-kira.",
         pills=[(19.56, "Tambah · Tolak"), (21.23, "Darab · Bahagi"), (22.5, "Sama dengan")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); 1/9 tak guna (ada "80% OFF" – harga tak disebut)
    dict(src="work/v1/img/p2.jpg", start=4.4, end=7.95),    # listing 2/9 – "Puzzle Magic"
    dict(src="work/v1/img/p3.jpg", start=13.6, end=16.15),  # listing 4/9 – warna-warni
    dict(src="work/v1/img/p4.jpg", start=19.4, end=23.9),   # listing 7/9 – + − × ÷ = (operasi asas)
]
CTA = dict(start=23.9, text="Beli di beg kuning")
