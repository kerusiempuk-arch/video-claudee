# Rod welding (Drive 10A41Vw-CwuqXpNI7vmyBbVUzmpRAmJj1) — kepala di atas frame, rod dipegang paras dada–pinggang → POSITION bottom
# Bina: python3 -I styles/style-3/build.py work/v10a/raw.mp4 styles/style-3/projects/rod_welding.py work/v10a/hf
# Cover: python3 -I tools/cover/make_cover.py work/v10a/raw.mp4 16.2 work/v10a/cover.png --style 3 --title "Rod Welding." --kicker "Harga murah · Berkualiti" --pills "Sangat banyak,Rod · Ubat,Bekas tak berterabur" --pos bottom --y 1300

REMOVE = [
    (0.0, 0.56),    # "Aa"
    (1.95, 2.34),   # "aa"
    (5.10, 5.80),   # "okay, aa"
    (8.55, 9.50),   # "Aa dia," (ulang "dia")
]
SRC_END = 20.95       # selepas "…beg kuning ni"
TAIL = 0.1
POSITION = "bottom"

END = 17.78
HEADS = [
    dict(start=0.0, end=2.23, kicker="Untuk nak", title="Welding."),
    dict(start=2.23, end=4.11, kicker="Ini dia", title="Rod welding.", pills=[(2.4, "Rod · Ubat")]),
    dict(start=4.11, end=6.83, kicker="Isi dia", title="Sangat banyak."),
    dict(start=6.83, end=9.52, kicker="Harga dia", title="Sangat murah."),
    dict(start=9.52, end=10.99, kicker="Barang pun", title="Berkualiti."),
    dict(start=10.99, end=14.04, kicker="Dalam bekas", title="Tak berterabur."),
]
IMAGES = []   # tiada screenshot listing lagi
CTA = dict(start=14.04, text="Beli di beg kuning")   # "Berminat dengan rod welding ni, dapatkan di beg kuning ni"
