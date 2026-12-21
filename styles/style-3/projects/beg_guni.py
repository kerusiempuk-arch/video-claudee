# Beg guni besar berzip (Drive 1iMUoCMUxbkPX7FRYsYkGBdSjSL923NE3) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/beg_guni.py work/v1/hf

REMOVE = [
    (7.02, 8.47),    # "aa dia wat dia aa" (gagap sebelum "warna dia cerah")
    (12.24, 12.56),  # "okay"
    (24.27, 25.80),  # "agak, memang" (ambilan pertama) — simpan "agak memang tak masuk akal"
]
SRC_END = 29.95   # "…beg kuning" habis ~29.78
TAIL = 0.3

# Kepala di bahagian atas frame (y ~12–31 %), beg di paras pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 24.91
HEADS = [
    dict(start=0.0, end=5.84, kicker="Balik kampung", title="Barang banyak.",
         pills=[(3.12, "Ada beg besar"), (4.68, "Lagi memudahkan")]),
    dict(start=5.84, end=10.48, kicker="Beg guni", title="Warna cerah.",
         pills=[(8.42, "Nampak bahagian dalam")]),
    dict(start=10.48, end=13.20, kicker="Tali · pemegang", title="Sangat kuat."),
    dict(start=13.20, end=18.56, kicker="Zip dia", title="Hujung ke hujung.",
         pills=[(14.15, "Dari hujung bawah"), (16.06, "Sampai belah sini")]),
    dict(start=18.56, end=21.34, kicker="Masukkan barang", title="Lagi senang."),
]
IMAGES = []  # tiada screenshot listing lagi
# "Berminat… beg kuning" terlalu lewat (CTA < 2 s) → CTA mula pada "agak memang tak masuk akal" (contoh sudip2)
CTA = dict(start=21.34, text="Beli di beg kuning")
