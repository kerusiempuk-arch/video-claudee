# Aluminium Foil Dapur (Drive 1hruB1EJ06qdf7ovn3QYwBP4-af-Q0kpx) — Style 4
# Bina: python3 -I styles/style-4/build.py work/v1hru/raw.mp4 styles/style-4/projects/aluminium_foil.py work/v1hru/hf
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (12.30, 14.90),  # "Ha, ini aku belum, aku belum buat lagi." (gagap + ayat sampingan)
    (17.62, 19.10),  # okey + bunyi
]
TAIL = 1.5            # video pendek → butang CTA ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.30
HEAD_Y = 165          # banyak ruang atas kepala
LABEL_Y = 46
CAPTION_Y = 1380
PHOTO = dict(at=17.0, crop=(100, 1000, 980, 740))   # gulung foil melintang (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])  – "kat te-betuk ke" tak jelas → tiada kapsyen
    (2.30, [("Aluminium", 0.00, False), ("foil", 0.88, True), ("untuk dapur", 1.24, False)]),
    (3.46, [("Nak", 2.70, False), ("letak", 2.72, False)]),
    (5.06, [("Kat", 4.46, False), ("dinding", 4.70, True)]),
    (6.20, [("bahagian", 5.06, False), ("masak", 5.52, True), ("ke", 6.04, False)]),
    (7.34, [("Sangat", 6.24, False), ("sesuai", 6.60, True)]),
    (8.30, [("Jadinya", 7.48, False), ("kesan", 7.84, False)]),
    (9.60, [("minyak", 8.30, True), ("ke", 8.64, False), ("kotoran ke", 8.78, True)]),
    (10.90, [("Senang", 9.64, True), ("kita nak", 10.00, False), ("cuci", 10.40, True)]),
    (12.04, [("Panjang", 10.98, False), ("satu", 11.38, False), ("gulung ni", 11.68, False)]),
    (13.54, [("lebih kurang", 12.30, False), ("10 meter", 12.76, True)]),
    (15.10, [("Harga", 13.86, False), ("memang sangat", 14.06, False), ("murah", 14.60, True)]),
]
HOOK = dict(end=2.40, x=300, y=30, kicker="Aluminium foil", title="Dapur.", title_at=1.60,
            sub=[(G(("Untuk ", False), ("dapur", True), (".", False)), 1.24)])
LABELS = [  # (mula, tamat, teks)
    (2.70, 7.40, "sesuai untuk"),
    (7.48, 10.90, "kesan kotor"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.70, 5.04, G(("Nak ", False), ("letak", True), (" ✓", False))),
    (5.06, 6.20, G(("Dinding ", False), ("dapur", True), (" ✓", False))),
    (6.24, 7.44, G(("Sangat ", False), ("sesuai.", True))),
    (7.48, 9.62, G(("Minyak? ", False), ("Kotor?", True))),
    (9.64, 10.92, G(("Senang ", False), ("cuci.", True))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=10.98, end=15.12, label="spesifikasi", title=("Panjang", "10 meter."),
         items=[(11.38, "01", G(("Satu ", False), ("gulung", True))),
                (12.76, "02", G(("Lebih kurang ", False), ("10 meter", True))),
                (14.32, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=15.14, y=1150, kicker="UNTUK DAPUR", name=[G(("Aluminium", False)), G(("Foil", True))],
           desc=G(("Panjang ", False), ("10 meter", True), (" · senang cuci.", False)),
           button="Tekan beg kuning", button_at=15.60)
COVERS = [  # at = masa ASAL
    dict(at=17.0, y=1340, label="aluminium foil", kicker="Untuk dapur", name=[G(("Aluminium", False)), G(("Foil", True))],
         points=[G(("Panjang ", False), ("10 meter", True), (" · senang cuci", False))]),
    dict(at=20.0, y=1340, label="dinding dapur", kicker="Kesan minyak?", name=[G(("Aluminium", False)), G(("Foil", True))],
         points=[G(("Senang ", False), ("cuci", True), (" · harga murah", False))]),
]
