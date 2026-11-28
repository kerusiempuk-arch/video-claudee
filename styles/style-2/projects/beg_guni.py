# Beg guni besar (Drive 1ODAxib2h9auaCdU5_xSNaWjMhZBf7p-K)
REMOVE = [
    (0.0, 0.40),    # "Haa,"
    (4.10, 4.78),   # "aa ini,"
    (5.99, 6.30),   # "Haa,"
    (9.64, 10.80),  # "okay. Haa,"
    (17.85, 18.74), # "okay. Haa,"
    (19.97, 20.48), # "Haa, lagi,"
    (22.38, 23.10), # "okay."
    (24.80, 25.68), # "Haa,"
    (28.20, 29.50), # "nak isi barang dalam..." (ayat tak habis, diulang)
]
SRC_END = 36.7
TAIL = 0.7
# --- overlay, masa ikut video SELEPAS dipotong
END = 27.89
CAPTION_Y = 655

CAPTIONS = [
    (1.45, [("Nak", 0.06, ""), ("balik", 0.22, ""), ("kampung", 0.58, "box"), ("ke apa", 1.09, "")]),
    (2.51, [("semua,", 1.45, ""), ("bawa", 1.95, ""), ("barang", 2.17, "")]),
    (3.08, [("banyak,", 2.51, "serif")]),
    (3.91, [("pakaian", 3.08, "box"), ("banyak,", 3.45, "")]),
    (4.88, [("beg", 3.91, ""), ("ni,", 4.11, ""), ("senang.", 4.37, "serif")]),
    (6.00, [("Nak", 4.88, ""), ("simpan", 5.09, "box"), ("apa,", 5.58, "")]),
    (6.64, [("senang.", 6.00, "serif")]),
    (7.44, [("Tak", 6.64, ""), ("makan", 6.80, ""), ("ruang,", 7.05, "box")]),
    (8.60, [("kita", 7.44, ""), ("boleh", 7.65, ""), ("lipat.", 7.96, "serif")]),
    (9.98, [("Beg", 8.17, ""), ("ni,", 8.33, ""), ("nak isi", 8.70, ""), ("pakaian,", 9.28, "box")]),
    (11.59, [("nak", 9.98, ""), ("isi", 10.29, ""), ("barang-barang", 10.47, "")]),
    (12.36, [("dapur,", 11.59, "box")]),
    (13.00, [("semua", 12.36, ""), ("boleh,", 12.62, "")]),
    (14.24, [("pelbagai", 13.00, ""), ("kegunaan.", 13.62, "serif")]),
    (16.00, [("Dia", 14.24, ""), ("waterproof.", 14.72, "box")]),
    (16.56, [("Siap", 16.00, ""), ("ada", 16.05, ""), ("zip", 16.10, "box"), ("lagi", 16.22, "")]),
    (17.44, [("penutup.", 16.56, "serif")]),
    (18.05, [("Sangat", 17.44, ""), ("kuat", 17.81, "box")]),
    (19.64, [("beg", 18.05, ""), ("ni.", 18.23, "")]),
    (19.95, [("Ataupun", 19.64, ""), ("nak", 19.80, "")]),
    (20.88, [("mengemas", 19.95, ""), ("rumah,", 20.34, "box")]),
    (22.27, [("nak", 20.88, ""), ("simpan", 21.15, ""), ("barang", 21.81, "")]),
    (23.72, [("dalam", 22.27, ""), ("ni", 22.72, ""), ("pun", 22.88, ""), ("boleh.", 23.14, "serif")]),
    (24.73, [("Berminat", 23.72, ""), ("dengan", 24.24, "")]),
    (25.97, [("beg guni", 24.73, "box"), ("yang", 25.16, ""), ("besar", 25.37, ""), ("ni,", 25.71, "")]),
    (26.64, [("dapatkan", 25.97, "")]),
    (27.89, [("di", 26.50, ""), ("beg kuning.", 26.64, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **beg guni**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.95, end=4.88, kicker="01 · BALIK KAMPUNG", title="Bawa *banyak*",
         items=[("Barang banyak", 2.51), ("Pakaian banyak", 3.45)]),
    dict(kind="check", start=4.88, end=8.70, kicker="02 · SIMPAN", title="Boleh *lipat*",
         items=[("Senang simpan", 6.00), ("Tak makan ruang", 7.05), ("Boleh lipat", 7.96)]),
    dict(kind="check", start=8.70, end=14.24, kicker="03 · KEGUNAAN", title="Pelbagai *guna*",
         items=[("Isi pakaian", 9.28), ("Barang dapur", 11.59), ("Pelbagai kegunaan", 13.62)]),
    dict(kind="icon", start=14.24, end=16.00, kicker="04 · WATERPROOF", title="Water*proof*", icon="shield"),
    dict(kind="icon", start=16.00, end=17.44, kicker="05 · ZIP", title="Ada *penutup*", icon="tag"),
    dict(kind="icon", start=17.44, end=19.64, kicker="KUAT", title="Sangat *kuat*", icon="star"),
    dict(kind="check", start=19.64, end=23.72, kicker="LAGI", title="Kemas *rumah*",
         items=[("Mengemas rumah", 20.34), ("Simpan barang", 21.81)]),
]
RAIL = dict(start=1.95, end=17.44, steps=[(1.95, "Muat"), (4.88, "Lipat"), (8.70, "Guna"), (14.24, "Kalis air"), (16.00, "Zip")])
CTA = dict(start=23.72, button_at=25.97, button="Tekan *beg kuning*",
           items=["Senang simpan, boleh lipat", "Pelbagai kegunaan", "Waterproof, ada zip", "Sangat kuat"])
