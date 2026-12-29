# Jaring tingkap / jaring nyamuk (Drive 1gJn7sTeqG87sPvyBSyrF8v2_vC4wJbC3) — Style 3 — produk sama: jaring_tingkap.py dalam Style 1 & Style 2
# Bina: python3 -I styles/style-3/build.py work/jaring/raw.mp4 styles/style-3/projects/jaring_tingkap.py work/jaring/hf

REMOVE = [
    (0.0, 0.36),     # senyap sebelum "Jaring"
    (6.22, 6.80),    # "okay" selepas "sangat sesuai"
    (10.28, 11.10),  # "okay" selepas "lembut saja"
    (18.86, 19.50),  # "okay" selepas "masuk rumah"
]
SRC_END = 24.15
TAIL = 0.1
POSITION = "bottom"   # muka di y ~7–30 % → tajuk di bawah

END = 20.47
HEADS = [
    dict(start=0.0, end=2.31, kicker="Jaring nyamuk · atau", title="Jaring tingkap."),
    dict(start=2.31, end=5.56, kicker="Nak buat", title="DIY sendiri.", pills=[(3.73, "Kat rumah")]),
    dict(start=5.56, end=9.00, kicker="Dia sangat", title="Kuat.", pills=[(6.71, "Susah nak koyak"), (7.60, "Lembut")]),
    dict(start=9.00, end=12.18, kicker="Tingkap rumah", title="Ada ruang udara."),
    dict(start=12.18, end=16.18, kicker="Pakai ini", title="Tak masuk rumah.", pills=[(12.68, "Serangga"), (13.25, "Nyamuk")]),
    dict(start=16.18, end=17.56, kicker="Harga", title="Sangat murah."),
]
IMAGES = [  # listing owner; kad ~1.4 s
    dict(src="assets/products/jaring_tingkap/crop/gunting.jpg", start=2.95, end=4.35),            # 2/7 pada "DIY sendiri"
    dict(src="assets/products/jaring_tingkap/crop/nyamuk_tak_masuk.jpg", start=13.2, end=14.6),   # 4/7 pada "serangga, nyamuk"
]
CTA = dict(start=17.56, text="Beli di beg kuning")   # pada "berminat" → 2.9 s
# Cover: python3 -I tools/cover/make_cover.py work/jaring/raw.mp4 1.8 work/jaring/cover.png --style 3 --title "Jaring Tingkap." \
#   --kicker "Kuat · Susah koyak" --pills "DIY sendiri,Lembut,Nyamuk tak masuk" --pos bottom --y 1330
