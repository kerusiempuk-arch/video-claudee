# Fail plastik dokumen saiz A4 (owner sahkan A4; dalam video tersebut "F4") (Drive 1CLq8NynJc-_pcCH-wVmJe9cEpWxqfqts) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/fail.py work/v3new/hf

REMOVE = [
    (11.62, 11.92),  # "okay"
    (18.32, 18.60),  # "okay"
    (23.38, 23.62),  # "okay"
]
SRC_END = 37.9
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %), fail dipegang di pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 33.64
HEADS = [  # masa SELEPAS potong
    dict(start=0.0, end=3.56, kicker="Untuk", title="Anak sekolah.", pills=[(1.85, "Sangat sesuai")]),
    dict(start=3.56, end=6.2, kicker="Saiz", big=[(4.13, "A4")], sub="ada pelbagai warna."),
    dict(start=6.2, end=10.7, kicker="Pelbagai", title="Warna.",
         pills=[(6.65, "Hitam · Ungu"), (7.84, "Oren · Pink"), (9.36, "Biru · banyak lagi")]),
    dict(start=10.7, end=16.6, kicker="Sesuai untuk", title="Ke kelas.",
         pills=[(12.12, "Kelas tambahan"), (13.55, "Tuisyen"), (15.08, "Bawa ke sekolah")]),
    dict(start=16.6, end=21.4, kicker="Kena hujan", title="Waterproof.",
         pills=[(17.08, "Plastik"), (19.2, "Tak basah")]),
    dict(start=21.4, end=24.4, kicker="Ada butang", title="Senang tutup."),
    dict(start=24.4, end=29.9, kicker="Ada kertas", title="Untuk label.",
         pills=[(26.76, "Tulis nama"), (27.96, "Apa-apa pun boleh")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py). Saiz A4 (owner sahkan).
    dict(src="work/v3new/img/p1.jpg", start=3.7, end=6.2),     # A4
    dict(src="work/v3new/img/p5.jpg", start=6.6, end=10.4),    # pelbagai warna
    dict(src="work/v3new/img/p7.jpg", start=21.6, end=24.3),   # butang
    dict(src="work/v3new/img/p8.jpg", start=24.5, end=27.0),   # kertas label (lepas tu footage label sebenar)
]
CTA = dict(start=29.9, text="Beli di beg kuning")
