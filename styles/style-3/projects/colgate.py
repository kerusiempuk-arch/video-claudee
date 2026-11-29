# Ubat gigi Colgate Harry Potter edisi terhad + berus gigi (Drive 1Y-zUfjlLuzYpl_n2egkhsnxgqoKoR8oa) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3/raw.mp4 styles/style-3/projects/colgate.py work/v3/hf

REMOVE = [
    (3.49, 4.00),    # "okay, aa"
    (7.50, 7.89),    # "aa"
    (8.88, 10.08),   # "biasa" pertama (ulang)
    (15.50, 15.75),  # "okay"
    (19.56, 19.77),  # "aa"
]
SRC_END = 27.4    # sebelum dia mula bergerak keluar (~27.5)
TAIL = 2.2

# Kepala di bahagian atas frame (y ~5–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 23.22
HEADS = [
    dict(start=0.0, end=3.36, kicker="Colgate", title="Harry Potter.", pills=[(2.26, "Edisi terhad")]),
    dict(start=3.36, end=6.40, kicker="Beli satu", title="Dapat berus.", pills=[(4.96, "Sekali dengan berus gigi")]),
    dict(start=6.40, end=10.23, kicker="Lain daripada lain", title="Bukan putih.", pills=[(7.44, "Biasa · warna putih")]),
    dict(start=10.23, end=12.30, kicker="Yang ni", title="Warna oren."),
    dict(start=12.30, end=16.12, kicker="Harga", title="Murah.",
         pills=[(12.69, "Sangat murah"), (14.54, "Selesa diguna")]),
    dict(start=16.12, end=20.48, kicker="Rasa dia", title="Peppermint.", pills=[(18.51, "Berminat?")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v3/img/p1.jpg", start=1.20, end=3.30),    # listing utama Harry Potter
    dict(src="work/v3/img/p3.jpg", start=8.00, end=10.20),   # ubat gigi warna oren
    dict(src="work/v3/img/p2.jpg", start=10.30, end=12.25),  # tiub + kotak
    dict(src="work/v3/img/p4.jpg", start=16.50, end=18.40),  # peppermint flavor
]
CTA = dict(start=20.48, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v3/raw.mp4 12.5 work/v3/cover.png --style 3 --title "Colgate Harry Potter." \
#   --kicker "Edisi terhad · Peppermint" --pills "Sekali dengan berus gigi,Warna oren,Harga murah" --pos bottom --y 1100
#   (y 1100: teks di bawah produk supaya tiub + berus nampak jelas)
