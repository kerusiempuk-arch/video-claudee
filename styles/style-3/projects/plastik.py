# Plastic Restore (pemulih plastik hitam kereta) (Drive 1loW9khMyaXIBKnBGJFwaBsw5lwpfmcFt) — Style 3
# Bina: python3 -I styles/style-3/build.py work/s3new/raw.mp4 styles/style-3/projects/plastik.py work/s3new/hf

REMOVE = [
    (0.0, 4.72),     # "Aa, tengok sekarang aku, okay, ini belum nak buat live ni" — ayat tak habis (owner) → buka terus "Belum buat lagi."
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

END = 25.52
HEADS = [
    dict(start=0.0, end=2.0, kicker="Sebelum", title="Belum buat."),
    dict(start=2.0, end=5.1, kicker="Sekarang pakai", title="Plastik Restore.",
         pills=[(3.62, "Tengok perbezaan")]),
    dict(start=5.1, end=7.9, kicker="Hasilnya", title="Berkilat.", pills=[(6.58, "Seperti baru")]),
    dict(start=7.9, end=13.5, kicker="Sebelum · selepas", title="Jelas beza.",
         pills=[(7.96, "Ini dah buat"), (9.06, "Ini belum")]),
    dict(start=13.5, end=15.8, kicker="Beli sekali", title="Dapat span.", pills=[(14.85, "Span dibagi")]),
    dict(start=15.8, end=22.15, kicker="Senang guna", title="Tangan bersih.",
         pills=[(16.28, "Tak kotor"), (16.9, "Senang nak buat"), (17.75, "Lelaki · perempuan"),
                (20.4, "Tak perlu mahir")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); 5/9 berminyak, 7/9 cuaca, 8/9 motosikal, 9/9 harga US$ — tak disebut, tak guna
    dict(src="work/s3new/img/p_formula.jpg", start=2.4, end=4.7),    # "pakai plastik restore ni" — pemulih plastik hitam
    dict(src="work/s3new/img/p_hasil.jpg", start=10.3, end=13.5),    # "perbezaan sangat jelas" — sebelum/selepas
    dict(src="work/s3new/img/p_span.jpg", start=13.6, end=15.8),     # "sekali dengan span dibagi"
    dict(src="work/s3new/img/p_mudah.jpg", start=16.9, end=19.6),    # "senang nak buat" — mudah digunakan
]
CTA = dict(start=22.15, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/s3new/raw.mp4 34.0 work/s3new/cover.png --style 3 --title "Plastik Restore." \
#   --kicker "Berkilat · Seperti baru" --pills "Span dibagi,Tangan tak kotor,Senang guna" --pos bottom --y 1180   # y 760 tutup botol → teks di bawah botol
