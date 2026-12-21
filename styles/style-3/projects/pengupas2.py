# Pengupas kulit buah (Drive 1QgTS5R8HO40tg5owVUzPTeJcUH924U3V) — Style 3. Produk sama pernah diedit: projects/pengupas.py
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/pengupas2.py work/v1/hf
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 30.0 work/v1/cover.png --style 3 --title "Pengupas." --kicker "Kulit buah · Lagi senang" --pills "Sangat tajam,Potongan sekata,Selesa · tak licin" --pos bottom --y 1440

REMOVE = [
    (1.76, 2.27),    # "aa"
    (4.42, 5.12),    # "aa"
    (6.36, 9.86),    # "aa… haa" + "Potongan dia," (take pertama, ulang)
]
SRC_END = 37.0
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–30 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 25.99
HEADS = [
    dict(start=0.0, end=4.64, kicker="Kupas kulit buah", title="Lagi senang.", pills=[(3.49, "Tengok ni")]),
    dict(start=4.64, end=7.72, kicker="Potongan", title="Lebih sekata."),
    dict(start=7.72, end=14.84, kicker="Potong · kupas", title="Sangat sesuai.", pills=[(10.21, "Epal"), (11.14, "Sayur")]),
    dict(start=14.84, end=17.87, kicker="Pisau", title="Sangat tajam."),
    dict(start=17.87, end=22.14, kicker="Pemegang", title="Melengkung.", pills=[(20.08, "Selesa · tak licin")]),
    dict(start=22.14, end=23.84, kicker="Memang", title="Berbaloi."),
]
IMAGES = []  # tiada screenshot listing lagi — tanya owner
CTA = dict(start=23.84, text="Beli di beg kuning")   # "Berminat dengan pengupas ni, klik beg kuning ni"
