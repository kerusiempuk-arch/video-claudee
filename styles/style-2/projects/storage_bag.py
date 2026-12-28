# Storage bag / beg simpanan besar 3 pieces "Good Luck" (Drive 1Y5dPMFmBAJHzWxCmNlU0sZGTh_hkHWWm)
# Bina: python3 -I styles/style-2/build.py work/baru/raw.mp4 styles/style-2/projects/storage_bag.py work/baru/hf
REMOVE = [
    (3.10, 3.56),    # "aa/ia" sebelum "sangat besar"
    (4.45, 4.95),    # "aa" sebelum "nak susun"
    (7.80, 8.58),    # "aa" sebelum "toto"
    (14.27, 15.07),  # "aa ni" sebelum "zip dia"
    (16.58, 16.86),  # "aa" sebelum "keliling"
    (18.12, 18.60),  # "o(key)" sebelum "kita buka"
    (20.20, 21.38),  # "okey" sebelum "kanan"
    (22.55, 23.62),  # "okey" + "ke" sebelum "buka dia"
    (25.09, 25.33),  # "aa" sebelum "kita boleh"
    (30.38, 30.70), # "aa" sebelum "letak"
    (32.80, 33.20),  # "aa" sebelum "lebih senang"
]
SRC_END = 41.35
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}  # purata 111, tapi bahagian zip/buka ~90–95 (muka gelap)
# --- overlay, masa ikut video SELEPAS dipotong
END = 33.82
CAPTION_YS = [(0, 655), (5.1, 770), (8.8, 655)]   # dagu turun masa susun selimut/bantal/toto
CAPTIONS = [
    (1.09, [("Storage", 0.36, ""), ("bag,", 0.74, "box")]),
    (2.08, [("sekali", 1.09, ""), ("aku", 1.47, ""), ("dapat", 1.77, "")]),
    (3.18, [("3", 2.08, ""), ("pieces.", 2.54, "box")]),
    (3.97, [("Sangat", 3.18, ""), ("besar.", 3.52, "serif")]),
    (5.1, [("Nak", 3.97, ""), ("susun", 4.18, "")]),
    (6.18, [("selimut", 5.1, "box"), ("ke,", 5.64, "")]),
    (6.93, [("bantal", 6.18, "box"), ("ke,", 6.49, "")]),
    (7.99, [("toto", 6.93, "box"), ("ke,", 7.56, "")]),
    (8.8, [("ataupun", 7.99, ""), ("apa-apa", 8.37, "")]),
    (9.76, [("barang", 8.8, ""), ("yang", 9.14, ""), ("besar", 9.32, "serif")]),
    (10.5, [("kat", 9.76, ""), ("rumah", 9.9, ""), ("tu,", 10.23, "")]),
    (11.41, [("letak", 10.5, ""), ("dalam", 10.82, ""), ("ni,", 11.1, "")]),
    (12.36, [("lagi", 11.41, ""), ("kemas.", 11.71, "serif")]),
    (13.82, [("Zip", 12.36, "box"), ("dia", 12.64, ""), ("ada", 13.14, ""), ("dua,", 13.4, "")]),
    (15.04, [("keliling", 13.82, "serif"), ("macam", 14.27, ""), ("ni.", 14.57, "")]),
    (15.89, [("Kita", 15.04, ""), ("buka", 15.24, ""), ("saja", 15.54, "")]),
    (16.52, [("zip", 15.89, "box"), ("ni.", 16.14, "")]),
    (17.65, [("Kanan", 16.52, ""), ("dan", 16.95, ""), ("kiri.", 17.13, "serif")]),
    (19.16, [("Buka", 17.65, ""), ("dia", 17.87, ""), ("penuh", 18.18, "box"), ("macam ni.", 18.53, "")]),
    (19.89, [("Kita", 19.16, ""), ("boleh", 19.29, ""), ("simpan", 19.55, "")]),
    (21.16, [("barang", 19.89, "box"), ("kat", 20.24, ""), ("dalam", 20.39, ""), ("ni.", 20.69, "")]),
    (22.18, [("Dia", 21.16, ""), ("pun", 21.37, ""), ("tebal.", 21.52, "serif")]),
    (23.12, [("Ataupun", 22.18, ""), ("nak", 22.62, ""), ("bawa", 22.82, "")]),
    (24.05, [("balik", 23.12, ""), ("kampung,", 23.44, "box")]),
    (24.75, [("letak", 24.05, ""), ("pakaian", 24.43, "box")]),
    (26.15, [("anak-anak", 24.75, ""), ("banyak-banyak,", 25.45, "serif")]),
    (26.95, [("lebih", 26.15, ""), ("senang,", 26.51, "box")]),
    (28.15, [("lebih", 26.95, ""), ("memudahkan.", 27.25, "serif")]),
    (29.12, [("Siap", 28.15, ""), ("ada", 28.44, ""), ("tangkai", 28.64, "box")]),
    (30.43, [("kanan", 29.12, ""), ("dan", 29.54, ""), ("kiri.", 29.88, "serif")]),
    (31.45, [("Berminat", 30.43, ""), ("dengan", 30.79, "")]),
    (32.33, [("storage", 31.45, ""), ("bag", 31.76, "box"), ("ni,", 32.0, "")]),
    (32.77, [("dapatkan", 32.33, ""), ("di", 32.62, "")]),
    (33.82, [("beg kuning.", 32.77, "box")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **storage bag**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.15, end=3.97, kicker="DAPAT SEKALI", title="3 pieces *besar*",
         items=[("Storage bag", 0.74), ("3 pieces", 2.54), ("Sangat besar", 3.52)]),
    dict(kind="check", start=3.97, end=12.29, kicker="01 · SIMPAN", title="Lagi *kemas*",
         items=[("Selimut", 5.1), ("Bantal", 6.18), ("Toto", 6.93), ("Barang besar", 9.32)]),
    dict(kind="check", start=12.29, end=17.65, kicker="02 · ZIP", title="Zip ada *dua*",
         items=[("Ada dua zip", 13.4), ("Keliling", 13.82), ("Kanan dan kiri", 17.13)]),
    dict(kind="check", start=17.65, end=21.09, kicker="03 · BUKA", title="Buka *penuh*",
         items=[("Buka penuh", 18.18), ("Simpan barang", 19.89)]),
    dict(kind="icon", start=21.09, end=22.76, kicker="04 · TEBAL", title="Dia pun *tebal*", icon="shield"),
    dict(kind="check", start=22.76, end=28.09, kicker="05 · BALIK KAMPUNG", title="Lebih *senang*",
         items=[("Pakaian anak-anak", 24.75), ("Banyak-banyak", 25.45), ("Lebih senang", 26.51)]),
]
RAIL = dict(start=0.15, end=28.09, side="right", steps=[(0.15, "3 pieces"), (3.97, "Simpan"), (12.29, "Zip"),
                                          (17.65, "Buka"), (21.09, "Tebal"), (22.76, "Kampung")])
CTA = dict(start=28.09, button_at=32.33, button="Tekan *beg kuning*",
           items=["Dapat 3 pieces", "Zip dua, keliling", "Tebal & sangat besar", "Tangkai kanan dan kiri"])
# Cover: python3 -I tools/cover/make_cover.py work/baru/raw.mp4 7.4 work/baru/cover.png --style 2 --kicker "3 pieces · saiz besar" --title "Storage *bag*" --pills "Zip dua,Tebal" --y 660 --bright 0.08
