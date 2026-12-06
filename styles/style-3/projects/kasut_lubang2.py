# Kasut berlubang 2 (Drive 1XIq7O4YxFljVWneTlU-8pTO-XLbtxFE_) — Style 3
# Bina: python3 -I styles/style-3/build.py work/vid/raw.mp4 styles/style-3/projects/kasut_lubang2.py work/vid/hf

REMOVE = [
    (0.0, 0.52),     # "Haa"
    (7.58, 8.70),    # "okay. Haa"
    (14.82, 21.15),  # "okay. Haa" + "bahagian dalam pun span dia…" (ulangan pertama)
    (25.24, 26.27),  # "okay. Haa"
    (29.08, 35.34),  # "pengaliran udara" x3 + "fokus lubangnya" (gagap) → simpan "pengaliran udara lebih lancar"
]
SRC_END = 46.0
TAIL = 0.1

# Kepala di bahagian atas frame (y ~0–30 %), kasut di paras pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 26.18
HEADS = [
    dict(start=0.0, end=7.0, kicker="Kasut ni", title="Berlubang.",
         pills=[(1.14, "Lain daripada lain"), (2.64, "Lubang tepi"), (4.64, "Depan · belakang")]),
    dict(start=7.0, end=12.7, kicker="Tapak dia", title="Sangat tebal.",
         pills=[(8.7, "Licin · basah"), (11.13, "Lebih selamat")]),
    dict(start=12.7, end=16.5, kicker="Span dalam", title="Boleh buka.",
         pills=[(13.9, "Span tanggal"), (15.1, "Senang cuci")]),
    dict(start=16.5, end=21.2, kicker="Pakai dia", title="Tak panas.",
         pills=[(16.5, "Sangat selesa"), (19.3, "Udara lancar")]),
    dict(start=21.2, end=23.6, kicker="Pakai lama", title="Lebih selesa."),
]
IMAGES = []  # tiada screenshot listing lagi
CTA = dict(start=23.6, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/vid/raw.mp4 2.0 work/vid/cover.png --style 3 --title "Kasut Lubang." \
#   --kicker "Tapak tebal · Tak panas" --pills "Udara lancar,Span boleh buka,Lebih selamat" --pos bottom --y 760
