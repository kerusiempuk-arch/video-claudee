# Wire rope steel + cangkuk karabiner (Drive 1pFVzCATpBs_8SlfHm4X9XAOnchq-IF4M) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/wirerope.py work/v3new/hf

REMOVE = [
    (1.72, 2.74),    # "steel" ulangan + "aa"
    (5.95, 6.60),    # "jadi" pertama (ulangan)
    (9.85, 10.56),   # "okay, aa"
    (18.98, 21.05),  # "jadinya" pertama + "aa"
    (29.33, 29.56),  # "okay" lemah sebelum "ataupun"
]
SRC_END = 32.62      # selepas "…beg kuning ni"; dia mula jalan ~32.4
TAIL = 0.1

# Kepala di atas frame (y ~5–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 24.28
HEADS = [
    dict(start=0.0, end=1.87, kicker="Wire rope", title="Steel."),
    dict(start=1.87, end=4.5, kicker="Kedua hujung", title="Ada cangkuk.", pills=[(3.67, "Karabiner")]),
    dict(start=4.5, end=7.24, kicker="Senang", title="Terus sambung.", pills=[(5.87, "Tak payah simpul")]),
    dict(start=7.24, end=9.6, kicker="Ada", title="Pelbagai saiz."),
    dict(start=9.6, end=11.06, kicker="Yang ni", big=[(10.08, "15 m")], sub="panjang dia."),
    dict(start=11.06, end=16.48, kicker="Dawai dia", title="Tak berkarat.",
         pills=[(13.27, "Luar salut plastik"), (15.18, "Lagi tahan")]),
    dict(start=16.48, end=20.85, kicker="Sesuai untuk", title="Banyak guna.",
         pills=[(16.97, "Tali ampaian"), (18.37, "Tali khemah")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py); 8/9 (mangga + barongsai) tak dipakai
    dict(src="work/v3new/img/p1.jpg", start=0.20, end=1.85),    # "steel wire rope" — nama produk
    dict(src="work/v3new/img/p2.jpg", start=3.67, end=5.85),    # cangkuk karabiner kedua hujung
    dict(src="work/v3new/img/p4.jpg", start=7.75, end=9.55),    # "enough long" — kepanjangan
    dict(src="work/v3new/img/p5.jpg", start=11.20, end=13.15),  # rust-resistant — tak berkarat
    dict(src="work/v3new/img/p6.jpg", start=13.30, end=15.90),  # wrapped in PVC — salut plastik
    dict(src="work/v3new/img/p7.jpg", start=16.97, end=20.75),  # application: clothesline — ampaian
]
CTA = dict(start=20.85, text="Beli di beg kuning")   # mula pada "ataupun nak buat ikat apa-apa" (CTA pada "klik beg kuning" < 2 s)
