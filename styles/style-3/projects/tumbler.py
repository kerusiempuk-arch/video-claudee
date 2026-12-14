# Tumbler Tyeso / botol air (Drive 1rJO1Y48SCwF4QbaQGy0yG9Zotr_ooi14) — Style 3
# Cover: python3 -I tools/cover/make_cover.py work/tumbler/raw.mp4 1.1 work/tumbler/cover.png --style 3 --title "Tyeso." --kicker "Tumbler · 1500 ml" --pills "Tekan terus buka,Ada pemegang,Pelbagai warna" --pos bottom --y 1500
# Bina: python3 -I styles/style-3/build.py work/tumbler/raw.mp4 styles/style-3/projects/tumbler.py work/tumbler/hf

REMOVE = [
    (5.40, 6.10),    # "haa" sebelum "desain terbaru"
    (12.05, 14.88),  # "okey. haa, ni, apa," → terus "pemegang dia"
]
SRC_END = 28.95       # tamat selepas "...beg kuning"
TAIL = 0.1
POSITION = "bottom"   # kepala di atas frame (muka di jalur tajuk atas)

END = 21.46
HEADS = [
    dict(start=0.0, end=4.57, kicker="Tumbler · botol air", title="Tyeso.", pills=[(2.6, "Kapasiti besar")]),
    dict(start=4.57, end=9.86, kicker="Desain terbaru", title="Tekan, buka.",
         pills=[(5.52, "Tekan sekali"), (7.34, "Terus terbuka"), (8.89, "Terus minum")]),
    dict(start=9.86, end=13.48, kicker="Pemegang · warna", title="Menarik.",
         pills=[(9.86, "Ada pemegang"), (10.56, "Pelbagai warna"), (12.15, "Desain menarik")]),
    dict(start=13.48, end=16.56, kicker="Kapasiti", big=[(14.19, "1500 ml")], sub="sangat besar."),
    dict(start=16.56, end=18.79, kicker="Bekal kerja", title="Seharian.", pills=[(16.93, "Memang cukup")]),
]
IMAGES = [  # listing owner (crop-listing.py); 3 daripada 8 — yang sepadan dengan apa disebut
    dict(src="work/tumbler/img/p1.jpg", start=2.0, end=3.4),     # hero Tyeso — nama produk
    dict(src="work/tumbler/img/p6.jpg", start=10.56, end=11.96), # warna kelabu — "pelbagai warna"
    dict(src="work/tumbler/img/p5c.jpg", start=14.19, end=15.59),# lajur 1500ML sahaja dari carta saiz — "1500 ml"
]
CTA = dict(start=18.79, text="Beli di beg kuning")
