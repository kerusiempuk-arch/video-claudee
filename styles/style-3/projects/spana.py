# Set spana kombinasi 14 pcs (Drive 1S1JVrfBl0juO1Sg5vxUfyhKPVtojnmtc) — Style 3
# Plat motosikal latar (DFM…) dikaburkan dulu → work/v1/blur.mp4 (kunci-bingkai + jejak templat), guna sebagai RAW.
# Bina: python3 -I styles/style-3/build.py work/v1/blur.mp4 styles/style-3/projects/spana.py work/v1/hf

REMOVE = [
    (0.0, 0.55),     # "Haa"
    (10.18, 10.92),  # "okey?"
    (21.45, 23.28),  # "Harga memang sangat…" (ulangan pertama)
]
SRC_END = 26.95   # tamat terus selepas "klik beg kuning" (owner: potong "dekat situ")
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 20.05
HEADS = [
    dict(start=0.0, end=4.1, kicker="Tengok ni", title="Set spana.", pills=[(2.35, "Combination wrench set")]),
    dict(start=4.1, end=5.5, kicker="Satu set", big=[(4.22, "14 pcs")], sub="semua lengkap."),
    dict(start=5.5, end=7.7, kicker="Saiz · dari", big=[(5.56, "8mm"), (6.92, "24mm")], sub="banyak saiz dalam satu set."),
    dict(start=7.7, end=10.05, kicker="Spana dia", title="Tak berkarat.", pills=[(8.93, "Banyak saiz")]),
    dict(start=10.05, end=11.45, kicker="Senang", title="Buat kerja."),
    dict(start=11.45, end=14.0, kicker="Siap ada", title="Beg sendiri.", pills=[(12.2, "Beg dia macam ni")]),
    dict(start=14.0, end=16.6, kicker="Barang", title="Tersusun.", pills=[(16.05, "Lebih kemas")]),
    dict(start=16.6, end=17.9, kicker="Harga", title="Berbaloi."),   # pil dibuang supaya CTA >= 2 s
]
IMAGES = [  # screenshot listing owner (crop-listing.py)
    dict(src="work/v1/img/p1.jpg", start=1.0, end=4.1),    # Combination wrench set · 8-24MM 14PCS — "Set spana."
    dict(src="work/v1/img/p5.jpg", start=8.4, end=10.05),  # Detail display (salutan hitam) — "Tak berkarat."
    dict(src="work/v1/img/p4.jpg", start=10.05, end=11.45),# Multiple scenarios — "Senang buat kerja."
]
CTA = dict(start=17.9, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/blur.mp4 20.9 work/v1/cover.png --style 3 --title "Set Spana." \
#   --kicker "14 pcs · 8–24mm" --pills "Tak berkarat,Siap dengan beg,Senang buat kerja" --pos bottom --y 470   # teks atas dada, beg penuh nampak
