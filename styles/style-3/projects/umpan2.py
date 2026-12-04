# Umpan tikus #2 (Drive 1rOZsdNwosqNNw63_RHbCBeAvEwZA0XPn) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/umpan2.py work/v1/hf

REMOVE = [
    # (0.85, 1.29) bukan "okay" — hujung "tikus" (owner: jangan potong)
    (1.96, 2.64),    # "aa"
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

END = 18.32
HEADS = [
    dict(start=0.0, end=1.96, kicker="Ini dia", title="Umpan tikus."),
    dict(start=1.96, end=4.52, kicker="Cara guna", title="Letak je.",
         pills=[(2.62, "Bentuk macam biji beras")]),
    dict(start=4.52, end=6.74, kicker="Tikus akan", title="Makan umpan."),
    dict(start=6.74, end=10.22, kicker="Lepas makan", title="Kehausan.",
         pills=[(7.82, "Cari air"), (9.14, "Jadi kering")]),
    dict(start=10.22, end=12.82, kicker="Jangan risau", title="Tak berbau.",
         pills=[(11.22, "Tak busuk dalam rumah")]),
    dict(start=12.82, end=14.42, kicker="Tikus akan", title="Keluar rumah.",
         pills=[(13.02, "Cari air kat luar")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py)
    dict(src="work/v1/img/p1c.jpg", start=9.14, end=12.82),  # p1 dipotong (buang "Beli 1, Kami Beri 2" — owner); "Tikus mati kering, tiada bau" — masa "jadi kering" + "tak berbau"
    dict(src="work/v1/img/p2.jpg", start=12.82, end=14.42),  # "Drinking water outside" — masa "cari air kat luar"
]
CTA = dict(start=14.42, text="Beli di beg kuning")   # "berminat dengan umpan tikus ni, dapatkan di beg kuning ni"
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 19.7 work/v1/cover.png --style 3 --title "Umpan Tikus." \
#   --kicker "Mati kering · Tak berbau" --pills "Macam biji beras,Letak je,Cari air kat luar" --pos bottom --y 760
