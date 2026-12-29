# Seluar trek sekolah (Drive 17VNLMFrm4NHcdZ6xvWEHVT-hXNy0e9Ft) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/seluar_trek_sekolah.py work/v1/hf

REMOVE = [
    (0.00, 0.40),    # senyap sebelum "Seluar trek"
    (6.60, 7.46),    # "okey, aa" selepas "sekolah"
    (19.50, 22.05),  # "okey, aa" selepas "poket juga"
]
SRC_END = 30.25      # terus selepas "beg kuning ni"
TAIL = 0.1

# Kepala di atas frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"
END = 24.13
HEADS = [
    dict(start=0.0, end=2.98, kicker="Baru dapat", title="Seluar trek."),
    dict(start=2.98, end=6.20, kicker="Untuk anak", title="Pakai sekolah."),
    dict(start=6.20, end=9.42, kicker="Rasa dia", title="Sangat selesa.", pills=[(7.98, "Kain tebal")]),
    dict(start=9.42, end=12.00, kicker="Poket belakang", title="Siap ada zip."),
    dict(start=12.00, end=14.50, kicker="Letak duit", title="Tak jatuh."),
    dict(start=14.50, end=17.30, kicker="Poket dia", title="Dua belah.",
         pills=[(14.80, "Kanan"), (15.80, "Kiri")]),
    dict(start=17.30, end=19.42, kicker="Material dia", title="Sangat bagus."),
    dict(start=19.42, end=21.46, kicker="Siap ada tali", title="Pelbagai saiz."),
]
IMAGES = [  # listing owner, disimpan dalam assets/products/seluar_trek_sekolah/
    dict(src="assets/products/seluar_trek_sekolah/crop/hitam.jpg", start=4.30, end=5.70),               # "untuk dia pakai … sekolah"
    dict(src="assets/products/seluar_trek_sekolah/listing/4_poket_zip_belakang.jpg", start=10.60, end=12.00),  # "siap ada zip"
    dict(src="assets/products/seluar_trek_sekolah/listing/5_poket_tepi.jpg", start=15.90, end=17.30),   # "belah kiri pun ada poket juga"
    dict(src="assets/products/seluar_trek_sekolah/crop/dua_saiz.jpg", start=20.06, end=21.46),          # "pelbagai saiz"
]
CTA = dict(start=21.46, text="Beli di beg kuning")
# Cover: raw t 29.0 dicerahkan (curves 0.12→0.2, 0.5→0.6) → tools/cover/make_cover.py … --style 3 --title "Seluar Trek." \
#   --kicker "Pakai sekolah · Kain tebal" --pills "Poket zip,Ada tali,Pelbagai saiz" --pos bottom --y 1540
