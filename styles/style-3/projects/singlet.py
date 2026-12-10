# Singlet perut (Drive 1-ZlpvfEFHNvNGUpXJI6nO458vtDQZopo) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/singlet.py work/v1/hf

REMOVE = [
    (3.62, 7.06),    # "aa" + ulangan "ini bukan yang biasa-biasa yang awak pakai" → sambung "…pakai ketika musim panas"
    (13.95, 14.42),  # "aa"
    (15.27, 16.10),  # "okay, aa"
    (18.15, 19.84),  # "tengok bahagian perut dia, aa" (take pertama) — mula selepas "-tam" (hitam), owner
    (21.45, 23.42),  # "aa, dia lebih, aa"
    (26.62, 28.36),  # "Bergetah, okay" (ulang) — "getah" penuh, owner
]
SRC_END = 31.95
TAIL = 0.1

# Kepala di bahagian atas frame (y ~10–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 19.27
HEADS = [
    dict(start=0.0, end=4.42, kicker="Singlet ni", title="Bukan biasa.",
         pills=[(2.9, "Bukan untuk musim panas")]),
    dict(start=4.42, end=9.68, kicker="Fungsi", title="Jaga perut.",
         pills=[(7.59, "Badan lagi tegap")]),          # owner: "lagi tegap"
    dict(start=9.68, end=12.22, kicker="Bergetah", title="2 warna.",
         pills=[(10.42, "Putih · Hitam")]),
    dict(start=12.22, end=16.30, kicker="Bahagian perut", title="Lebih tebal.",
         pills=[(14.80, "Ada getah")]),                 # owner: "getah"
]
IMAGES = [  # listing owner (crop-listing.py); kad pendek, tak bertindih demo
    dict(src="work/v1/img/p1.jpg", start=2.1, end=3.5),   # hero VVL — "bukan yang biasa-biasa"
    dict(src="work/v1/img/p4.jpg", start=5.6, end=7.0),   # "Membentuk pinggang & perut" — "jaga perut"
    dict(src="work/v1/img/p3.jpg", start=8.3, end=9.7),   # "Sokongan belakang / postur" — "lagi tegap"
]
CTA = dict(start=16.30, text="Beli di beg kuning")   # mula pada "agak sangat berbaloi" supaya CTA >= 2 s
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 31.2 work/v1/cover.png --style 3 --title "Singlet Perut." \
#   --kicker "Jaga perut · Badan tegap" --pills "Bergetah,Perut lebih tebal,Putih · Hitam" --pos bottom --y 1480
#   (singlet putih dipegang di dada → teks di bawah atas gradien gelap; --y 760/1180 tak terbaca atas kain putih)
