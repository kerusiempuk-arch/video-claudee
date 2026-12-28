# Power bank GOJODOQ 10000 mAh (Drive 1oFaKAJE7dfrwZjuu1a09yW5lI6ewLL-L)
# Cover: make_cover.py raw.mp4 2.9 cover.png --style 2 --kicker "10,000 mAh · Type-C & iOS" --title "GOJODOQ *power bank*" --pills "Tak panas,4 warna" --y 1330
REMOVE = [
    (2.24, 2.80),    # "aa ni" selepas "power bank"
    (5.02, 5.42),    # "okay"
    (7.72, 8.34),    # "okay, aa"
    (12.08, 12.28),  # "okay" sebelum "dia tak panas"
    (13.14, 14.72),  # "okay, nak cas telefon" (ambilan pertama, diulang)
    (16.64, 16.95),  # "okay"
    (19.75, 20.65),  # "okay"
]
SRC_END = 27.80
TAIL = 1.2
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}   # muka gelap di tengah video, produk putih (exposure rendah)

# --- overlay, masa ikut video SELEPAS dipotong
END = 21.46
CAPTION_Y = 655
CAPTION_YS = [(0, 1080), (2.10, 655), (5.35, 790), (6.17, 655)]   # mula: produk dipegang paras dada -> caption di riba
CAPTIONS = [
    (1.33, [("Kalau", 0.30, ""), ("korang", 0.56, ""), ("tengah", 0.80, ""), ("cari", 1.05, "")]),
    (2.10, [("power bank,", 1.33, "box")]),
    (3.00, [("aku", 2.10, ""), ("cadangkan", 2.25, "serif")]),
    (4.30, [("daripada", 3.00, ""), ("Gojodoq.", 3.55, "box")]),
    (5.35, [("Dia", 4.32, ""), ("punya", 4.50, ""), ("power,", 4.75, "serif")]),
    (6.17, [("10 ribu", 5.35, "box"), ("mAh,", 5.80, "box")]),
    (7.25, [("warna", 6.19, ""), ("putih,", 6.60, "serif")]),
    (7.98, [("warna", 7.25, ""), ("pink,", 7.62, "serif")]),
    (8.80, [("warna", 7.98, ""), ("purple,", 8.30, "serif")]),
    (9.60, [("warna", 8.80, ""), ("hitam.", 9.15, "serif")]),
    (10.50, [("Dia", 9.62, ""), ("tak", 9.83, ""), ("panas,", 9.98, "box")]),
    (11.70, [("nak", 10.54, ""), ("cas", 10.78, ""), ("telefon", 10.97, "")]),
    (12.38, [("pun", 11.72, ""), ("lebih", 11.82, ""), ("selamat.", 12.01, "serif")]),
    (13.38, [("Dia", 12.40, ""), ("ada", 12.50, ""), ("dua", 12.67, "box"), ("jenis,", 12.88, "")]),
    (14.78, [("Type-C", 13.40, "box"), ("dan", 13.95, ""), ("iOS.", 14.15, "box")]),
    (15.60, [("Sangat", 14.80, ""), ("senang,", 15.12, "serif")]),
    (16.52, [("design", 15.60, ""), ("pun", 16.08, "")]),
    (17.46, [("sangat", 16.54, ""), ("menarik.", 16.85, "serif")]),
    (18.20, [("Berminat", 17.48, ""), ("dengan", 17.88, "")]),
    (18.80, [("power bank", 18.20, "box")]),
    (20.25, [("daripada", 18.80, ""), ("Gojodoq", 19.30, "box"), ("ni,", 19.76, "")]),
    (21.46, [("klik", 20.27, ""), ("beg kuning.", 20.45, "serif")]),
]
HOOK = dict(start=0.15, end=3.4, text="review **GOJODOQ power bank**", x=350, y=1360)
CARDS = [
    dict(kind="icon", start=4.30, end=6.17, kicker="01 · KUASA", title="10,000 *mAh*", icon="bolt"),
    dict(kind="check", start=6.17, end=9.60, kicker="02 · WARNA", title="Ada *4 warna*",
         items=[("Putih", 6.60), ("Pink", 7.62), ("Purple", 8.30), ("Hitam", 9.15)]),
    dict(kind="check", start=9.60, end=12.38, kicker="03 · SELAMAT", title="Lebih *selamat*",
         items=[("Tak panas", 9.98), ("Cas telefon lebih selamat", 12.01)]),
    dict(kind="check", start=12.38, end=14.78, kicker="04 · JENIS", title="Ada *dua jenis*",
         items=[("Type-C", 13.40), ("iOS", 14.15)]),
    dict(kind="check", start=14.78, end=17.46, kicker="05 · DESIGN", title="Sangat *menarik*",
         items=[("Sangat senang", 15.12), ("Design menarik", 16.85)]),
]
RAIL = dict(side="right", start=4.30, end=17.46, steps=[(4.30, "Kuasa"), (6.17, "Warna"), (9.60, "Selamat"), (12.38, "Jenis"), (14.78, "Design")])
CTA = dict(start=17.46, button_at=19.20, button="Tekan *beg kuning*",
           items=["10,000 mAh", "Type-C & iOS", "Pilihan 4 warna"])
