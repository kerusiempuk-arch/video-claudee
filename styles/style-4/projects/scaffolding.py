# Scaffolding lipat (Drive 1I0sJstgKqt3_V1JagmvlcdvXAGAX3baF)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.05),    # "aa"
    (1.95, 3.42),    # "okay. aa"
    (10.55, 11.20),  # "aa"
    (15.55, 15.84),  # "aa"
    (34.46, 35.12),  # "dia," gagap
    (35.86, 38.05),  # "dia" + "dia ringan saja" (ulang)
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # (mula, tamat),  # "aa" / "okay" / ayat ulang (simpan ayat pembuka/lengkap)
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 32.74
# kepala di bucu atas frame + perancah tutup dada → tajuk di bawah (atas lantai), hook kiri bawah
HEAD_Y = 1450
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=21.0, crop=(60, 450, 1020, 760))   # perancah penuh (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
W_ = lambda t, a, g=False: (t, a, g)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.00, [W_("Scaffolding.", 0.00, True)]),
    (2.40, [W_("Selain", 1.10), W_("guna", 1.38), W_("benda", 1.76), W_("ni,", 1.98)]),
    (3.55, [W_("untuk", 2.54), W_("nak", 2.68), W_("buat", 2.96), W_("rumah,", 3.16, True)]),
    (4.70, [W_("nak", 3.62), W_("ikat", 3.74), W_("bata,", 3.94, True)]),
    (5.70, [W_("tempat", 4.78), W_("tinggi,", 5.00, True)]),
    (6.36, [W_("kita", 5.74), W_("juga", 5.92), W_("boleh", 6.14)]),
    (7.20, [W_("guna", 6.36), W_("untuk", 6.76), W_("nak", 6.96)]),
    (8.05, [W_("mengecat", 7.20, True), W_("rumah.", 7.52)]),
    (8.70, [W_("Tengok,", 8.12)]),
    (9.90, [W_("naik", 8.72), W_("kat", 8.86), W_("atas", 9.10, True), W_("ni,", 9.36)]),
    (10.84, [W_("nak", 9.92), W_("mengecat", 10.26, True)]),
    (11.72, [W_("kat", 10.84), W_("tempat", 10.98), W_("tinggi.", 11.22)]),
    (12.80, [W_("Dia", 11.74), W_("lebih", 11.86), W_("stabil.", 12.12, True)]),
    (13.90, [W_("Dia", 12.88), W_("ringan", 13.08, True), W_("saja,", 13.38)]),
    (14.80, [W_("tak", 13.92), W_("nak", 14.08), W_("guna,", 14.20)]),
    (15.70, [W_("boleh", 14.84), W_("simpan,", 14.96, True)]),
    (17.00, [W_("kita", 15.78), W_("lipat", 15.98, True), W_("saja.", 16.44)]),
    (17.52, [W_("Nak", 17.06), W_("guna,", 17.18)]),
    (18.24, [W_("kita", 17.56), W_("buka.", 17.74, True)]),
    (19.15, [W_("Bagi", 18.28), W_("kaki", 18.48), W_("ni,", 18.88)]),
    (19.95, [W_("boleh", 19.20), W_("laras,", 19.38, True)]),
    (20.70, [W_("nak", 20.00), W_("tinggi,", 20.14)]),
    (21.45, [W_("nak", 20.76), W_("rendah.", 20.92)]),
    (22.90, [W_("Bahagian", 21.52), W_("tengah", 21.72), W_("ni,", 22.14)]),
    (23.45, [W_("dia", 22.96), W_("ada", 23.18)]),
    (24.60, [W_("tali", 23.48), W_("dawai", 23.92, True), W_("ni.", 24.28)]),
    (26.60, [W_("untuk", 24.62), W_("lagi", 25.36), W_("stabil,", 25.66, True)]),
    (28.10, [W_("setiap", 26.90), W_("lipatan", 27.50)]),
    (28.92, [W_("dia", 28.16), W_("ada", 28.40), W_("lock.", 28.62, True)]),
]
HOOK = dict(end=4.70, x=40, y=1180, kicker="Perancah lipat", title="Scaffolding.", title_at=0.0,
            sub=[(G(("Buat ", False), ("rumah", True), (",", False)), 2.96),
                 (G(("ikat ", False), ("bata", True), (".", False)), 3.74)])
LABELS = [  # (mula, tamat, teks)
    (4.78, 11.70, "boleh guna"),
    (11.74, 21.45, "kelebihan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.78, 7.15, G(("Tempat ", False), ("tinggi", True), (" ✓", False))),
    (7.20, 8.08, G(("Mengecat", True), (" ✓", False))),
    (8.12, 11.70, G(("Naik ", False), ("atas", True), (" ✓", False))),
    (11.74, 12.84, G(("Lebih ", False), ("stabil.", True))),
    (12.88, 15.74, G(("Ringan ", False), ("saja.", True))),
    (15.78, 17.02, G(("Boleh ", False), ("lipat.", True))),
    (17.06, 18.24, G(("Nak guna, ", False), ("buka.", True))),
    (18.28, 21.45, G(("Kaki ", False), ("laras.", True))),
]
PANELS = [
    dict(start=21.52, end=28.95, label="scaffolding", title=("Lebih", "stabil."),
         items=[(21.72, "01", G(("Kaki boleh ", False), ("laras", True))),
                (23.92, "02", G(("Tali ", False), ("dawai", True))),
                (28.62, "03", G(("Setiap lipatan ", False), ("lock", True)))]),
]
CTA = dict(at=28.95, y=1150, kicker="RINGAN & STABIL", name=[G(("Scaffolding", False)), G(("Lipat", True))],
           desc=G(("Kaki boleh laras. ", False), ("Ada lock", True), (".", False)),
           button="Tekan beg kuning", button_at=30.30)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=4.0, label="perancah lipat", kicker="Ringan & stabil", name=[G(("Scaffolding", False)), G(("Lipat", True))],
         points=[G(("Kaki boleh ", False), ("laras", True)), G(("Boleh ", False), ("lipat", True))]),
    dict(at=25.0, label="scaffolding", kicker="Untuk mengecat rumah", name=[G(("Scaffolding", False)), G(("Lipat", True))],
         points=[G(("Setiap lipatan ", False), ("lock", True))]),
]
