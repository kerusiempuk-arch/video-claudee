# Clog remover – sambung pada drill, berdiri luar rumah (Drive 1nE9yT00GHWDBjCoK74parUi0sq7d3Cwu)
REMOVE = [
    (0.00, 0.66),    # senyap
    (5.62, 6.67),    # "okey, aa" sebelum "penyelesaian"
    (9.46, 10.47),   # "okey" + "aa" melekat depan "beli"
    (13.95, 14.24),  # "okey" sebelum "tengok cara"
    (15.14, 16.20),  # bunyi drill + "aa" sebelum "tengok dia"
    (18.06, 19.06),  # "okey" sebelum "harga"
]
SRC_END = 22.72      # klip habis
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 17.65
CAPTION_Y = 655
CAPTION_YS = [(0, 690), (2.20, 635), (3.74, 690), (4.96, 600), (6.86, 560), (7.54, 655), (8.65, 635), (10.07, 590), (11.23, 1050), (14.01, 600)]  # bawah dagu; 1050 = bawah bateri drill (kamera rendah, label rail separas dada)
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.18, [("Clog", 0.12, "box"), ("remover.", 0.34, "serif")]),
    (2.18, [("Masalah", 1.20, ""), ("drain sink", 1.80, "box")]),
    (3.74, [("tersumbat", 2.22, "serif"), ("ke", 2.88, ""), ("apa", 3.10, ""), ("semua,", 3.30, "")]),
    (4.94, [("memang", 3.76, ""), ("kerap", 4.12, ""), ("terjadi.", 4.40, "box")]),
    (6.02, [("Penyelesaian", 4.98, "box"), ("dia,", 5.82, "")]),
    (6.86, [("cara", 6.04, ""), ("murah", 6.36, "serif")]),
    (7.53, [("macam", 6.88, ""), ("ini", 7.14, ""), ("sahaja.", 7.40, "")]),
    (8.65, [("Beli", 7.57, ""), ("alat", 7.87, "box"), ("ni,", 8.15, "")]),
    (9.77, [("sambung", 8.67, ""), ("kepada", 9.09, ""), ("drill", 9.41, "serif")]),
    (10.07, [("ataupun", 9.79, "")]),
    (11.23, [("sambung", 10.09, ""), ("kepada", 10.43, ""), ("cordless.", 10.73, "serif")]),
    (12.13, [("Tengok", 11.25, ""), ("cara", 11.55, ""), ("nak", 11.73, ""), ("buat.", 11.89, "")]),
    (12.77, [("Tengok,", 12.15, ""), ("dia", 12.41, ""), ("akan", 12.59, "")]),
    (13.99, [("berpusing", 12.79, "box"), ("dengan", 13.27, ""), ("sendiri.", 13.53, "serif")]),
    (15.39, [("Harga", 14.01, ""), ("pun", 14.39, ""), ("sangat", 14.65, ""), ("murah.", 14.93, "serif")]),
    (16.37, [("Berminat,", 15.71, ""), ("dapatkan", 16.09, "")]),
    (17.65, [("di", 16.39, ""), ("beg kuning.", 16.51, "serif")]),
]
HOOK = dict(start=0.15, end=1.70, text="review **clog remover**", x=44, y=330)
CARDS = [
    dict(kind="check", start=1.78, end=4.94, kicker="MASALAH", title="Kerap *tersumbat*",
         items=[("Drain sink tersumbat", 2.22), ("Memang kerap terjadi", 4.12)]),
    dict(kind="icon", start=4.98, end=7.53, kicker="01 · PENYELESAIAN", title="Cara *murah*", icon="tag"),
    dict(kind="check", start=7.57, end=11.23, kicker="02 · SAMBUNG", title="Drill & *cordless*",
         items=[("Sambung kepada drill", 9.41), ("Sambung kepada cordless", 10.73)]),
    dict(kind="icon", start=11.25, end=13.99, kicker="03 · CARA BUAT", title="Berpusing *sendiri*", icon="wind"),
]
RAIL = dict(start=4.98, end=13.99, steps=[(4.98, "Cara murah"), (7.57, "Sambung"), (11.25, "Berpusing")])
CTA = dict(start=14.01, button_at=15.43, button="Tekan *beg kuning*",
           items=["Sambung drill atau cordless", "Berpusing dengan sendiri", "Harga sangat murah"])
IMAGES = [  # gambar listing sedia ada (assets/products/clog_remover)
    dict(src="assets/products/clog_remover/p3_tersumbat.jpg", start=2.20, end=3.74),
    dict(src="assets/products/clog_remover/p7_pemasangan.jpg", start=9.39, end=10.79),
]
