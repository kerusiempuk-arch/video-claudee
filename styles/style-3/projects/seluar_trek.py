# Seluar trek sekolah hitam (Drive 155U_OEIeU2GR7LrP6dewtgAyQi6SyKVV) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/seluar_trek.py work/v1/hf

REMOVE = [
    (8.30, 8.72),    # serpihan tak jelas ("dekat…") antara "lembut" dan "tengok kain dia"
    (13.14, 14.20),  # "okay, aa ni"
]
SRC_END = 28.15   # 0.2 s selepas "beg kuning"
TAIL = 0.1

# Kepala di atas frame (y ~10–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 19.80
HEADS = [
    dict(start=0.0, end=3.39, kicker="Seluar trek", title="Ke sekolah.",
         pills=[(1.17, "Untuk anak")]),
    dict(start=3.39, end=5.40, kicker="Sangat sesuai", title="Warna hitam."),
    dict(start=5.40, end=7.18, kicker="Getah dia", title="Sangat lembut."),
    dict(start=7.18, end=9.52, kicker="Kain dia", title="Susah koyak."),
    dict(start=9.52, end=12.12, kicker="Poket", title="Ada zip.",
         pills=[(10.45, "Kanan · kiri")]),
    dict(start=12.12, end=17.24, kicker="Poket zip", title="Tak jatuh.",
         pills=[(12.63, "Duit syiling"), (14.01, "Barang penting"), (15.48, "Lebih selamat")]),
]
IMAGES = []   # tiada screenshot listing lagi
CTA = dict(start=17.24, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 27.3 work/v1/cover.png --style 3 --title "Seluar Trek." \
#   --kicker "Warna hitam · Susah koyak" --pills "Getah lembut,Poket zip kanan kiri,Sesuai ke sekolah" --pos bottom --y 760
