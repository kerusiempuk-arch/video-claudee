# Guard Lutut (Drive 1hrB7BiQPBZGdUWWl860o3YdofOHWybbb) — berdiri di luar, baju biru; produk sama pernah diedit dalam Style 1 (guard_lutut.py, _v2, _v3)
# Bina: python3 -I styles/style-3/build.py work/guard_lutut/raw.mp4 styles/style-3/projects/guard_lutut.py work/guard_lutut/hf

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.00, 0.62),    # bunyi angin sebelum "tengok"
    (2.20, 2.58),    # "haa" sebelum "dia lurus"
    (4.20, 4.475),   # "haa" sebelum "dia elastik"
    (7.52, 8.14),    # "okay" sebelum "bahagian tempurung lutut"
    (12.62, 13.48),  # "okay" sebelum "belah dalam"
    (18.50, 18.85),  # "haa" sebelum "sebab tu lah"
    (20.68, 21.00),  # "'kay" pendek sebelum "dia akan tegak"
    (22.46, 22.88),  # "okay" sebelum "dia tak lembik"
]
SRC_END = 32.02       # "beg kuning ni" habis 31.63; fade-out 0.4 s build.py mesti mula SELEPAS itu (owner: "beg kuning terputus")
TAIL = 0.4            # elak hujung senyap dipotong semula ke 31.69
FADE_OUT = 0.4        # sama seperti video akhir yang dihantar
POSITION = "bottom"   # kepala di atas frame hampir sepanjang video

# --- overlay, masa ikut video SELEPAS dipotong
END = 25.01
HEADS = [
    dict(start=0.0, end=3.21, kicker="Tengok ni", title="Lurus sendiri.",
         pills=[(0.76, "Aku bengkok"), (1.6, "Terus lurus")]),
    dict(start=3.21, end=5.25, kicker="Guard lutut", title="Elastik."),
    dict(start=5.25, end=7.29, kicker="Bahagian lutut", title="Tebal.", pills=[(5.96, "Tempurung lutut")]),
    dict(start=7.29, end=10.39, kicker="Dia ada", title="Span tambahan.", pills=[(9.59, "Lagi tebal")]),
    dict(start=10.39, end=12.88, kicker="Belah dalam", title="Kanan · kiri."),
    dict(start=12.88, end=15.01, kicker="Dia ada", title="Macam tetulang."),
    dict(start=15.01, end=18.06, kicker="Aku lipat", title="Tegak sendiri."),
    dict(start=18.06, end=19.7, kicker="Tengok dia", title="Tak lembik.", pills=[(18.28, "Tak menggelebeh")]),
    dict(start=19.7, end=22.13, kicker="Bila pakai", title="Lebih selesa.", pills=[(20.71, "Lebih meyakinkan")]),
]
IMAGES = [  # gambar listing owner (styles/style-1/projects/guard_lutut_assets/) disalin ke work/guard_lutut/img/
    dict(src="work/guard_lutut/img/dalam.jpg", start=13.61, end=15.01),       # spring sisi masa sebut "macam tetulang"
    dict(src="work/guard_lutut/img/jogging.jpg", start=20.2, end=21.6),  # masa sebut "lebih selesa"
]
CTA = dict(start=22.13, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/guard_lutut/raw.mp4 30.7 work/guard_lutut/cover.png --style 3 --title "Guard Lutut." --kicker "Elastik · Tegak sendiri" --pills "Span tambahan,Tebal,Lebih selesa" --pos bottom --y 1240
