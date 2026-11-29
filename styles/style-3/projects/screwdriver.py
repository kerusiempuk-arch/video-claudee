# Set Big Screwdriver Magnet (Drive 1vTrAnKoYkxdKvUR3DDqq-rK3KTmQU-b4) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/screwdriver.py work/v3new/hf

REMOVE = [
    (2.27, 3.42),    # "okay" + "haa"
    (4.65, 5.52),    # "okay" + "haa"
    (8.25, 9.82),    # "okay" + "haa" + "nak" pertama
    (14.47, 15.85),  # "okay" + "haa"
    (21.45, 22.44),  # "okay" + "haa"
    (22.84, 23.50),  # "aa" (sebelum "kepala")
    (16.74, 17.97),  # "aa" (sebelum "ini untuk")
    (24.06, 25.17),  # "okay" + "haa"
    (26.86, 27.87),  # "okay" + "haa"
    (32.22, 33.16),  # "okay" + "haa"
]
SRC_END = 44.4
TAIL = 1.9

# Kepala di bahagian atas frame (y ~5–25 %), produk di meja (bawah) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 30.07
HEADS = [
    dict(start=0.0, end=2.1, kicker="Set Big", title="Screwdriver Magnet."),
    dict(start=2.1, end=6.35, kicker="Dalam satu set", big=[(3.65, "10")], sub="pisau semua sekali."),
    dict(start=6.35, end=9.75, kicker="Sangat sesuai", title="Nak drill.",
         pills=[(7.3, "Plate besi"), (8.25, "Zink")]),
    dict(start=9.75, end=16.06, kicker="Mata dia", title="Magnet.",
         pills=[(11.35, "Kepala bunga · Philips"), (14.3, "Semua kepala magnet")]),
    dict(start=16.06, end=19.86, kicker="Tempat sempit", title="Skru tak jatuh.",
         pills=[(18.2, "Senang nak skru")]),
    dict(start=19.86, end=24.61, kicker="Ada bekas", title="Lagi kemas.",
         pills=[(22.11, "Senang simpan"), (23.66, "Lagi tersusun")]),
]
IMAGES = []   # tiada gambar produk diberi (tanya owner)
CTA = dict(start=24.61, text="Beli di beg kuning")
