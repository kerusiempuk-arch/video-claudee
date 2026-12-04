# Fail plastik dokumen saiz A4 (owner sahkan A4; dalam video tersebut "F4") (Drive 1CLq8NynJc-_pcCH-wVmJe9cEpWxqfqts) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v3new/raw.mp4 styles/style-3/projects/fail.py work/v3new/hf
# Cover: python3 -I tools/cover/make_cover.py work/v3new/raw.mp4 14.0 work/v3new/cover.png --style 3 --title "Fail A4." --kicker "Waterproof · Ada butang" --pills "Pelbagai warna,Ada label nama,Sesuai anak sekolah" --pos bottom --y 760

REMOVE = [
    (3.95, 5.14),    # "Dia size F4" (owner: saiz sebenar A4)
    (11.62, 11.92),  # "okay"
    (18.32, 18.60),  # "okay"
    (23.38, 23.62),  # "okay"
    (35.30, 36.62),  # "yang bersize F4 ini" (saiz sebenar A4) → "Berminat dengan fail, dapatkan di beg kuning"
]
SRC_END = 37.9
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %), fail dipegang di pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 31.28
HEADS = [  # masa SELEPAS potong
    dict(start=0.0, end=3.56, kicker="Untuk", title="Anak sekolah.", pills=[(1.83, "Sangat sesuai")]),
    dict(start=3.56, end=5.2, kicker="Saiz", big=[(3.6, "A4")], sub="ada pelbagai warna."),
    dict(start=5.2, end=9.7, kicker="Pelbagai", title="Warna.",
         pills=[(5.52, "Hitam · Ungu"), (6.63, "Oren · Pink"), (8.26, "Biru · banyak lagi")]),
    dict(start=9.7, end=15.55, kicker="Sesuai untuk", title="Ke kelas.",
         pills=[(11.0, "Kelas tambahan"), (12.42, "Tuisyen"), (14.08, "Bawa ke sekolah")]),
    dict(start=15.55, end=20.0, kicker="Kena hujan", title="Waterproof.",
         pills=[(16.02, "Plastik"), (18.16, "Tak basah")]),
    dict(start=20.0, end=23.3, kicker="Ada butang", title="Senang tutup."),
    dict(start=23.3, end=27.9, kicker="Ada kertas", title="Untuk label.",
         pills=[(25.53, "Tulis nama"), (26.0, "Apa-apa pun boleh")]),
]
IMAGES = [  # screenshot listing dari owner (crop: scripts/crop-listing.py). Saiz A4 (owner sahkan; "F4" dalam suara dipotong).
    dict(src="work/v3new/img/p1.jpg", start=3.6, end=5.2),     # A4
    dict(src="work/v3new/img/p5.jpg", start=5.6, end=9.4),     # pelbagai warna
    dict(src="work/v3new/img/p7.jpg", start=20.3, end=23.2),   # butang
    dict(src="work/v3new/img/p8.jpg", start=23.4, end=25.9),   # kertas label (lepas tu footage label sebenar)
]
CTA = dict(start=27.9, text="Beli di beg kuning")
