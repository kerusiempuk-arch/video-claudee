# Fail plastik lutsinar / jernih A4 (Drive 1eswhpOW3GWppc3_dkPKo6MHIP1WzVMHo) — Style 3
# Bina: python3 -I styles/style-3/build.py work/new/raw.mp4 styles/style-3/projects/fail_lutsinar.py work/new/hf

REMOVE = [
    (0.0, 0.14),     # senyap awal (JANGAN potong 0.19–0.40: itu "te-" pada "tengok")
    (2.50, 2.92),    # "aa" sebelum "ini warna lutsinar"
    (5.15, 5.36),    # "aa" sebelum "letak kertas nota" ("le-" bermula 5.37)
    (11.55, 14.44),  # "okay" + "kertas dia… eh" (tersilap) → terus "Plastik dia memang sangat kuat"
    (17.28, 17.72),  # "okay" sebelum "dia tebal"
    (18.45, 19.20),  # "okay" sebelum "agak sangat murah"
]
SRC_END = 25.75
TAIL = 0.1
POSITION = "bottom"  # muka di y ~8–33 % → tajuk di bawah
END = 19.33
HEADS = [
    dict(start=0.0, end=2.26, kicker="Tengok ni", title="Sangat banyak.", pills=[(0.80, "24 pcs")]),  # 24 pcs: dari listing
    dict(start=2.26, end=4.67, kicker="Warna", title="Lutsinar.", pills=[(3.11, "Jernih")]),
    dict(start=4.67, end=10.12, kicker="Boleh letak", title="Dokumen.",
         pills=[(5.02, "Kertas nota"), (7.32, "Sangat sesuai"), (8.70, "Sijil pun boleh")]),
    dict(start=10.12, end=13.52, kicker="Plastik dia", title="Sangat kuat.", pills=[(11.97, "Tebal · Susah nak koyak")]),
    dict(start=13.52, end=14.96, kicker="Harga", title="Sangat murah."),
]
IMAGES = [  # listing owner, disimpan dalam assets/products/fail_lutsinar/ (logo kedai & label bentuk dipotong)
    dict(src="assets/products/fail_lutsinar/crop/produk.jpg", start=2.95, end=4.35),  # "warna lutsinar, warna jernih"
    dict(src="assets/products/fail_lutsinar/crop/l.jpg", start=5.95, end=7.35),       # "letak dokumen"
]
CTA = dict(start=14.96, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/new/raw.mp4 24.4 work/new/cover.png --style 3 --title "Fail Lutsinar." \
#   --kicker "Jernih · 24 pcs" --pills "Tebal,Susah nak koyak,Letak dokumen" --pos bottom --y 1420
