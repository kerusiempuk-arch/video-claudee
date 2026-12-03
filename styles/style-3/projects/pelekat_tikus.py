# Pelekat tikus (glue trap) — 10 keping satu harga (Drive 1iTLGIqf83KhEBv8TJaby5dIbmMVBHF2P) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/pelekat_tikus.py work/v1/hf

REMOVE = [
    (1.34, 1.73),    # "aa" (selepas bunyi "s" tikus)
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

END = 20.18
HEADS = [
    dict(start=0.0, end=2.79, kicker="Perangkap", title="Pelekat tikus.", pills=[(2.17, "Satu set")]),
    dict(start=2.79, end=6.17, kicker="Sekali beli", big=[(3.44, "2"), (4.02, "4"), (4.73, "6"), (5.13, "10")],
         sub="pieces · satu harga."),
    dict(start=6.17, end=7.97, kicker="Satu harga", title="Sangat murah."),
    dict(start=7.97, end=11.07, kicker="Cara guna", title="Buka.",
         pills=[(8.79, "Bahagian pelekat"), (9.69, "Bergetah di dalam")]),
    dict(start=11.07, end=14.77, kicker="Letak di", title="Laluan tikus.", pills=[(12.86, "Tempat dijangka")]),
    dict(start=14.77, end=17.72, kicker="Contohnya", title="Mana-mana.",
         pills=[(15.05, "Belakang rumah"), (15.89, "Bawah dapur"), (16.81, "Bawah almari")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p1.jpg", start=0.25, end=2.79),   # nama produk: pek pelekat tikus
    dict(src="work/v1/img/p2.jpg", start=5.13, end=6.77),    # "sepuluh pieces" -> 10PCS
    dict(src="work/v1/img/p3c.jpg", start=9.57, end=11.07),   # bahagian pelekat bergetah di dalam
    dict(src="work/v1/img/p4.jpg", start=14.83, end=17.72), # belakang rumah / dapur / almari -> lokasi
]
CTA = dict(start=17.72, text="Beli di beg kuning")   # mula pada "Sangat senang" supaya CTA >= 2 s
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 26.6 work/v1/cover.png --style 3 --title "Pelekat Tikus." \
#   --kicker "10 pieces · Satu harga" --pills "Bergetah,Letak di laluan tikus,Sangat senang" --pos bottom --y 600   # produk rendah (paras pinggang)
