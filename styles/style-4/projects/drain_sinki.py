# Drain Sinki Double Bowl (Drive 1uuywb797bKmsMWFElCloC-KWRzyBVPti)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.95),    # senyap + "Sink." (mula palsu)
    (19.12, 19.42),  # "Nah,"
    (29.08, 29.32),  # "ha"
    (29.70, 30.30),  # "okay"
    (32.10, 34.76),  # "ini, yang bawah ni" (ulang)
    (42.30, 42.76),  # "okay"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 36.35
HEAD_Y = 165          # tajuk panjang bertindih pil label
LABEL_Y = 46
PHOTO = dict(at=38.0, crop=(60, 680, 1000, 750))   # produk penuh atas lantai (masa ASAL)
G = lambda *p: list(p)
W = lambda t, s, g=False: (t, s, g)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.72, [W("Drain", 0.00), W("sink,", 0.36, True)]),
    (1.46, [W("double", 0.72), W("bowl.", 1.04, True)]),
    (2.20, [W("Aku", 1.48), W("baru", 1.92)]),
    (3.10, [W("dapat", 2.20), W("benda", 2.52), W("ni.", 2.78)]),
    (4.40, [W("Aku", 3.20), W("nak", 3.32), W("tukar.", 3.44, True)]),
    (5.45, [W("Yang", 4.46), W("lama", 4.58), W("ni", 4.82), W("rumahku.", 4.98)]),
    (6.80, [W("Ini", 5.50), W("aku", 5.68), W("custom", 5.90, True), W("sendiri.", 6.34)]),
    (9.20, [W("Aku", 7.94), W("gam", 8.14, True), W("sendiri", 8.36), W("saja.", 8.76)]),
    (10.70, [W("Ini", 9.48), W("boleh", 9.82), W("laras.", 10.14, True)]),
    (11.50, [W("Nak", 10.78), W("panjang,", 10.86, True)]),
    (12.50, [W("nak", 11.52), W("pendek.", 11.74, True)]),
    (14.06, [W("Ikut", 12.66), W("kesesuaian", 13.22)]),
    (15.60, [W("jarak", 14.06), W("sinki", 14.48, True), W("rumahku.", 14.86)]),
    (17.30, [W("Ini", 15.76), W("dia", 15.86), W("punya", 16.06), W("kepala", 16.22, True), W("dia", 16.74), W("ni.", 17.02)]),
    (18.10, [W("Anti", 17.34), W("odour,", 17.64, True)]),
    (19.00, [W("anti", 18.20), W("bau.", 18.58, True)]),
    (20.15, [W("Bau", 19.10), W("daripada", 19.32), W("luar.", 19.64)]),
    (20.85, [W("Serangga,", 20.24, True)]),
    (22.00, [W("binatang", 20.92), W("berbisa.", 21.26, True)]),
    (22.96, [W("Tak", 22.08), W("dapat", 22.20), W("masuk", 22.42, True)]),
    (23.75, [W("ke", 22.76), W("ruangan", 22.96), W("dapur.", 23.24)]),
    (24.86, [W("Nah,", 23.80), W("ini", 24.12), W("filter", 24.40, True)]),
    (25.90, [W("bawah", 24.86), W("ni.", 25.38)]),
    (27.10, [W("Dia", 25.94), W("warna", 25.94), W("jernih", 26.18, True), W("macam", 26.52), W("ni.", 26.82)]),
    (28.60, [W("Jadinya,", 27.18), W("ada", 27.62), W("kelodak", 27.86, True), W("ke?", 28.34)]),
    (29.46, [W("Tersumbat", 28.78, True), W("ke?", 29.30)]),
    (30.62, [W("Kita", 29.46), W("boleh", 29.98), W("nampak", 30.16, True)]),
    (31.52, [W("dan", 30.62), W("kita", 30.82), W("boleh", 30.96), W("buka", 31.20, True)]),
    (32.40, [W("dan", 31.52), W("kita", 31.76), W("cuci.", 31.94, True)]),
]
HOOK = dict(end=3.10, x=40, y=1480, kicker="Baru dapat", title="Drain sink.", title_at=0.0,
            sub=[(G(("Double ", False), ("bowl", True)), 0.72)])
LABELS = [  # (mula, tamat, teks)
    (3.20, 9.20, "yang lama"),
    (9.38, 15.60, "boleh laras"),
    (15.76, 17.30, "kepala dia"),
    (23.80, 32.40, "filter bawah"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.20, 5.45, G(("Nak ", False), ("tukar", True))),
    (5.50, 9.20, G(("Custom ", False), ("sendiri", True))),
    (9.38, 10.72, G(("Boleh ", False), ("laras", True))),
    (10.78, 11.50, G(("Panjang", True), (" ✓", False))),
    (11.52, 12.60, G(("Pendek", True), (" ✓", False))),
    (12.66, 15.60, G(("Ikut jarak ", False), ("sinki", True))),
    (15.76, 17.30, G(("Kepala ", False), ("dia", True))),
    (23.80, 25.90, G(("Filter ", False), ("bawah", True))),
    (25.94, 27.10, G(("Warna ", False), ("jernih", True))),
    (27.18, 30.60, G(("Nampak ", False), ("kelodak", True))),
    (30.62, 31.70, G(("Boleh ", False), ("buka", True), (" ✓", False))),
    (31.72, 32.40, G(("Boleh ", False), ("cuci", True), (" ✓", False))),
]
PANELS = [
    dict(start=17.34, end=23.75, label="tak dapat masuk", title=("Anti", "bau."),
         items=[(19.10, "01", G(("Bau dari ", False), ("luar", True))),
                (20.24, "02", G(("Serangga", True))),
                (20.92, "03", G(("Binatang ", False), ("berbisa", True)))]),
]
CTA = dict(at=32.40, y=1150, kicker="LEBIH SENANG", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
           desc=G(("Boleh laras. ", False), ("Anti bau", True), (". Filter jernih.", False)),
           button="Tekan beg kuning", button_at=34.30)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=44.2, label="boleh laras", kicker="Anti bau", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[G(("Boleh ", False), ("laras", True), (" panjang / pendek", False)), G(("Filter ", False), ("jernih", True))]),
    dict(at=38.0, label="anti bau", kicker="Serangga tak masuk", name=[G(("Drain Sink", False)), G(("Double Bowl", True))],
         points=[G(("Filter ", False), ("jernih", True), (" – senang cuci", False))]),
]
