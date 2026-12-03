# Plastic Restore (pemulih plastik hitam kereta) (Drive 1loW9khMyaXIBKnBGJFwaBsw5lwpfmcFt) — Style 3
# Bina: python3 -I styles/style-3/build.py work/s3new/raw.mp4 styles/style-3/projects/plastik.py work/s3new/hf

REMOVE = [
    (0.0, 0.31),     # "Aa"
    (1.57, 2.47),    # "aku, okay"
    (2.71, 4.72),    # "belum nak buat live ni" (ulang → simpan "ini belum buat lagi")
    (5.80, 6.16),    # "Aa"
    (6.90, 7.83),    # "aku nak buat" (ulang → "sekarang aku pakai")
    (12.47, 13.79),  # "okay. Aa"
    (15.02, 15.49),  # "aa"
    (18.50, 18.84),  # "Aa"
    (19.10, 19.53),  # "dah," gagap
    (21.30, 21.60),  # "Aa"
    (26.15, 27.06),  # "okay. Aa"
    (29.23, 30.08),  # "okay. Aa"
]
SRC_END = 40.2
TAIL = 0.1

# Kepala di bahagian atas frame bila bercakap → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 26.79
HEADS = [
    dict(start=0.0, end=2.2, kicker="Sebelum", title="Belum buat."),
    dict(start=2.2, end=6.6, kicker="Sekarang pakai", title="Plastik Restore.",
         pills=[(5.32, "Tengok perbezaan")]),
    dict(start=6.6, end=9.28, kicker="Hasilnya", title="Berkilat.", pills=[(8.03, "Seperti baru")]),
    dict(start=9.28, end=14.8, kicker="Sebelum · selepas", title="Jelas beza.",
         pills=[(9.28, "Ini dah buat"), (10.23, "Ini belum")]),
    dict(start=14.8, end=17.17, kicker="Beli sekali", title="Dapat span.", pills=[(16.40, "Span dibagi")]),
    dict(start=17.17, end=23.6, kicker="Senang guna", title="Tangan bersih.",
         pills=[(17.59, "Tak kotor"), (18.16, "Senang nak buat"), (19.08, "Lelaki · perempuan"),
                (22.25, "Tak perlu mahir")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); 5/9 berminyak, 7/9 cuaca, 8/9 motosikal, 9/9 harga US$ — tak disebut, tak guna
    dict(src="work/s3new/img/p_formula.jpg", start=3.0, end=5.3),   # "pakai plastik restore ni" — pemulih plastik hitam
    dict(src="work/s3new/img/p_hasil.jpg", start=11.6, end=14.8),   # "perbezaan sangat jelas" — sebelum/selepas
    dict(src="work/s3new/img/p_span.jpg", start=15.0, end=17.4),    # "sekali dengan span dibagi"
    dict(src="work/s3new/img/p_mudah.jpg", start=18.16, end=20.9),  # "senang nak buat" — mudah digunakan
]
CTA = dict(start=23.6, text="Beli di beg kuning")
