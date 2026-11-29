# Ubat nyamuk lingkaran + stand (Drive 1Th-OQmhJuOLfr2Y0YrQCyniE37jUw9NR) — Style 3
# Bina: python3 -I styles/style-3/build.py work/ubatnyamuk/raw.mp4 styles/style-3/projects/ubatnyamuk.py work/ubatnyamuk/hf

REMOVE = [
    (4.98, 5.29),    # "aa" (sebelum "ini mosquito coil")
    (7.06, 8.13),    # "okay, aa"
    (12.55, 13.47),  # "okay, aa"
    (16.55, 17.40),  # "aa, okey"
    (19.40, 20.07),  # "okey, aa"
    (21.43, 21.79),  # "aa"
    (23.62, 23.97),  # "aa"
    (26.85, 27.17),  # "aa"
    (28.18, 28.97),  # "okey, aa"
    (30.90, 31.47),  # "okey"
    (35.60, 36.58),  # bunyi bising
    (38.53, 39.05),  # "okey"
]
SRC_END = 41.85
TAIL = 1.9

# Kepala di bahagian atas frame (y ~5–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 29.02
HEADS = [  # masa SELEPAS potong
    dict(start=0.0, end=4.7, kicker="Suka lepak", title="Waktu malam.",
         pills=[(1.75, "Sama kawan-kawan"), (3.0, "Terutama malam")]),
    dict(start=4.7, end=5.95, kicker="Penyelesaian", title="Mosquito Coils."),
    dict(start=5.95, end=10.0, kicker="Lingkaran dia", title="Lain dari lain.",
         pills=[(8.5, "Melengkung ke bawah")]),
    dict(start=10.0, end=14.0, kicker="Stand dia", title="4 kaki.", pills=[(12.45, "Lebih stabil")]),
    dict(start=14.0, end=16.9, kicker="Yang biasa", title="Tegang ke atas.", pills=[(14.9, "Itu saja")]),
    dict(start=16.9, end=20.35, kicker="Beli ni", title="Siap bagi.", pills=[(18.9, "Sangat banyak")]),
    dict(start=20.35, end=22.3, kicker="Satu pek", big=[(20.4, "20")], sub="lingkaran coil."),
    dict(start=22.3, end=24.8, kicker="Selain nyamuk", title="Serangga lain.",
         pills=[(23.4, "Cegah serangga terbang")]),
]
IMAGES = [  # screenshot listing dari owner (crop-listing.py)
    dict(src="work/ubatnyamuk/img/p1.jpg", start=4.75, end=6.4),    # pek + gegelung
    dict(src="work/ubatnyamuk/img/p2.jpg", start=12.4, end=14.0),   # tahan jatuh, pemegang
    dict(src="work/ubatnyamuk/img/p3.jpg", start=19.0, end=22.3),   # set lengkap, 20 keping
    dict(src="work/ubatnyamuk/img/p4.jpg", start=23.5, end=24.8),   # nyamuk, lalat, serangga terbang
]
CTA = dict(start=24.8, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 1.0 work/v1/cover.png --style 3 --title "Mosquito Coils." \
#   --kicker "Stand 4 kaki · Lebih stabil" --pills "20 coil satu pek,Melengkung ke bawah,Cegah serangga terbang" --pos bottom --y 760
