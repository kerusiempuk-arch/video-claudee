# Lighter USB (elektrik) vs lighter gas (Drive 1WbtuUDI_vRffc9YyvUMZIK-fijueTIMn) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/lighter.py work/v1/hf

REMOVE = [
    (7.76, 8.34),    # "okay, aa"
    (12.88, 13.22),  # "okay"
    (15.18, 15.68),  # "okay"
    (18.22, 19.62),  # "okay, nak pakai" (ulangan → kekal "nak guna")
]
SRC_END = 34.0
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 27.82
HEADS = [
    dict(start=0.0, end=3.75, kicker="Design", title="Terbaru."),
    dict(start=3.75, end=7.0, kicker="Dua-dua ni", title="Lighter."),
    dict(start=7.0, end=12.3, kicker="Dua jenis", title="Gas · Elektrik.",
         pills=[(7.1, "Ini · gas"), (8.7, "Ini · elektrik"), (10.45, "Cas dia kat sini")]),
    dict(start=12.3, end=18.8, kicker="Orang panggil", title="Lighter USB.",
         pills=[(15.5, "Tolak ke belakang"), (17.4, "Terus menyala")]),
    dict(start=18.8, end=24.6, kicker="Lighter gas", title="Tak boleh pakai.",
         pills=[(19.6, "Habis gas"), (20.6, "Udara berangin"), (21.9, "Tangan basah")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py)
    dict(src="work/v1/img/p2.jpg", start=0.40, end=3.60),    # design terbaru: nipis, slim
    dict(src="work/v1/img/p5.jpg", start=10.45, end=12.25),  # "cas dia kat sini" → USB charging
    dict(src="work/v1/img/p1.jpg", start=12.45, end=15.35),  # nama produk: Lighter USB (kotak)
    dict(src="work/v1/img/p6.jpg", start=20.60, end=24.50),  # udara berangin → windproof
]
CTA = dict(start=24.6, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 0.9 work/v1/cover.png --style 3 --title "Lighter USB." \
#   --kicker "Elektrik · Cas USB" --pills "Design terbaru,Tolak terus menyala,Tahan angin" --pos bottom --y 760   # produk paras dada → teks tengah (owner)
