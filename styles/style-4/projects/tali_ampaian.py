# Tali Ampaian windproof (Drive 1zHxVllG7O1ASPAd6rVC5U30MZNO-cV4a)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    (0.00, 0.66),    # "haa"
    (13.20, 14.55),  # "haa, ni"
    (22.30, 23.16),  # "haa"
    (24.45, 25.36),  # "okay"
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.32
HEAD_Y = 165
LABEL_Y = 46
PHOTO = dict(at=17.2, crop=(60, 600, 680, 510))   # gegelung tali hijau di tangan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Tali", 0.00, False), ("ampaian,", 0.24, True)]),
    (2.00, [("windproof,", 1.26, True)]),
    (2.90, [("berlubang.", 2.10, True)]),
    (3.95, [("Pakaian", 3.00, False), ("banyak,", 3.22, False)]),
    (5.95, [("dia", 4.06, False), ("tak", 4.40, False), ("menggelongsor.", 5.18, True)]),
    (7.68, [("Berbanding", 6.04, False), ("tali", 6.50, False), ("biasa", 6.78, True), ("ini,", 7.28, False)]),
    (8.55, [("pakaian", 7.74, False), ("banyak,", 7.90, False)]),
    (9.66, [("hanger", 8.62, False), ("akan", 8.88, False), ("merapat", 9.08, True)]),
    (11.15, [("dan", 9.68, False), ("dia", 9.98, False), ("susah", 10.14, False), ("nak", 10.42, False), ("kering.", 10.60, True)]),
    (12.10, [("Contoh,", 11.30, False)]),
    (13.25, [("kalau", 11.96, False), ("belum", 12.14, False), ("pasang", 12.30, True), ("lagi,", 12.72, False)]),
    (14.30, [("kedua-dua", 13.44, False), ("hujung,", 13.86, True)]),
    (15.40, [("dia", 14.38, False), ("ada", 14.52, False), ("hanger", 14.70, True)]),
    (16.60, [("ataupun", 15.10, False), ("penyangkut", 15.44, True), ("dia.", 16.04, False)]),
    (17.45, [("Jadinya,", 16.76, False)]),
    (18.50, [("tak", 17.48, False), ("payah", 17.50, False), ("nak", 17.78, False), ("ikat", 17.92, True), ("sangat,", 18.12, False)]),
    (19.80, [("kita", 18.56, False), ("boleh", 18.72, False), ("cangkuk", 18.92, True), ("saja.", 19.42, False)]),
    (21.40, [("Nak", 19.92, False), ("pasang", 20.02, False), ("pun", 20.50, False), ("senang,", 20.64, True)]),
    (23.15, [("barang", 21.60, False), ("pun", 21.78, False), ("sangat", 22.00, False), ("berkualiti.", 22.30, True)]),
]
HOOK = dict(end=2.95, x=40, y=110, kicker="Tali ampaian", title="Windproof.", title_at=1.26,
            sub=[(G(("Tali ", False), ("berlubang", True)), 2.10)])
LABELS = [  # (mula, tamat, teks)
    (3.00, 5.95, "kelebihan"),
    (6.04, 11.15, "tali biasa"),
    (11.30, 13.30, "cara pasang"),
    (19.92, 23.15, "kelebihan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.00, 5.95, G(("Tak ", False), ("gelongsor", True), (".", False))),
    (6.04, 7.70, G(("Tali ", False), ("biasa", True))),
    (7.74, 9.66, G(("Hanger ", False), ("rapat", True), (" ✗", False))),
    (9.68, 11.15, G(("Susah ", False), ("kering", True), (" ✗", False))),
    (11.30, 13.30, G(("Belum ", False), ("pasang", True))),
    (19.92, 21.50, G(("Senang ", False), ("pasang", True), (" ✓", False))),
    (21.60, 23.15, G(("Berkualiti", True), (" ✓", False))),
]
PANELS = [
    dict(start=13.32, end=19.85, label="kedua-dua hujung", title=("Ada", "penyangkut."),
         items=[(14.70, "01", G(("Hanger di ", False), ("hujung", True))),
                (17.78, "02", G(("Tak payah ", False), ("ikat", True))),
                (18.72, "03", G(("Boleh ", False), ("cangkuk", True), (" saja", False)))]),
]
CTA = dict(at=23.26, y=1150, kicker="WINDPROOF", name=[G(("Tali", False)), G(("Ampaian", True))],
           desc=G(("Berlubang. Tak gelongsor. ", False), ("Senang pasang", True), (".", False)),
           button="Tekan beg kuning", button_at=24.10, photo_y=300)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=22.0, label="windproof", kicker="Tali berlubang", name=[G(("Tali", False)), G(("Ampaian", True))],
         points=[G(("Tak ", False), ("gelongsor", True)), G(("Ada ", False), ("penyangkut", True))]),
    dict(at=30.0, label="tali ampaian", kicker="Senang pasang", name=[G(("Tali", False)), G(("Ampaian", True))],
         points=[G(("Boleh ", False), ("cangkuk", True), (" saja", False))]),
]
