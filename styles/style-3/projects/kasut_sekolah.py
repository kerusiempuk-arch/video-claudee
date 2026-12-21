# Kasut sekolah Abaro (Drive 1FjP7kZ_XGePLMjx5Dnnqwwmhb2deJ3T3) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/kasut_sekolah.py work/v1/hf

REMOVE = [
    (2.10, 2.62),    # "haa" selepas nama produk
    (8.52, 8.90),    # "haa" selepas "tak basah"
    (10.38, 11.12),  # "haa" selepas "sangat tebal" (tebal habis 10.40)
    (15.93, 17.33),  # "okay, haa" selepas "lebih selamat"
]
SRC_END = 27.35
TAIL = 0.3

# Kepala kebanyakannya terpotong di atas frame, kasut di paras dada–pinggang → tajuk di ATAS.
POSITION = "top"

END = 21.78
HEADS = [
    dict(start=0.0, end=1.99, kicker="Kasut sekolah", title="Abaro."),
    dict(start=1.99, end=7.20, kicker="Water", title="Resistant.",
         pills=[(4.02, "Air terpecik"), (5.43, "Dalam tak basah")]),
    dict(start=7.20, end=8.70, kicker="Tapak dia", title="Sangat tebal."),
    dict(start=8.70, end=12.96, kicker="Belakang dia", title="Pantul cahaya.",
         pills=[(11.91, "Lebih selamat")]),
    dict(start=12.96, end=19.12, kicker="Bahagian dalam", title="Lembut.",
         pills=[(16.14, "Kaki selesa"), (17.70, "Tak rasa panas")]),
]
IMAGES = []  # tiada screenshot listing lagi
CTA = dict(start=19.12, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 25.4 work/v1/cover.png --style 3 --title "Kasut Abaro." \
#   --kicker "Kasut sekolah · Water resistant" --pills "Tapak tebal,Pantul cahaya,Lembut · Selesa" --pos bottom --y 600
