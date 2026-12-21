# Mask muka / balaclava (Drive 1b7my23QW68C-MXmWa8KsJ3ZdVQ74ScLH) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/mask.py work/v1/hf

REMOVE = [
    (14.28, 14.74),  # "aa" selepas "kepala"
    (24.07, 24.74),  # "okay, aa"
    (29.03, 31.17),  # "untuk bahagian mata, okay" (owner: potong)
]
SRC_END = 35.40
TAIL = 0.3

# Kepala (produk dipakai di kepala) di 10–40 % frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 30.35
HEADS = [
    dict(start=0.0, end=5.31, kicker="Mask muka", title="Sangat selesa.",
         pills=[(1.92, "Jalan-jalan"), (3.06, "Elak panas")]),
    dict(start=5.31, end=10.44, kicker="Belakang kepala", title="Ada lubang."),
    dict(start=10.44, end=15.32, kicker="Udara", title="Lancar.", pills=[(13.24, "Senang · tak panas")]),
    dict(start=15.32, end=18.64, kicker="Bahagian mulut", title="Berlubang."),
    dict(start=18.64, end=22.39, kicker="Pernafasan", title="Lebih lancar.", pills=[(20.79, "Tak tersangkut")]),
    dict(start=22.39, end=26.38, kicker="Ada tali", title="Boleh laras.",
         pills=[(24.63, "Ketatkan · longgarkan")]),
    dict(start=26.38, end=27.81, kicker="Harga", title="Sangat berbaloi."),
]
IMAGES = []   # tiada gambar listing lagi
CTA = dict(start=27.81, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 3.2 work/v1/cover.png --style 3 --title "Mask Muka." \
#   --kicker "Sangat selesa · Elak panas" --pills "Ada lubang udara,Pernafasan lancar,Tali boleh laras" --pos bottom --y 960   # kepala di atas, teks di dada bawah mask
