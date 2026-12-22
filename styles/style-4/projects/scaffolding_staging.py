# Scaffolding / staging (Drive 1yr2FMGdI0kz7xu5AqJfgXkfNCSx9O3A_)
# Label JOTUN pada tong dikaburkan dahulu: .venv-style1/bin/python -I styles/style-4/projects/scaffolding_staging_assets/blur_label.py raw.mp4 raw_blur.mp4 check.jpg
# → raw_blur.mp4 = RAW untuk build.py dan cover.py
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.12, 2.70),    # "okay"
    (5.20, 6.11),    # "okay" + "haa"
    (7.16, 8.16),    # "okay" + "haa dia"
    (14.50, 14.84),  # "haa"
    (17.52, 18.33),  # jeda + "haa"
    (28.36, 28.72),  # "haa"
    (31.42, 32.30),  # bunyi pendek "okay" sebelum "harga"
]
SRC_END = 38.0
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 31.42
# kepala naik turun antara shot, papan perancah di y ~750 → tajuk + kapsyen di bawah papan (dinding kosong)
HEAD_Y = 1250
CAPTION_Y = 1400
LABEL_Y = 46
PHOTO = dict(at=34.6, crop=(0, 460, 800, 608))   # papan + kaki perancah (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
W_ = lambda t, a, g=False: (t, a, g)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.34, [W_("Staging", 0.00, True), W_("ataupun", 0.80)]),
    (2.16, [W_("scaffolding.", 1.34, True)]),
    (3.08, [W_("Aku", 2.20), W_("guna", 2.40), W_("ni", 2.76)]),
    (3.96, [W_("untuk", 3.08), W_("nak", 3.38), W_("mengecat", 3.58, True)]),
    (4.64, [W_("rumah", 3.96, True), W_("aku.", 4.28)]),
    (5.68, [W_("Sangat", 4.70), W_("membantu.", 4.94, True)]),
    (6.60, [W_("Sangat", 5.70), W_("stabil,", 6.02, True)]),
    (7.32, [W_("dia", 6.76), W_("kuat.", 6.90, True)]),
    (7.98, [W_("Lagi", 7.38), W_("satu,", 7.54)]),
    (8.94, [W_("dia", 8.04), W_("ringan", 8.18, True), W_("saja.", 8.56)]),
    (9.70, [W_("Angkat,", 9.16)]),
    (10.84, [W_("nak", 9.72), W_("bawa", 9.86), W_("ke", 10.12), W_("mana-mana,", 10.24, True)]),
    (11.86, [W_("senang.", 11.08, True)]),
    (12.95, [W_("Dia", 11.90), W_("boleh", 11.98), W_("lipat", 12.14, True)]),
    (13.90, [W_("sekiranya", 13.02), W_("kita", 13.50), W_("nak", 13.76)]),
    (14.58, [W_("simpan.", 13.90, True)]),
    (15.46, [W_("Ini", 14.62), W_("ketinggian", 14.78, True), W_("dia,", 15.30)]),
    (16.24, [W_("kaki", 15.48, True), W_("dia", 15.84), W_("ni.", 16.04)]),
    (17.20, [W_("Kita", 16.30), W_("boleh", 16.48), W_("laras", 16.68, True)]),
    (17.90, [W_("nak", 17.24), W_("tinggi", 17.40, True)]),
    (18.90, [W_("ataupun", 17.90), W_("nak", 18.28), W_("rendah.", 18.42, True)]),
    (20.50, [W_("Dia", 19.06), W_("ada", 19.18), W_("empat", 19.38, True), W_("step", 19.68, True), W_("semua.", 19.98)]),
    (21.26, [W_("Bagi", 20.86), W_("yang", 20.98), W_("tengah,", 21.10)]),
    (22.04, [W_("dia", 21.30), W_("ada", 21.42), W_("dawai", 21.56, True)]),
    (22.98, [W_("untuk", 22.04), W_("supaya", 22.42)]),
    (23.74, [W_("lebih", 22.98), W_("stabil.", 23.26, True)]),
    (24.48, [W_("Ini", 23.78), W_("pun", 23.90), W_("ada", 23.98), W_("juga,", 24.14)]),
    (25.90, [W_("besi", 24.50), W_("penyangga", 24.84, True), W_("dia", 25.34), W_("ni.", 25.56)]),
    (27.52, [W_("Harga", 26.32), W_("sangat", 26.58), W_("murah,", 26.92, True)]),
    (28.98, [W_("barang", 27.58), W_("sangat", 27.94), W_("berkualiti.", 28.26, True)]),
]
HOOK = dict(end=3.50, x=40, y=930, kicker="Staging ataupun", title="Scaffolding.", title_at=0.30,
            sub=[(G(("Untuk ", False), ("mengecat", True), (" rumah", False)), 2.20)])
LABELS = [  # (mula, tamat, teks)
    (4.70, 11.86, "kelebihan"),
    (11.90, 14.58, "simpan"),
    (14.62, 20.60, "ketinggian"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.70, 5.66, G(("Sangat ", False), ("membantu.", True))),
    (5.70, 6.72, G(("Sangat ", False), ("stabil", True), (" ✓", False))),
    (6.76, 7.98, G(("Dia ", False), ("kuat", True), (" ✓", False))),
    (8.04, 9.68, G(("Ringan", True), (" saja ✓", False))),
    (9.72, 11.86, G(("Senang ", False), ("dibawa", True), (" ✓", False))),
    (11.90, 14.58, G(("Boleh ", False), ("lipat.", True))),
    (14.62, 17.20, G(("Kaki boleh ", False), ("laras.", True))),
    (17.24, 17.88, G(("Nak ", False), ("tinggi", True), (" ✓", False))),
    (17.90, 19.02, G(("Nak ", False), ("rendah", True), (" ✓", False))),
    (19.06, 20.60, G(("Ada ", False), ("4 step.", True))),
    (26.32, 27.52, G(("Sangat ", False), ("murah.", True))),
    (27.58, 28.98, G(("Sangat ", False), ("berkualiti.", True))),
]
PANELS = [
    dict(start=20.86, end=26.20, label="scaffolding", title=("Bahagian", "tengah."),
         items=[(21.56, "01", G(("Ada ", False), ("dawai", True))),
                (22.98, "02", G(("Lebih ", False), ("stabil", True))),
                (24.50, "03", G(("Besi ", False), ("penyangga", True)))]),
]
CTA = dict(at=28.98, y=1150, kicker="STABIL & RINGAN", name=[G(("Scaffolding", False)), G(("Lipat", True))],
           desc=G(("Kaki boleh laras, ", False), ("4 step", True), (".", False)),
           button="Tekan beg kuning", button_at=29.25)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=34.6, label="staging", kicker="Stabil & ringan", name=[G(("Scaffolding", False)), G(("Lipat", True))],
         points=[G(("Kaki boleh ", False), ("laras", True)), G(("Boleh ", False), ("lipat", True))]),
    dict(at=0.3, label="scaffolding", kicker="Untuk mengecat rumah", name=[G(("Scaffolding", False)), G(("Lipat", True))],
         points=[G(("Sangat ", False), ("stabil", True)), G(("Senang ", False), ("dibawa", True))]),
]
