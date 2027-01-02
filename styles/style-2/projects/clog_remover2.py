# Clog remover – sambung pada drill, berdiri luar rumah (Drive 1nE9yT00GHWDBjCoK74parUi0sq7d3Cwu)
REMOVE = [
    (0.00, 0.66),    # senyap
    (5.62, 6.67),    # "okey, aa" sebelum "penyelesaian"
    (9.46, 10.26),   # "okey, aa" selepas "ini sahaja"
    (13.95, 14.24),  # "okey" sebelum "tengok cara"
    (15.14, 16.20),  # bunyi drill + "aa" sebelum "tengok dia"
    (18.06, 19.06),  # "okey" sebelum "harga"
]
SRC_END = 22.72      # klip habis
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 17.86
CAPTION_Y = 655
CAPTION_YS = [(0, 690), (2.20, 635), (3.74, 690), (4.96, 600), (6.86, 560), (7.75, 655), (8.86, 635), (10.28, 590), (11.44, 1050), (14.22, 600)]  # bawah dagu; 1050 = bawah bateri drill (kamera rendah, label rail separas dada)
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.18, [("Clog", 0.12, "box"), ("remover.", 0.34, "serif")]),
    (2.18, [("Masalah", 1.20, ""), ("drain sink", 1.80, "box")]),
    (3.74, [("tersumbat", 2.22, "serif"), ("ke", 2.88, ""), ("apa", 3.10, ""), ("semua,", 3.30, "")]),
    (4.94, [("memang", 3.76, ""), ("kerap", 4.12, ""), ("terjadi.", 4.40, "box")]),
    (6.02, [("Penyelesaian", 4.98, "box"), ("dia,", 5.82, "")]),
    (6.86, [("cara", 6.04, ""), ("murah", 6.36, "serif")]),
    (7.74, [("macam", 6.88, ""), ("ini", 7.14, ""), ("sahaja.", 7.40, "")]),
    (8.86, [("Beli", 7.78, ""), ("alat", 8.08, "box"), ("ni,", 8.36, "")]),
    (9.98, [("sambung", 8.88, ""), ("kepada", 9.30, ""), ("drill", 9.62, "serif")]),
    (10.28, [("ataupun", 10.00, "")]),
    (11.44, [("sambung", 10.30, ""), ("kepada", 10.64, ""), ("cordless.", 10.94, "serif")]),
    (12.34, [("Tengok", 11.46, ""), ("cara", 11.76, ""), ("nak", 11.94, ""), ("buat.", 12.10, "")]),
    (12.98, [("Tengok,", 12.36, ""), ("dia", 12.62, ""), ("akan", 12.80, "")]),
    (14.20, [("berpusing", 13.00, "box"), ("dengan", 13.48, ""), ("sendiri.", 13.74, "serif")]),
    (15.60, [("Harga", 14.22, ""), ("pun", 14.60, ""), ("sangat", 14.86, ""), ("murah.", 15.14, "serif")]),
    (16.58, [("Berminat,", 15.92, ""), ("dapatkan", 16.30, "")]),
    (17.86, [("di", 16.60, ""), ("beg kuning.", 16.72, "serif")]),
]
HOOK = dict(start=0.15, end=1.70, text="review **clog remover**", x=44, y=330)
CARDS = [
    dict(kind="check", start=1.78, end=4.94, kicker="MASALAH", title="Kerap *tersumbat*",
         items=[("Drain sink tersumbat", 2.22), ("Memang kerap terjadi", 4.12)]),
    dict(kind="icon", start=4.98, end=7.74, kicker="01 · PENYELESAIAN", title="Cara *murah*", icon="tag"),
    dict(kind="check", start=7.78, end=11.44, kicker="02 · SAMBUNG", title="Drill & *cordless*",
         items=[("Sambung kepada drill", 9.62), ("Sambung kepada cordless", 10.94)]),
    dict(kind="icon", start=11.46, end=14.20, kicker="03 · CARA BUAT", title="Berpusing *sendiri*", icon="wind"),
]
RAIL = dict(start=4.98, end=14.20, steps=[(4.98, "Cara murah"), (7.78, "Sambung"), (11.46, "Berpusing")])
CTA = dict(start=14.22, button_at=15.64, button="Tekan *beg kuning*",
           items=["Sambung drill atau cordless", "Berpusing dengan sendiri", "Harga sangat murah"])
IMAGES = [  # gambar listing sedia ada (assets/products/clog_remover)
    dict(src="assets/products/clog_remover/p3_tersumbat.jpg", start=2.20, end=3.74),
    dict(src="assets/products/clog_remover/p7_pemasangan.jpg", start=9.60, end=11.00),
]
