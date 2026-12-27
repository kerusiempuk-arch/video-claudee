# Soldering Iron Portable (tanpa wayar, 3 tahap) (Drive 1K1QSMwmJUOTgi9Wmv8rg4MMvMyZKD7-Q)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)

# --- potongan (build.py), masa ikut video ASAL
REMOVE = [
    (0.00, 0.32),    # senyap di awal
    (4.20, 5.70),    # "aa ni"
    (16.58, 16.86),  # "aa" sebelum "senang"
    (20.16, 21.30),  # "okey"
    (23.10, 23.68),  # "aa"
    (31.42, 32.03),  # "okey" sebelum "paling panas"
    (32.86, 33.80),  # "haa"
    (38.42, 39.40),  # "aa ni"
    (40.60, 41.22),  # "okey"
    (45.24, 46.50),  # "okey"
    (52.62, 54.66),  # "aa"
]
SRC_END = 67.38
TAIL = 1.2

# --- overlay (build.py), masa ikut video SELEPAS dipotong
END = 52.92
# Muka rendah (duduk, dagu sampai ~910 px) → kapsyen di dada, 900. Masa CTA kapsyen balik ke 655 supaya tak
# bertindih senarai ✓ (top 760). Nilai ini masuk terus ke CSS `.cap { top: …px }`, jadi peraturan kedua untuk kapsyen CTA.
_CTA_CAPS = "#cp35, #cp36, #cp37"   # 3 kumpulan kapsyen terakhir
CAPTION_Y = ("900px; width: 840px; height: 110px; z-index: 1; display: flex; align-items: center; justify-content: center; } "
             + _CTA_CAPS + " { top: 655")

CAPTIONS = [
    (1.62, [("Nak", 0.04, ""), ("solder", 0.28, "box"), ("barang-barang", 0.72, "")]),
    (2.62, [("elektronik,", 1.66, "serif")]),
    (3.98, [("papan-papan", 2.68, ""), ("litar.", 3.30, "box")]),
    (5.38, [("Lagi senang,", 4.03, ""), ("lagi", 4.70, ""), ("memudahkan.", 4.94, "serif")]),
    (7.50, [("Soldering iron", 5.45, ""), ("portable.", 6.87, "box")]),
    (9.10, [("Tak payah", 7.60, "box"), ("nak", 8.10, ""), ("sambung wayar,", 8.42, "")]),
    (11.85, [("nak tarik", 9.17, ""), ("kabel wayar", 9.94, ""), ("apa semua.", 10.64, "")]),
    (13.06, [("Jadinya", 11.90, ""), ("buat kerja", 12.79, "")]),
    (14.22, [("tak berserabut.", 13.12, "box")]),
    (15.22, [("Senang", 14.27, "box"), ("saja", 14.65, ""), ("simpan,", 14.95, "")]),
    (16.82, [("sebatang", 15.24, "serif"), ("macam ni", 16.05, ""), ("ya,", 16.62, "")]),
    (17.60, [("macam", 16.87, ""), ("pen.", 17.31, "box")]),
    (19.35, [("Ada", 17.69, ""), ("3 tahap", 18.02, "box"), ("kepanasan.", 18.60, "")]),
    (21.30, [("Yang hijau,", 19.43, "box"), ("yang paling low.", 20.38, "")]),
    (22.86, [("Yang biru,", 21.42, "box"), ("pertengahan", 22.38, "")]),
    (24.22, [("ataupun medium.", 22.90, "")]),
    (25.46, [("Yang merah", 24.30, "box"), ("high,", 25.08, "")]),
    (26.30, [("paling panas.", 25.50, "serif")]),
    (28.36, [("Nak", 26.38, ""), ("repair", 26.82, "box"), ("alat elektronik,", 27.15, "")]),
    (29.74, [("papan litar,", 28.42, "box"), ("mainan anak", 28.94, "")]),
    (30.70, [("apa semua,", 29.78, "")]),
    (31.88, [("senang", 30.79, "serif"), ("nak guna.", 31.10, "")]),
    (33.18, [("Dia bagi sekali", 31.95, ""), ("satu set", 32.62, "box")]),
    (34.38, [("dengan box,", 33.22, "")]),
    (35.90, [("dengan", 34.45, ""), ("kotak dia", 34.75, "box"), ("macam ni.", 35.15, "")]),
    (37.48, [("Ini dia", 35.98, ""), ("lingkaran", 36.28, ""), ("timah,", 36.80, "box")]),
    (38.60, [("stand,", 37.54, "box"), ("dan", 38.20, "")]),
    (39.82, [("tempat", 38.71, ""), ("kita nak", 38.95, ""), ("cuci dia,", 39.28, "box")]),
    (41.00, [("tapak", 39.88, ""), ("dia tu.", 40.35, "")]),
    (41.94, [("Kabel", 41.08, "box"), ("dia.", 41.45, "")]),
    (43.55, [("Dah", 42.02, ""), ("berserta", 42.28, ""), ("dengan", 42.75, "")]),
    (45.00, [("buku manual", 43.62, "box"), ("dia.", 44.30, "")]),
    (46.45, [("Dah ada", 45.08, ""), ("kotak", 45.44, "box"), ("sekali,", 45.72, "")]),
    (48.18, [("nak simpan", 46.52, ""), ("lagi", 47.12, ""), ("kemas,", 47.65, "serif")]),
    (49.38, [("lagi", 48.22, ""), ("tersusun.", 48.50, "serif")]),
    (50.42, [("Berminat", 49.44, ""), ("dengan", 49.90, "")]),
    (51.32, [("soldering iron", 50.42, "box"), ("ni,", 51.05, "")]),
    (52.92, [("dapatkan di", 51.33, ""), ("beg kuning.", 51.85, "box")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **soldering iron portable**", x=350, y=1330)
CARDS = [
    dict(kind="check", start=4.03, end=14.15, kicker="01 · PORTABLE", title="Tak payah *wayar*",
         items=[("Lagi senang & mudah", 4.75), ("Tak payah sambung wayar", 8.42), ("Kerja tak berserabut", 13.12)]),
    dict(kind="icon", start=14.27, end=17.60, kicker="02 · SEBATANG", title="Macam *pen*", icon="star"),
    dict(kind="check", start=17.69, end=26.28, kicker="03 · 3 TAHAP", title="Tahap *kepanasan*",
         items=[("Hijau – low", 20.38), ("Biru – medium", 22.38), ("Merah – high", 25.08)]),
    dict(kind="check", start=26.38, end=31.85, kicker="04 · REPAIR", title="Senang nak *guna*",
         items=[("Alat elektronik", 27.15), ("Papan litar", 28.42), ("Mainan anak", 28.94)]),
    dict(kind="check", start=31.95, end=41.92, kicker="05 · SATU SET", title="Lengkap *satu set*",
         items=[("Lingkaran timah", 36.28), ("Stand & tempat cuci", 37.54), ("Kabel", 41.08)]),
    dict(kind="check", start=42.02, end=49.15, kicker="06 · SIMPAN", title="Lagi *kemas*",
         items=[("Buku manual", 43.62), ("Kotak sekali", 45.44), ("Lagi tersusun", 48.22)]),
]
RAIL = dict(start=4.03, end=49.15, steps=[(4.03, "Portable"), (14.27, "Macam pen"), (17.69, "3 tahap"),
                                         (26.38, "Repair"), (31.95, "Satu set"), (42.02, "Simpan kemas")])
CTA = dict(start=49.25, button_at=50.7, button="Tekan *beg kuning*",
           items=["Tak payah wayar", "3 tahap kepanasan", "Lengkap satu set"])
# Cover: python3 -I tools/cover/make_cover.py $W/raw.mp4 37.5 $W/cover.png --style 2 --kicker "tanpa wayar · 3 tahap panas" \
#   --title "Soldering Iron *Portable*" --pills "Macam pen,Siap timah,Lengkap satu set" --y 1450
