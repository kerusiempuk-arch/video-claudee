# Tai Chi Wellness Patch, 1 pack 5 patch (Drive 14kSiW0bZDUaGv9x8u6a1vNpnPRqvc07P)
# Produk sama pernah diedit: styles/style-1/projects/taichi_patch.py, styles/style-4/projects/taichi_patch.py & taichi_patch_kebun.py (video lain)
REMOVE = [
    (0.0, 0.40),      # senyap sebelum "Tai Chi"
    (2.10, 2.62),     # "aa" selepas "Patch"
    (5.62, 6.64),     # "aa, ni" selepas "semua"
    (11.04, 11.49),   # "okey" sebelum "ataupun"
    (12.12, 12.575),  # "aa" melekat depan "belah"
    (14.22, 14.945),  # "okey, aa" sebelum "buka"
    (25.72, 26.595),  # "okey, aa" sebelum "mana"
    (31.345, 31.585), # "okey" sebelum "cuba"
]
SRC_END = 39.05
TAIL = 1.2
AUDIO_END = 38.40
END = 32.30
CAPTION_Y = 1330      # patch dipegang bawah dagu (~600-1250) hampir sepanjang video -> kapsyen bawah produk
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (0.60, [("Tai Chi", 0.07, "")]),
    (1.80, [("Wellness", 0.62, ""), ("Patch,", 1.42, "box")]),
    (2.92, [("satu", 1.88, ""), ("pack", 2.26, "box"), ("ni,", 2.48, "")]),
    (4.68, [("dia ada", 2.95, ""), ("5 patch", 3.45, "box"), ("semua.", 4.12, "")]),
    (5.95, [("Cara", 4.73, ""), ("nak", 5.10, ""), ("pakai", 5.25, "serif"), ("dia,", 5.60, "")]),
    (7.00, [("kita", 6.00, ""), ("tampal", 6.35, "box")]),
    (8.84, [("pada", 7.05, ""), ("pinggang", 7.30, "box"), ("kat belakang", 7.90, ""), ("ni,", 8.55, "")]),
    (10.24, [("ataupun", 8.88, ""), ("belah", 9.46, ""), ("depan,", 9.75, "serif")]),
    (11.11, [("bawah", 10.29, ""), ("pusat.", 10.70, "box")]),
    (12.30, [("Buka", 11.15, ""), ("dia punya", 11.50, ""), ("pelekat", 11.92, "box")]),
    (13.55, [("dan", 12.35, ""), ("kita", 12.60, ""), ("tampal.", 12.90, "box")]),
    (15.60, [("Waktu dia,", 13.64, ""), ("sebelum", 14.50, ""), ("tidur,", 15.00, "serif")]),
    (16.86, [("dan", 15.65, ""), ("bangun", 15.95, ""), ("tidur", 16.30, "serif")]),
    (17.80, [("baru", 16.90, ""), ("kita", 17.10, ""), ("buka.", 17.40, "box")]),
    (18.76, [("Satu", 17.85, ""), ("pieces", 18.20, "box"), ("ni,", 18.55, "")]),
    (20.66, [("kita boleh", 18.80, ""), ("guna", 19.40, ""), ("berulang kali.", 19.75, "box")]),
    (22.88, [("Mana yang", 20.70, ""), ("rasa", 21.40, ""), ("dah", 21.70, ""), ("lemah badan,", 22.00, "serif")]),
    (23.66, [("selalu", 22.95, ""), ("lesu", 23.22, "serif"), ("tu,", 23.50, "")]),
    (25.10, [("balik", 23.70, ""), ("kerja", 24.05, ""), ("penat-penat,", 24.35, "box")]),
    (26.35, [("cuba", 25.15, ""), ("tampal", 25.50, "box"), ("benda ni.", 25.84, "")]),
    (27.70, [("Harga", 26.45, ""), ("sangat", 26.85, ""), ("murah.", 27.30, "box")]),
    (28.56, [("Berminat", 27.75, ""), ("dengan", 28.20, "")]),
    (30.34, [("Tai Chi", 28.60, ""), ("Wellness", 29.15, ""), ("Patch ni,", 29.86, "box")]),
    (32.30, [("dapatkan", 30.40, ""), ("di", 30.78, ""), ("beg kuning.", 30.92, "serif")]),
]
HOOK = dict(start=0.15, end=1.80, text="review **Tai Chi patch**", x=350, y=1470)

CARDS = [
    dict(kind="check", start=1.86, end=4.68, kicker="DAPAT 1 PACK", title="5 patch *satu pack*",
         items=[("Satu pack", 2.26), ("5 patch semua", 3.45)]),
    dict(kind="check", start=4.68, end=11.10, kicker="01 · CARA PAKAI", title="Tampal *di mana*",
         items=[("Pinggang, kat belakang", 7.30), ("Bawah pusat, belah depan", 10.29)]),
    dict(kind="check", start=11.10, end=13.52, kicker="02 · BUKA", title="Buka & *tampal*",
         items=[("Buka pelekat", 11.20), ("Tampal", 12.90)]),
    dict(kind="check", start=13.52, end=17.82, kicker="03 · WAKTU", title="Sebelum *tidur*",
         items=[("Tampal sebelum tidur", 14.50), ("Bangun tidur, baru buka", 16.30)]),
    dict(kind="check", start=17.82, end=20.68, kicker="04 · JIMAT", title="Guna *berulang kali*",
         items=[("Satu pieces", 18.20), ("Guna berulang kali", 19.75)]),
    dict(kind="check", start=20.68, end=26.35, kicker="05 · SESUAI", title="Rasa *penat*?",
         items=[("Lemah badan", 22.00), ("Selalu lesu", 23.22), ("Balik kerja penat", 24.35)]),
]
RAIL = dict(start=1.86, end=26.35, hide=[(3.85, 4.68), (10.30, 11.10)],  # label kena rambut/telinga
            steps=[(1.86, "5 patch"), (4.68, "Cara pakai"), (11.10, "Buka"),
                                          (13.52, "Waktu"), (17.82, "Jimat"), (20.68, "Sesuai")])
CTA = dict(start=26.35, button_at=30.10, button="Tekan *beg kuning*",
           items=["1 pack ada 5 patch", "Tampal sebelum tidur", "Guna berulang kali", "Harga sangat murah"])
# Cover: python3 -I tools/cover/make_cover.py work/taichi_patch2/raw.mp4 0.84 work/taichi_patch2/cover.png --style 2 \
#   --kicker "1 pack · 5 patch" --title "Tai Chi *Wellness Patch*" --pills "Tampal sebelum tidur,Guna berulang kali" --y 1340
