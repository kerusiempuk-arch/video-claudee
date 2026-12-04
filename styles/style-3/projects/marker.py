# Acrylic marker pen 60 warna (Drive 12hTbcCIemfaPc6IiooR_p3biZzISAshk) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v12hT/raw.mp4 styles/style-3/projects/marker.py work/v12hT/hf

REMOVE = [
    (0.0, 0.80),     # "aa" di awal
    (7.05, 8.24),    # "aa ni"
    (9.78, 11.28),   # "okay, aa"
    (13.90, 14.60),  # "okey"
    (17.24, 18.12),  # "okey aa"
    (20.30, 20.72),  # "aa"
    (25.40, 26.36),  # "aa"
    (28.12, 28.70),  # "haa"
    (37.76, 38.50),  # "okey"
]
SRC_END = 50.30
TAIL = 0.1

# Kepala di atas frame (bahagian akhir) + demo mewarna di tengah-atas → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 37.60
HEADS = [  # masa SELEPAS potong
    dict(start=0.0, end=4.2, kicker="Ajar anak", title="Mewarna."),
    dict(start=4.2, end=6.5, kicker="Guna", title="Acrylic Marker."),
    dict(start=6.5, end=9.1, kicker="Satu set", big=[(7.85, "60")], sub="pelbagai warna."),
    dict(start=9.1, end=15.0, kicker="Kualiti warna", title="Sangat terang.",
         pills=[(12.85, "Lebih bersinar")]),
    dict(start=15.0, end=20.85, kicker="Yang special", title="Tak tembus.",
         pills=[(16.5, "Belakang kertas"), (18.9, "Kertas putih pun")]),
    dict(start=20.85, end=27.4, kicker="Marker lain", title="Tembus.",
         pills=[(22.8, "Akrilik marker lain"), (25.0, "Warna tembus ke belakang")]),
    dict(start=27.4, end=32.6, kicker="Pelbagai warna", title="Siap kes.",
         pills=[(27.85, "Pelbagai pilihan warna"), (31.15, "Kemas · tersusun")]),
]
IMAGES = [  # screenshot listing dari owner (crop-listing.py)
    dict(src="work/v12hT/img/p1.jpg", start=4.3, end=7.8),    # set 60 colour + kes
    dict(src="work/v12hT/img/p3.jpg", start=12.85, end=15.0), # warna kekal terang
    dict(src="work/v12hT/img/p2.jpg", start=15.1, end=16.6),  # no bleeding through paper (sebelum demo selak kertas)
]
CTA = dict(start=32.6, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v12hT/raw.mp4 43.0 work/v12hT/cover.png --style 3 --title "Acrylic Marker." \
#   --kicker "60 warna · Siap kes" --pills "Sangat terang,Tak tembus kertas,Kemas tersusun" --pos bottom --y 600
