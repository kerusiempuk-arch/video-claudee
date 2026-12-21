# Pengelap sawang labah-labah, batang panjang boleh sambung (Drive 1lv-fTipOPVwypOc5Kpvlg3oW4NOpZR49) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/penyapu_sawang.py work/v1/hf

REMOVE = [
    (0.0, 4.98),     # sembang awal "Hame, jangan beritahu saya. Dah." + "okay, aa" → buka terus "Pengelap sawang…"
    (7.22, 7.52),    # "aa"
    (9.50, 9.74),    # "okey"
    (11.48, 11.98),  # "okey"
    (16.75, 19.84),  # "aa okey, sehingga itu … (tak jelas) okey aa"
    (25.03, 25.88),  # "okey, aa"
    (31.40, 32.20),  # "okey"
    (33.82, 34.78),  # "okey"
    (35.90, 39.08),  # "aki aku nak … okey" (tak jelas)
]
SRC_END = 43.85      # suara habis 43.38 ("…kuning ni"); +0.45 s senyap supaya fade-out 0.4 s klip terakhir tak potong "kuning ni" (owner: "beg kuning terputus")
TAIL = 0.45

# Kepala di atas frame (y 10–28 %) hampir sepanjang video + batang diangkat ke langit → tajuk di BAWAH.
POSITION = "bottom"

END = 24.18
HEADS = [
    dict(start=0.0, end=3.05, kicker="Pengelap sawang", title="Labah-labah.", pills=[(1.92, "Batang panjang")]),
    dict(start=3.05, end=5.3, kicker="Batang", title="Boleh sambung.", pills=[(3.80, "Sampai ke hujung")]),
    dict(start=5.3, end=8.9, kicker="Boleh", title="Tegak ke atas.", pills=[(7.23, "Ke situ · ke sini")]),
    dict(start=8.9, end=12.75, kicker="Kepala dia", title="Bulu renda.", pills=[(11.14, "Tengah macam span")]),
    dict(start=12.75, end=18.1, kicker="Hulur saja", title="Tempat tinggi.",
         pills=[(13.80, "Siling"), (15.00, "Dinding tinggi"), (16.68, "Terus boleh lap")]),
    dict(start=18.1, end=20.6, kicker="Memang", title="Berbaloi.", pills=[(19.2, "Sangat panjang")]),
]
IMAGES = []   # tiada screenshot listing lagi
CTA = dict(start=20.6, text="Beli di beg kuning")   # "berminat … beg kuning ni" 20.37–23.77
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 42.3 work/v1/cover.png --style 3 --title "Pengelap." \
#   --kicker "Sawang · Batang panjang" --pills "Boleh sambung,Bulu renda,Siling · Dinding tinggi" --pos bottom --y 1180
#   (t 42.3 paling tajam, muka ke kamera, kepala bulu di dada; "Pengelap Sawang." kena tepi frame → 1 perkataan)
