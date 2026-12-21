# Singlet perut 2 (Drive 1HbEV7NqVZwKqT5hGu8iyK04FYgdCmxZZ) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/singlet2.py work/v1/hf

REMOVE = [
    (0.0, 0.43),     # "Aa"
    (2.40, 3.08),    # "okay" — "singlet" penuh pada 2.24 (blob 2.52–2.79 = "o-kay")
    (6.05, 7.68),    # "aa, dia ada … macam tu" (take pertama) → sambung "dia ada … macam ni"
    (11.28, 12.29),  # "okay, aa" — "perut" penuh pada 11.3
    (16.20, 16.96),  # "okay, aa"
    (18.86, 20.07),  # "okay, aa" — "putih" penuh pada 18.6
    (23.40, 23.83),  # "aa"
]
SRC_END = 29.30      # tamat terus selepas "…beg kuning ni"
TAIL = 0.1

# Kepala di bahagian atas frame (y ~10–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 21.05
HEADS = [
    dict(start=0.0, end=3.10, kicker="Baju singlet", title="Lain pada lain."),
    dict(start=3.10, end=6.70, kicker="Bahagian perut", title="Bergetah.",
         pills=[(5.98, "Lebih bergetah")]),
    dict(start=6.70, end=9.60, kicker="Fungsi", title="Jaga perut.",
         pills=[(7.78, "Kawal perut")]),
    dict(start=9.60, end=11.95, kicker="Kain dia", title="Elastik."),
    dict(start=11.95, end=13.70, kicker="Pilihan", title="2 warna.",
         pills=[(12.01, "Hitam · Putih")]),
    dict(start=13.70, end=18.72, kicker="Nak jaga", title="Badan tegap.",
         pills=[(13.72, "Jaga badan"), (16.65, "Perut · Badan")]),
]
IMAGES = []
CTA = dict(start=18.72, text="Beli di beg kuning")   # mula pada "agak sangat murah" supaya CTA >= 2 s
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 22.6 work/v1/cover.png --style 3 --title "Singlet Perut." \
#   --kicker "Jaga perut · Badan tegap" --pills "Bergetah,Elastik,Hitam · Putih" --pos bottom --y 1500
#   (singlet putih dibuka di dada, muka ke kamera → teks di bawah atas gradien gelap)
