# Pelekat tikus (glue trap) — 10 keping satu harga (Drive 1iTLGIqf83KhEBv8TJaby5dIbmMVBHF2P) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/pelekat_tikus.py work/v1/hf

REMOVE = [
    (1.17, 1.73),    # "aa"
    (3.15, 3.46),    # "aa"
    (6.95, 7.80),    # "sepuluh" pertama (ulang)
    (10.00, 10.74),  # "okey, aa"
    (11.33, 13.50),  # "okey, aa" + "ini kita letak" (ayat tak habis)
    (15.20, 15.60),  # "aa"
    (21.47, 22.56),  # "seperti ini, aa" (ulang)
    (24.45, 25.35),  # "bawah" (gagap)
    (27.30, 28.75),  # "okey, aa"
    (29.43, 30.00),  # "okey"
]
SRC_END = 31.6
TAIL = 0.1

# Kepala di bahagian atas frame (y ~0–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 20.01
HEADS = [
    dict(start=0.0, end=2.62, kicker="Perangkap", title="Pelekat tikus.", pills=[(2.0, "Satu set")]),
    dict(start=2.62, end=6.0, kicker="Sekali beli", big=[(3.27, "2"), (3.85, "4"), (4.56, "6"), (4.96, "10")],
         sub="pieces · satu harga."),
    dict(start=6.0, end=7.8, kicker="Satu harga", title="Sangat murah."),
    dict(start=7.8, end=10.9, kicker="Cara guna", title="Buka.",
         pills=[(8.62, "Bahagian pelekat"), (9.52, "Bergetah di dalam")]),
    dict(start=10.9, end=14.6, kicker="Letak di", title="Laluan tikus.", pills=[(12.69, "Tempat dijangka")]),
    dict(start=14.6, end=17.55, kicker="Contohnya", title="Mana-mana.",
         pills=[(14.88, "Belakang rumah"), (15.72, "Bawah dapur"), (16.64, "Bawah almari")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p1.jpg", start=0.25, end=2.62),   # nama produk: pek pelekat tikus
    dict(src="work/v1/img/p2.jpg", start=4.96, end=6.6),    # "sepuluh pieces" -> 10PCS
    dict(src="work/v1/img/p3c.jpg", start=9.4, end=10.9),   # bahagian pelekat bergetah di dalam
    dict(src="work/v1/img/p4.jpg", start=14.66, end=17.55), # belakang rumah / dapur / almari -> lokasi
]
CTA = dict(start=17.55, text="Beli di beg kuning")   # mula pada "Sangat senang" supaya CTA >= 2 s
# Cover: (selepas final)
