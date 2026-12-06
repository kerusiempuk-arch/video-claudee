# Boxer 4 pieces (Drive 1jLG0OW8WMYI3EGG_ey8khC-FCRWEyJIs) — Style 3, kepala di atas frame → POSITION bottom.
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 39.4 work/v1/cover.png --style 3 --title "Boxer Selesa." --kicker "4 pieces · Pelbagai corak" --pills "Getah lembut,Kain sejuk,Tak rimas" --pos bottom --y 1360
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/boxer2.py work/v1/hf

REMOVE = [
    (3.40, 3.72),    # "empat," pertama (ulang "empat pieces")
    (5.50, 7.86),    # "dengan pelbagai corak" pertama (ulangan)
    (10.85, 11.05),  # "okay"
    (19.42, 20.10),  # "panas hujan" pertama (ulangan)
    (30.33, 30.52),  # "okay"
]
SRC_END = 40.7
TAIL = 0.1
POSITION = "bottom"

END = 31.22  # dari --plan
HEADS = [
    dict(start=0.0, end=4.28, kicker="Sekali beli", big=[(0.52, "1"), (1.16, "2"), (1.47, "3"), (1.99, "4")],
         sub="pieces · sekali dapat."),
    dict(start=4.28, end=6.70, kicker="Design", title="Pelbagai corak.", pills=[(5.3, "Nampak menarik")]),
    dict(start=6.70, end=10.84, kicker="Zaman sekarang", title="Pakai boxer.", pills=[(9.44, "Lagi selesa")]),
    dict(start=10.84, end=16.04, kicker="Cuaca kita", title="Panas. Hujan.",
         pills=[(13.71, "Panas · hujan"), (14.28, "Lebih selesa")]),
    dict(start=16.04, end=17.42, kicker="Getah dia", title="Lembut."),
    dict(start=17.42, end=22.41, kicker="Kain dia", title="Sejuk.",
         pills=[(18.58, "Sejuk dipakai"), (20.22, "Tak berpeluh"), (20.9, "Tak panas")]),
    dict(start=22.41, end=24.44, kicker="Bahagian depan", title="Ada ruang."),
    dict(start=24.44, end=27.6, kicker="Pakai sehari", title="Tak rimas.", pills=[(26.2, "Pergi kerja")]),
]
IMAGES = []  # tiada gambar listing lagi
CTA = dict(start=27.6, text="Beli di beg kuning")
