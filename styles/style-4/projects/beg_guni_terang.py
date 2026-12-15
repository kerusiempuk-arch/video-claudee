# Beg Guni saiz besar, warna terang (Drive 17ggQaZG2oWpq9rfhA7BAc7a7NMd-5Vkl)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (9.28, 10.86),   # "untuk nak bak anak itu," (ambilan tergantung → simpan "untuk nak simpan")
    (18.48, 20.40),  # "simpan…" tergantung (selepas "bantal" – hujung -tal sampai 18.45) + jeda (ulang "simpan selimut")
    (23.40, 23.69),  # "okay"
]
TAIL = 1.5
PUNCH_Y = 0.25
# ---------- overlay – masa ikut video SELEPAS dipotong
END = 21.59
HEAD_Y = 800          # berdiri, kepala di atas frame, beg di dada → tajuk paras dada
LABEL_Y = 46
PHOTO = dict(at=1.3, crop=(0, 860, 1080, 820))   # beg dibentang penuh (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Saiz", 0.00, False), ("besar,", 0.56, True)]),
    (3.10, [("warna", 1.20, False), ("terang", 1.76, True), ("macam", 2.16, False), ("ni.", 2.46, False)]),
    (3.76, [("Daripada", 3.18, False), ("luar,", 3.40, False)]),
    (4.48, [("kita", 3.78, False), ("boleh", 3.92, False), ("nampak", 4.08, True)]),
    (5.30, [("isi", 4.50, True), ("dalam.", 4.78, True)]),
    (6.12, [("Ini", 5.34, False), ("adalah", 5.52, False)]),
    (6.90, [("beg", 6.14, False), ("guni.", 6.34, True)]),
    (8.44, [("Beg", 6.96, False), ("ni", 7.12, False), ("untuk", 7.62, False), ("nak", 7.68, False), ("simpan", 7.88, False)]),
    (9.30, [("barang-barang", 8.46, False), ("besar", 8.96, True)]),
    (10.22, [("ataupun", 9.32, False), ("nak", 9.82, False), ("bawa", 10.00, False)]),
    (11.10, [("barang", 10.24, False), ("banyak.", 10.58, True)]),
    (13.24, [("Contohnya", 11.14, False), ("nak", 11.72, False), ("balik", 12.10, False), ("kampung", 12.42, True), ("ke,", 13.00, False)]),
    (15.02, [("ataupun", 13.26, False), ("nak", 13.68, False), ("simpan", 13.88, False), ("bantal,", 14.24, True)]),
    (16.74, [("simpan", 15.12, False), ("selimut", 15.68, True), ("ke", 16.24, False), ("apa", 16.32, False), ("semua,", 16.42, False)]),
    (17.82, [("sangat", 16.76, False), ("sesuai.", 17.22, True)]),
    (18.68, [("Lebih", 17.88, False), ("kemas,", 18.08, True)]),
    (19.54, [("lebih", 18.70, False), ("tersusun.", 18.84, True)]),
    (21.52, [("Berminat,", 19.66, False), ("klik", 20.16, False), ("beg", 20.32, False), ("kuning.", 20.52, True)]),
]
HOOK = dict(end=3.10, x=40, y=620, kicker="Saiz besar", title="Beg Guni.", title_at=0.0,
            sub=[(G(("Warna ", False), ("terang", True), (".", False)), 1.20)])
LABELS = [  # (mula, tamat, teks)
    (3.18, 6.90, "dari luar"),
    (6.96, 11.10, "untuk simpan"),
    (11.14, 16.74, "contohnya"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.18, 5.30, G(("Nampak ", False), ("isi.", True))),
    (5.34, 6.90, G(("Beg ", False), ("guni.", True))),
    (7.62, 9.30, G(("Barang ", False), ("besar", True), (" ✓", False))),
    (9.32, 11.10, G(("Barang ", False), ("banyak", True), (" ✓", False))),
    (11.14, 13.24, G(("Balik ", False), ("kampung", True), (" ✓", False))),
    (13.26, 16.74, G(("Simpan ", False), ("selimut", True), (" ✓", False))),
]
PANELS = [
    dict(start=16.76, end=19.54, label="beg guni", title=("Sangat", "sesuai."),
         items=[(17.22, "01", G(("Nampak ", False), ("isi", True))),
                (17.88, "02", G(("Lebih ", False), ("kemas", True))),
                (18.70, "03", G(("Lebih ", False), ("tersusun", True)))]),
]
CTA = dict(at=19.54, y=1150, kicker="SAIZ BESAR", name=[G(("Beg", False)), G(("Guni", True))],
           desc=G(("Warna terang. ", False), ("Nampak isi dalam", True), (".", False)),
           button="Tekan beg kuning", button_at=19.57)
COVERS = [  # at = masa ASAL
    dict(at=1.3, label="saiz besar", kicker="Warna terang", name=[G(("Beg", False)), G(("Guni", True))],
         points=[G(("Nampak ", False), ("isi dalam", True)), G(("Lebih ", False), ("tersusun", True))]),
    dict(at=26.5, label="beg guni", kicker="Balik kampung, simpan selimut", name=[G(("Beg", False)), G(("Guni", True))],
         points=[G(("Barang ", False), ("besar", True))]),
]
