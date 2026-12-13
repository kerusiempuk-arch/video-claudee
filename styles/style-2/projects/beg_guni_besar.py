# Beg guni size besar, zip keliling (Drive 1EuxoXQZV68Nbc61RzYm-EhvyCcSxsev3)
REMOVE = [
    (0.00, 0.45),    # "Aa,"
    (2.22, 2.77),    # "okay"
    (6.78, 7.08),    # "aa"
    (10.80, 11.03),  # "aa"
    (14.40, 14.60),  # "okay"
    (17.40, 17.66),  # "aa"
    (18.42, 19.36),  # "nak," pertama (ulangan) + bunyi perlahan
    (23.30, 23.73),  # "okay"
    (26.30, 26.62),  # "yaa"
]
SRC_END = 29.15
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 23.20
CAPTION_Y = 655

CAPTIONS = [
    (0.85, [("Beg", 0.00, ""), ("guni,", 0.25, "box")]),
    (1.80, [("size", 0.85, ""), ("besar.", 1.25, "serif")]),
    (2.80, [("Nak", 1.80, ""), ("simpan", 2.05, ""), ("bantal,", 2.45, "box")]),
    (4.60, [("simpan", 2.80, ""), ("selimut,", 3.30, "box")]),
    (5.65, [("nak", 4.60, ""), ("simpan", 4.80, "")]),
    (6.80, [("alas", 5.65, "box"), ("tidur", 6.00, ""), ("ke,", 6.45, "")]),
    (8.30, [("cadar", 6.80, "box"), ("tu", 7.20, ""), ("ke apa ke,", 7.45, "")]),
    (9.25, [("sangat", 8.30, ""), ("sesuai.", 8.70, "serif")]),
    (10.45, [("Besar", 9.25, ""), ("size", 9.70, "box"), ("dia.", 9.95, "")]),
    (11.60, [("Zip", 10.45, "box"), ("daripada", 10.75, ""), ("bawah", 11.15, "")]),
    (12.25, [("ke", 11.60, ""), ("sini,", 11.80, "")]),
    (13.30, [("keliling,", 12.25, "serif"), ("sampai", 12.65, ""), ("ke", 13.00, "")]),
    (14.65, [("bawah", 13.30, ""), ("sini", 13.65, ""), ("balik.", 13.95, "")]),
    (15.50, [("Jadinya", 14.65, ""), ("kita", 15.05, ""), ("nak", 15.35, "")]),
    (16.70, [("masukkan", 15.50, ""), ("barang,", 15.85, "box")]),
    (17.40, [("lagi", 16.70, ""), ("senang.", 16.95, "serif")]),
    (18.45, [("Pemegang", 17.45, "box"), ("dia", 18.05, ""), ("pun", 18.25, "")]),
    (19.20, [("sangat", 18.45, ""), ("kuat.", 18.80, "serif")]),
    (20.30, [("Berminat", 19.20, ""), ("dengan", 19.75, "")]),
    (21.95, [("beg guni", 20.30, "box"), ("size", 20.95, ""), ("besar ni,", 21.15, "")]),
    (23.20, [("klik", 21.95, ""), ("beg kuning.", 22.15, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **beg guni**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.80, end=9.25, kicker="01 · SIMPAN", title="Sangat *sesuai*",
         items=[("Bantal", 2.45), ("Selimut", 3.30), ("Alas tidur", 5.65), ("Cadar", 6.80)]),
    dict(kind="icon", start=9.25, end=10.45, kicker="02 · SAIZ", title="Size *besar*", icon="star"),
    dict(kind="check", start=10.45, end=14.65, kicker="03 · ZIP", title="Zip *keliling*",
         items=[("Dari bawah", 11.15), ("Keliling", 12.25), ("Sampai bawah balik", 13.95)]),
    dict(kind="icon", start=14.65, end=17.40, kicker="04 · MUDAH", title="Lagi *senang*", icon="bolt"),
]
RAIL = dict(start=1.80, end=17.40, steps=[(1.80, "Simpan"), (9.25, "Besar"), (10.45, "Zip"), (14.65, "Senang")])
CTA = dict(start=17.40, button_at=21.00, button="Tekan *beg kuning*",
           items=["Simpan bantal, selimut", "Size besar", "Zip keliling", "Pemegang sangat kuat"])
