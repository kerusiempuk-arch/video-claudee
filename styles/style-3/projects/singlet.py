# Singlet perut (Drive 1-ZlpvfEFHNvNGUpXJI6nO458vtDQZopo) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/singlet.py work/v1/hf

REMOVE = [
    (3.62, 7.06),    # "aa" + ulangan "ini bukan yang biasa-biasa yang awak pakai" → sambung "…pakai ketika musim panas"
    (13.95, 14.42),  # "aa"
    (15.27, 16.10),  # "okay, aa"
    (17.86, 19.84),  # "tengok bahagian perut dia, aa" (take pertama)
    (21.45, 23.42),  # "aa, dia lebih, aa"
    (26.30, 28.36),  # "Bergetah, okay" (ulang)
]
SRC_END = 31.95
TAIL = 0.1

# Kepala di bahagian atas frame (y ~10–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 18.76
HEADS = [
    dict(start=0.0, end=4.40, kicker="Singlet ni", title="Bukan biasa.",
         pills=[(2.9, "Bukan untuk musim panas")]),
    dict(start=4.40, end=9.69, kicker="Fungsi", title="Jaga perut.",
         pills=[(7.71, "Badan lebih tegak")]),
    dict(start=9.69, end=12.0, kicker="Bergetah", title="2 warna.",
         pills=[(10.40, "Putih · Hitam")]),
    dict(start=12.0, end=15.93, kicker="Bahagian perut", title="Lebih tebal.",
         pills=[(14.50, "Ada pad · getah")]),
]
IMAGES = []   # tiada gambar listing diberi
CTA = dict(start=15.93, text="Beli di beg kuning")   # mula pada "agak sangat berbaloi" supaya CTA >= 2 s
