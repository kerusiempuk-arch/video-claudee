# Pengupas kulit buah (Drive 1DPCiii4f3CK1U7E4bioCR-X4NLh-rsJC) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/pengupas.py work/v1/hf

REMOVE = [
    (0.00, 0.47),    # "Nah,"
    (7.80, 8.20),    # "Nah,"
    (14.00, 14.24),  # "Nah,"
]
SRC_END = 25.55
TAIL = 0.3            # CTA >= 2 s

# Kepala di bahagian atas frame (y ~0–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 20.04
HEADS = [
    dict(start=0.0, end=3.65, kicker="Kupas kulit", title="Apa-apa buah.", pills=[(1.24, "Epal")]),
    dict(start=3.65, end=5.88, kicker="Guna ini", title="Sangat senang."),
    dict(start=5.88, end=9.48, kicker="Potongan", title="Lebih sekata.", pills=[(6.11, "Lagi memudahkan")]),
    dict(start=9.48, end=12.6, kicker="Pisau", title="Sangat tajam.", pills=[(10.88, "Dua belah boleh")]),  # listing 6/9: peeler + shredder side
    dict(start=12.6, end=16.84, kicker="Pemegang", title="Selesa dipegang.", pills=[(15.28, "Harga berbaloi")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p1.jpg", start=2.6, end=4.0),     # "apa-apa buah" → Stainless Steel Peeler (potato · carrot · fruit)
    dict(src="work/v1/img/p6.jpg", start=10.95, end=12.35), # "dua-dua belah pun boleh" → Two Functions (peeler + shredder side)
    dict(src="work/v1/img/p4.jpg", start=14.2, end=15.6),   # "selesa dipegang" → Comfort Grip
]
CTA = dict(start=16.84, text="Beli di beg kuning")   # "Berminat dengan pengupas kulit buah ni, klik beg kuning ni"
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 23.9 work/v1/cover.png --style 3 --title "Pengupas." \
#   --kicker "Kulit buah · Dua fungsi" --pills "Sangat tajam,Potongan sekata,Selesa dipegang" --pos bottom --y 700
#   (kepala di atas, pengupas di dada kanan → teks tepat bawah muka; tajuk pendek supaya produk tak tertutup)
