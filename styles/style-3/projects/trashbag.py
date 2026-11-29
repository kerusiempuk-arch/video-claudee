# Beg sampah bertali / trash bag (Drive 1QNXIji44Yx6l9JW5_izotxNqtfzreOgC) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/trashbag.py work/v1/hf

REMOVE = [
    (0.0, 0.52),     # "Aa"
    (2.84, 3.34),    # "okay"
    (8.86, 9.57),    # "okay. Aa"
    (12.62, 13.86),  # "okay. Aa"
    (21.25, 22.86),  # "Okay. Aa"
    (24.40, 27.05),  # "Tak payah nak ikat." (ulangan pertama)
    (31.45, 32.15),  # "Okay"
    (35.68, 36.88),  # "okay. Hah"
]
SRC_END = 41.45   # dia mula pusing ~41.1 — potong lepas "beg kuning"
TAIL = 0.6

# Kepala di bahagian atas frame (y ~5–25 %), beg di paras pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 29.70
HEADS = [
    dict(start=0.0, end=4.24, kicker="Beg sampah", title="Trash bag.", pills=[(3.07, "Beli satu pek")]),
    dict(start=4.24, end=8.79, kicker="Dalam satu pek", big=[(7.67, "4")], sub="gulung beg sampah."),
    dict(start=8.79, end=10.69, kicker="Dah buka satu", title="Sangat mudah."),
    dict(start=10.69, end=14.80, kicker="Plastik dia", title="Tebal.",
         pills=[(11.8, "Susah nak koyak"), (13.2, "Susah nak bocor")]),
    dict(start=14.80, end=17.76, kicker="Istimewa lagi", title="Ada tali."),
    dict(start=17.76, end=21.08, kicker="Isi sampah", title="Tak payah ikat.",
         pills=[(19.84, "Tak payah simpul")]),
    dict(start=21.08, end=25.28, kicker="Just", title="Tarik tali.", pills=[(23.18, "Tutup sendiri")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p3.jpg", start=0.90, end=3.00),    # gulung + beg bertali
    dict(src="work/v1/img/p1.jpg", start=10.80, end=12.60),  # tebal
    dict(src="work/v1/img/p4.jpg", start=12.70, end=14.60),  # tahan tarik — susah koyak/bocor
]
CTA = dict(start=25.28, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 1.8 work/v1/cover.png --style 3 --title "Beg Sampah." \
#   --kicker "Bertali · Tebal" --pills "4 gulung,Susah koyak,Tak payah ikat" --pos bottom --y 600   # pek dipegang paras pinggang
