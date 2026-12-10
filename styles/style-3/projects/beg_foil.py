# Beg Simpan Makanan (foil) (Drive 1B696Jau8cq7XCH4c6_8fOWKpHcWPGpPr) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/beg_foil.py work/v1/hf

REMOVE = [
    (0.00, 0.70),    # "aaa" di awal
    (12.05, 13.45),  # "aa" sebelum "macam-macam"
]
SRC_END = 23.05      # tamat terus selepas "tekan link di bawah"
TAIL = 0.1

# Kepala di atas frame (y ~10–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 18.91
HEADS = [
    dict(start=0.0, end=5.76, kicker="Simpan sayur", title="Setiap bag.",
         pills=[(0.74, "Setiap jenis sayur"), (3.56, "Kekal segar lagi lama")]),
    dict(start=5.76, end=10.42, kicker="Lauk-pauk", title="Pun boleh.",
         pills=[(7.48, "Ayam"), (8.37, "Ikan"), (9.31, "Udang")]),
    dict(start=10.42, end=14.44, kicker="Boleh letak", title="Macam-macam.",
         pills=[(12.65, "Asingkan · bag berlainan")]),
    dict(start=14.44, end=16.27, kicker="Makanan", title="Lebih selamat."),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); kad pendek, tak bertindih
    dict(src="work/v1/img/p1.jpg", start=1.9, end=3.3),    # 1/9 Reusable Food Storage Bags — "setiap bag"
    dict(src="work/v1/img/p4.jpg", start=4.3, end=5.7),    # 4/9 lobak before/after — "kekal segar lagi lama"
    dict(src="work/v1/img/p9.jpg", start=12.65, end=14.05),  # 9/9 beg tersusun dalam peti — "asingkan · bag berlainan"
]
CTA = dict(start=16.27, text="Beli di beg kuning")   # mula pada "sayur lebih segar" supaya CTA >= 2 s (owner: kekalkan teks)
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 21.9 work/v1/cover.png --style 3 --title "Beg Makanan." \
#   --kicker "Simpan · Kekal segar" --pills "Sayur,Ayam · Ikan · Udang,Asingkan ikut bag" --pos bottom --y 760
#   ("Beg Simpan Makanan." terlalu lebar → dipendekkan, "Simpan" ke kicker)
