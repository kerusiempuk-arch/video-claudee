# Fail plastik lutsinar / jernih A4 (Drive 1eswhpOW3GWppc3_dkPKo6MHIP1WzVMHo) — Style 3
# Bina: python3 -I styles/style-3/build.py work/new/raw.mp4 styles/style-3/projects/fail_lutsinar.py work/new/hf

REMOVE = [
    (0.0, 0.40),     # "aa" sebelum "tengok"
    (2.50, 2.92),    # "aa" sebelum "ini warna lutsinar"
    (5.15, 5.52),    # "aa" sebelum "letak kertas notar"
    (11.55, 14.44),  # "okay" + "kertas dia… eh" (tersilap) → terus "Plastik dia memang sangat kuat"
    (17.28, 17.72),  # "okay" sebelum "dia tebal"
    (18.45, 19.20),  # "okay" sebelum "agak sangat murah"
]
SRC_END = 25.75
TAIL = 0.1
POSITION = "bottom"  # muka di y ~8–33 % → tajuk di bawah
END = 18.91
HEADS = [
    dict(start=0.0, end=2.0, kicker="Tengok ni", title="Sangat banyak."),
    dict(start=2.0, end=4.25, kicker="Warna", title="Lutsinar.", pills=[(2.85, "Jernih")]),
    dict(start=4.25, end=9.7, kicker="Boleh letak", title="Dokumen.",
         pills=[(4.6, "Kertas nota"), (6.9, "Sangat sesuai"), (8.28, "Sijil pun boleh")]),
    dict(start=9.7, end=13.1, kicker="Plastik dia", title="Sangat kuat.", pills=[(11.55, "Tebal · Susah nak koyak")]),
    dict(start=13.1, end=14.54, kicker="Harga", title="Sangat murah."),
]
IMAGES = []
CTA = dict(start=14.54, text="Beli di beg kuning")
