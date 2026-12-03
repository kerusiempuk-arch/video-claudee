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
IMAGES = []
CTA = dict(start=23.9, text="Beli di beg kuning")
