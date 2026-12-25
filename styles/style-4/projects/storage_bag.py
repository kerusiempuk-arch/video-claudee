# Storage Bag 3 pieces (Drive 1ECqlv_nGIeV7f1OwjOpM49q7K38N7jYX) – produk serupa: style-2 storage_bag.py (branch elegant-euler, Drive lain)
# botol berjenama di rak kiri bawah dikaburkan dahulu: projects/storage_bag_assets/blur_rak.py <raw> <raw_b> <check.jpg> → build + cover guna raw_b.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (13.82, 14.68),  # jeda + "haa"
    (15.30, 15.64),  # jeda "kita … nak"
    (18.97, 19.48),  # "haa" sebelum "ada tangkai"
    (28.04, 30.12),  # "harga memang sangat…" tergantung → simpan ayat lengkap seterusnya
    (32.74, 33.14),  # bunyi beg bergesel antara "dengan" dan "storage"
]
SRC_END = 35.94
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.5
PUNCH_Y = 0.25
BRIGHTEN = dict(shadows=0.30, blacks=0.08)   # dinding cerah, baju/rak gelap → cerahkan bahagian gelap sahaja

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 30.91
HEAD_Y = 800          # dada bawah corak kuning baju (dinding hijau lime di atas kepala)
LABEL_Y = 46
CAPTION_Y = 1640
CAPTION_PILL = True   # beg coklat cerah
PHOTO = dict(file="styles/style-4/projects/storage_bag_assets/photo.jpg")   # bingkai 15.8 s, dicerahkan
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.30, [("Storage", 0.12, True), ("bag", 0.74, True)]),
    (2.02, [("Tengok,", 1.38, False), ("sekali", 1.80, False)]),
    (3.60, [("aku dapat", 2.04, False), ("3", 2.70, True), ("pieces", 3.10, True)]),
    (4.56, [("Ini", 3.68, False), ("2", 3.86, True), ("pieces", 4.06, True)]),
    (5.80, [("ini", 4.68, False), ("1", 4.80, True), ("piece", 5.02, True)]),
    (6.62, [("Senang", 5.95, True)]),
    (7.66, [("Nak", 6.68, False), ("balik", 6.82, False), ("kampung", 7.04, True)]),
    (8.86, [("letak", 7.72, False), ("pakaian", 7.96, True), ("anak-anak", 8.46, True)]),
    (9.66, [("dalam", 8.88, False), ("ni", 9.14, False)]),
    (11.08, [("letak", 9.74, False), ("dalam", 10.00, False), ("kereta", 10.24, True)]),
    (12.54, [("Jadinya", 11.18, False), ("lebih", 11.56, False), ("kemas", 12.06, True)]),
    (13.58, [("lebih", 12.60, False), ("tersusun", 12.84, True)]),
    (14.92, [("Kita", 13.66, False), ("nak", 13.96, False), ("simpan", 14.42, True)]),
    (16.12, [("bag ni", 14.98, False), ("pun", 15.32, False), ("senang", 15.46, True)]),
    (17.44, [("just kita", 16.18, False), ("lipat", 16.62, True), ("saja", 17.04, False)]),
    (19.16, [("Ada", 17.52, False), ("tangkai", 17.74, True), ("kanan", 18.20, False), ("dan kiri", 18.52, False)]),
    (20.24, [("Zip", 19.24, True), ("pun", 19.54, False), ("ada", 19.62, False), ("dua", 19.80, True)]),
    (21.32, [("kanan", 20.30, False), ("dan", 20.58, False), ("kiri", 20.72, False)]),
    (22.52, [("Jadinya", 21.38, False), ("bukaan", 21.66, True), ("dia", 22.16, False)]),
    (23.72, [("jadinya", 22.56, False), ("kita nak", 22.92, False), ("buka", 23.36, True)]),
    (24.36, [("lagi", 23.76, False), ("senang", 23.94, True)]),
    (25.38, [("lagi", 24.38, False), ("memudahkan", 24.62, True)]),
    (27.34, [("Harga", 25.42, False), ("memang sangat", 25.96, False), ("berbaloi", 26.46, True)]),
]
HOOK = dict(end=3.62, x=40, y=560, kicker="Beg simpanan serbaguna", title="Storage Bag.", title_at=0.20,
            sub=[(G(("Sekali dapat ", False), ("3 pieces", True), (".", False)), 2.10)])
LABELS = [
    (3.68, 5.80, "3 pieces"),
    (6.68, 11.08, "sesuai untuk"),
]
HEADLINES = [
    (6.70, 7.66, G(("Balik ", False), ("kampung", True), (" ✓", True))),
    (7.72, 9.66, G(("Pakaian ", False), ("anak", True), (" ✓", True))),
    (9.74, 11.08, G(("Dalam ", False), ("kereta", True), (" ✓", True))),
    (11.56, 12.54, G(("Lebih ", False), ("kemas.", True))),
    (12.60, 13.60, G(("Lebih ", False), ("tersusun.", True))),
    (16.18, 17.40, G(("Lipat ", False), ("saja.", True))),
    (22.60, 25.36, G(("Lagi ", False), ("senang buka.", True))),
    (25.44, 27.34, G(("Sangat ", False), ("berbaloi.", True))),
]
PANELS = [
    dict(start=17.46, end=21.60, label="ciri beg", title=("Lagi", "memudahkan."),
         items=[(17.74, "01", G(("Tangkai ", False), ("kanan & kiri", True))), (19.24, "02", G(("Zip ada ", False), ("dua", True))),
                (20.30, "03", G(("Zip ", False), ("kanan & kiri", True)))]),
]
CTA = dict(at=27.38, y=1150, kicker="SEKALI DAPAT 3 PIECES", name=[G(("Storage", False)), G(("Bag", True))],
           desc=G(("Senang lipat. ", False), ("Harga berbaloi", True), (".", False)),
           button="Tekan beg kuning", button_at=28.0, photo_y=50)
COVERS = [  # at = masa ASAL
    dict(at=11.5, y=1180, label="storage bag", kicker="Sekali dapat 3 pieces", name=[G(("Storage", False)), G(("Bag", True))],
         points=[G(("Zip & tangkai ", False), ("kanan kiri", True))]),
    dict(at=33.6, y=1180, label="senang lipat", kicker="Lebih kemas & tersusun", name=[G(("Storage", False)), G(("Bag", True))],
         points=[G(("Harga ", False), ("sangat berbaloi", True))]),
]
