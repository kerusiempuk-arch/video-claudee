# Atap nipah hiasan (Drive 1Sli2sVSO95q24MDSlkO4QkwImaJsDZ8W) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/atapnipah.py work/v1/hf

REMOVE = [
    (0.0, 0.40),     # "Aa,"
    (8.95, 9.90),    # "tiga m-" (ayat tak habis, diulang "panjang dia tiga meter")
    (13.60, 14.12),  # "Okey, aa"
    (18.05, 18.69),  # "Okey, aa"
]
SRC_END = 22.0
TAIL = 0.1

# Kepala di bahagian atas frame (y ~15–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 17.74
HEADS = [
    dict(start=0.0, end=3.6, kicker="Atap nipah", title="Sangat cantik.", pills=[(2.1, "Plastik")]),
    dict(start=3.6, end=6.95, kicker="Tahan lasak", title="Tahan cuaca.",
         pills=[(4.04, "Tahan panas"), (4.84, "Tahan hujan"), (5.49, "Susah nak reput")]),
    dict(start=6.95, end=8.40, kicker="Saiz dia", title="Sangat panjang."),
    dict(start=8.40, end=9.60, kicker="Panjang dia", big=[(8.47, "3 m")], sub="panjang."),
    dict(start=9.60, end=11.08, kicker="Lebar dia", big=[(10.08, "0.5 m")], sub="lebar."),   # owner sahkan 0.5 m
    dict(start=11.08, end=14.40, kicker="Sesuai untuk", title="Hiasan.",
         pills=[(11.52, "Hiasan cantik"), (12.92, "Dekorasi")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py) — padan dengan apa yang disebut; pendek supaya footage tak tertutup lama
    dict(src="work/v1/img/p1.jpg", start=2.0, end=3.35),    # produk — selepas "atap nipah ini sangat cantik" (buka dgn footage)
    dict(src="work/v1/img/p7.jpg", start=4.3, end=5.7),     # Heat resistance / Waterproof — "tahan panas, tahan hujan"
    dict(src="work/v1/img/p8.jpg", start=11.52, end=12.92), # kedai berhias — "nak buat hiasan"
]   # tak guna: p6 (tak mudah reput, kad berturut terlalu panjang), p5 (dekorasi), p2/p3/p4, 9/9 (cara pasang)
CTA = dict(start=14.40, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 20.9 work/v1/cover.png --style 3 --title "Atap Nipah." \
#   --kicker "Tahan panas · Tahan hujan" --pills "Panjang 3 meter,Susah nak reput,Sesuai untuk hiasan" --pos bottom --y 1240   # teks di bawah atap (atap paras pinggang penuh frame)
