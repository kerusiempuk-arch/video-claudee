# Storage Bag 3 pieces (Drive 1ECqlv_nGIeV7f1OwjOpM49q7K38N7jYX) – produk serupa: style-2 storage_bag.py (branch elegant-euler, Drive lain)
# botol berjenama di rak kiri bawah dikaburkan dahulu: projects/storage_bag_assets/blur_rak.py <raw> <raw_b> <check.jpg> → build + cover guna raw_b.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.60, 6.45),    # "senang" (owner minta buang)
    (13.82, 15.96),  # "haa" + "kita nak" (owner minta buang)
    (18.97, 19.48),  # "haa" sebelum "ada tangkai"
    (23.22, 24.90),  # "jadinya bukaan dia" (owner minta buang)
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
END = 28.02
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
    (5.58, [("ini", 4.68, False), ("1", 4.80, True), ("piece", 5.02, True)]),
    (6.81, [("Nak", 5.83, False), ("balik", 5.97, False), ("kampung", 6.19, True)]),
    (8.01, [("letak", 6.87, False), ("pakaian", 7.11, True), ("anak-anak", 7.61, True)]),
    (8.81, [("dalam", 8.03, False), ("ni", 8.29, False)]),
    (10.23, [("letak", 8.89, False), ("dalam", 9.15, False), ("kereta", 9.39, True)]),
    (11.69, [("Jadinya", 10.33, False), ("lebih", 10.71, False), ("kemas", 11.21, True)]),
    (12.73, [("lebih", 11.75, False), ("tersusun", 11.99, True)]),
    (13.23, [("simpan", 12.73, True)]),
    (14.43, [("bag ni", 13.29, False), ("pun", 13.63, False), ("senang", 13.77, True)]),
    (15.75, [("just kita", 14.49, False), ("lipat", 14.93, True), ("saja", 15.35, False)]),
    (17.47, [("Ada", 15.83, False), ("tangkai", 16.05, True), ("kanan", 16.51, False), ("dan kiri", 16.83, False)]),
    (18.55, [("Zip", 17.55, True), ("pun", 17.85, False), ("ada", 17.93, False), ("dua", 18.11, True)]),
    (19.43, [("kanan", 18.61, False), ("dan", 18.89, False), ("kiri", 19.03, False)]),
    (20.83, [("jadinya", 19.67, False), ("kita nak", 20.03, False), ("buka", 20.47, True)]),
    (21.47, [("lagi", 20.87, False), ("senang", 21.05, True)]),
    (22.49, [("lagi", 21.49, False), ("memudahkan", 21.73, True)]),
    (24.45, [("Harga", 22.53, False), ("memang sangat", 23.07, False), ("berbaloi", 23.57, True)]),
]
HOOK = dict(end=3.62, x=40, y=560, kicker="Beg simpanan", title="Storage Bag.", title_at=0.20,
            sub=[(G(("Sekali dapat ", False), ("3 pieces", True), (".", False)), 2.10)])
LABELS = [
    (3.68, 5.58, "3 pieces"),
    (5.83, 10.23, "sesuai untuk"),
]
HEADLINES = [
    (5.85, 6.81, G(("Balik ", False), ("kampung", True), (" ✓", True))),
    (6.87, 8.81, G(("Pakaian ", False), ("anak", True), (" ✓", True))),
    (8.89, 10.23, G(("Dalam ", False), ("kereta", True), (" ✓", True))),
    (10.71, 11.69, G(("Lebih ", False), ("kemas.", True))),
    (11.75, 12.75, G(("Lebih ", False), ("tersusun.", True))),
    (14.49, 15.71, G(("Lipat ", False), ("saja.", True))),
    (19.71, 22.47, G(("Lagi ", False), ("senang buka.", True))),
    (22.55, 24.45, G(("Sangat ", False), ("berbaloi.", True))),
]
PANELS = [
    dict(start=15.77, end=19.50, label="ciri beg", title=("Lagi", "memudahkan."),
         items=[(16.05, "01", G(("Tangkai ", False), ("kanan & kiri", True))), (17.55, "02", G(("Zip ada ", False), ("dua", True))),
                (18.61, "03", G(("Zip ", False), ("kanan & kiri", True)))]),
]
CTA = dict(at=24.49, y=1150, kicker="SEKALI DAPAT 3 PIECES", name=[G(("Storage", False)), G(("Bag", True))],
           desc=G(("Senang lipat. ", False), ("Harga berbaloi", True), (".", False)),
           button="Tekan beg kuning", button_at=25.11, photo_y=50)
COVERS = [  # at = masa ASAL
    dict(at=11.5, y=1180, label="storage bag", kicker="Sekali dapat 3 pieces", name=[G(("Storage", False)), G(("Bag", True))],
         points=[G(("Zip & tangkai ", False), ("kanan kiri", True))]),
    dict(at=33.6, y=1180, label="senang lipat", kicker="Lebih kemas & tersusun", name=[G(("Storage", False)), G(("Bag", True))],
         points=[G(("Harga ", False), ("sangat berbaloi", True))]),
]
