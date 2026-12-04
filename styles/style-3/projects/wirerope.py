# Wire rope steel + cangkuk karabiner (Drive 1pFVzCATpBs_8SlfHm4X9XAOnchq-IF4M) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/wirerope.py work/v3new/hf

REMOVE = [
    (5.95, 6.60),    # "jadi" pertama (ulangan)
    (9.85, 10.56),   # "okay, aa"
    (18.98, 21.05),  # "jadinya" pertama + "aa"
    (29.33, 29.56),  # "okay" lemah sebelum "ataupun"
]
SRC_END = 32.62      # selepas "…beg kuning ni"; dia mula jalan ~32.4
TAIL = 0.1

# Kepala di atas frame (y ~5–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 25.30
HEADS = [
    dict(start=0.00, end=2.15, kicker="Wire rope", title="Stainless steel."),
    dict(start=2.15, end=5.52, kicker="Kedua hujung", title="Ada cangkuk.", pills=[(4.69, "Karabiner")]),
    dict(start=5.52, end=8.26, kicker="Senang", title="Terus sambung.", pills=[(6.89, "Tak payah simpul")]),
    dict(start=8.26, end=10.62, kicker="Ada", title="Pelbagai saiz."),
    dict(start=10.62, end=12.08, kicker="Yang ni", big=[(11.10, "15 m")], sub="panjang dia."),
    dict(start=12.08, end=17.50, kicker="Dawai dia", title="Tak berkarat.",
         pills=[(14.29, "Luar salut plastik"), (16.20, "Lagi tahan")]),
    dict(start=17.50, end=21.87, kicker="Sesuai untuk", title="Banyak guna.",
         pills=[(17.99, "Tali ampaian"), (19.39, "Tali khemah")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py); 8/9 (mangga + barongsai) tak dipakai
    dict(src="work/v3new/img/p1.jpg", start=0.20, end=2.10),    # "steel wire rope" — nama produk
    dict(src="work/v3new/img/p2.jpg", start=4.69, end=6.87),    # cangkuk karabiner kedua hujung
    dict(src="work/v3new/img/p4.jpg", start=8.77, end=10.57),    # "enough long" — kepanjangan
    dict(src="work/v3new/img/p5.jpg", start=12.22, end=14.17),  # rust-resistant — tak berkarat
    dict(src="work/v3new/img/p6.jpg", start=14.32, end=16.92),  # wrapped in PVC — salut plastik
    dict(src="work/v3new/img/p7.jpg", start=17.99, end=21.77),  # application: clothesline — ampaian
]
CTA = dict(start=21.87, text="Beli di beg kuning")   # mula pada "ataupun nak buat ikat apa-apa" (CTA pada "klik beg kuning" < 2 s)
# Cover: python3 -I tools/cover/make_cover.py work/v3new/raw.mp4 14.3 work/v3new/cover.png --style 3 --title "Wire Rope." \
#   --kicker "Stainless steel · Tak berkarat" --pills "Cangkuk karabiner,Salut plastik,Panjang 15 m" --pos bottom --y 600   # produk di paras perut
