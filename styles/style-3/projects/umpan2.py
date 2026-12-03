# Umpan tikus #2 (Drive 1rOZsdNwosqNNw63_RHbCBeAvEwZA0XPn) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/umpan2.py work/v1/hf

REMOVE = [
    (0.85, 1.29),    # "okay"
    (1.96, 2.42),    # "aa"
    (4.50, 4.96),    # "aa"
    (6.30, 7.10),    # "okay, aa"
    (9.60, 10.24),   # "okay"
    (12.22, 12.58),  # "aa"
    (13.40, 13.90),  # "okay"
]
SRC_END = 23.40     # tamat terus selepas "dapatkan di beg kuning ni"
TAIL = 0.1

# Kepala di atas frame (y ~10–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 18.10
HEADS = [
    dict(start=0.0, end=1.52, kicker="Ini dia", title="Umpan tikus."),
    dict(start=1.52, end=4.30, kicker="Cara guna", title="Letak je.",
         pills=[(2.40, "Bentuk macam biji beras")]),
    dict(start=4.30, end=6.52, kicker="Tikus akan", title="Makan umpan."),
    dict(start=6.52, end=10.00, kicker="Lepas makan", title="Kehausan.",
         pills=[(7.60, "Cari air"), (8.92, "Jadi kering")]),
    dict(start=10.00, end=12.60, kicker="Jangan risau", title="Tak berbau.",
         pills=[(11.00, "Tak busuk dalam rumah")]),
    dict(start=12.60, end=14.20, kicker="Tikus akan", title="Keluar rumah.",
         pills=[(12.80, "Cari air kat luar")]),
]
IMAGES = []   # tiada gambar produk diberi
CTA = dict(start=14.20, text="Beli di beg kuning")   # "berminat dengan umpan tikus ni, dapatkan di beg kuning ni"
