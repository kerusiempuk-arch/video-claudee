# Plier Butang Baju (Drive 1fF1ZzCtdUv-TD1YMS-SNojNHGQU1JSlj)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.04),    # "Ha,"
    (7.80, 8.28),    # "eh/okay" sebelum "cara dia"
    (11.10, 12.50),  # "Ha, kita klik," (mula semula → simpan "kita klip macam ni")
    (14.74, 15.84),  # "yang kita nak letak," (mula semula → simpan "yang kita nak pasang butang")
    (17.50, 17.82),  # "Haa"
    (23.40, 24.96),  # "aa, ni sangat." (ayat tergantung)
]
TAIL = 1.0
PUNCH_Y = 0.25

END = 28.70
HEAD_Y = 640          # kepala di bucu atas frame, produk di riba → tajuk paras dada
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk (dipegang di riba)
PHOTO = dict(at=2.0, crop=(0, 880, 1080, 810))   # plier + beg butang
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.04, [("Ini", 0.00, False), ("adalah", 0.32, False), ("plier", 0.68, True)]),
    (2.86, [("untuk", 1.04, False), ("pasang", 1.46, False), ("butang baju", 1.88, True)]),
    (3.80, [("Tengok", 3.10, False)]),
    (5.10, [("Dia bagi", 3.95, False), ("banyak", 4.44, False), ("set", 4.80, True)]),
    (6.50, [("Ni", 5.40, False), ("plier", 5.60, True), ("dia", 5.96, False)]),
    (8.05, [("Cara dia", 7.04, False), ("kita", 7.38, False), ("ambik ni", 7.60, False)]),
    (9.60, [("jantan", 8.12, True), ("betina", 8.60, True)]),
    (10.94, [("Kita", 9.66, False), ("klip", 9.86, True), ("macam ni saja", 10.28, False)]),
    (11.78, [("kat", 10.96, False), ("bahagian baju", 11.18, False)]),
    (12.95, [("yang kita nak", 11.80, False), ("pasang", 12.22, False), ("butang", 12.50, True)]),
    (13.98, [("Jadinya", 13.10, False), ("beli ni", 13.42, False)]),
    (15.10, [("buat", 14.04, False), ("sendiri", 14.28, True), ("saja", 14.64, False)]),
    (16.38, [("Sekiranya", 15.32, False), ("butang baju", 15.76, False)]),
    (17.80, [("nak", 16.40, False), ("tercabut", 16.60, True), ("ke apa semua", 17.24, False)]),
    (18.84, [("Menggunakan ni", 17.86, False)]),
    (19.98, [("Tak payah", 18.88, False), ("nak jahit", 19.24, True)]),
    (20.98, [("Just", 20.20, False), ("kita", 20.38, False), ("klik", 20.66, True)]),
    (22.30, [("dengan", 21.00, False), ("plier", 21.22, True), ("dia je", 21.66, False)]),
    (23.64, [("Harga", 22.54, False), ("sangat", 22.88, False), ("murah", 23.26, True)]),
]
HOOK = dict(end=2.95, x=40, y=420, kicker="Tak payah jahit", title="Plier.", title_at=0.68,
            sub=[(G(("Pasang ", False), ("butang baju", True)), 1.46)])
LABELS = [  # (mula, tamat, teks)
    (3.04, 6.50, "dalam set"),
    (7.04, 12.95, "cara guna"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.95, 5.30, G(("Banyak ", False), ("set.", True))),
    (5.40, 6.50, G(("Ini ", False), ("plier.", True))),
    (7.38, 9.62, G(("Jantan ", True), ("& ", False), ("betina", True))),
    (9.66, 12.95, G(("Klip ", True), ("saja.", False))),
    (13.10, 15.10, G(("Buat ", False), ("sendiri.", True))),
    (15.32, 17.82, G(("Butang ", False), ("tercabut?", True))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=17.86, end=23.64, label="plier butang", title=("Tak payah", "jahit."),
         items=[(18.88, "01", G(("Tak payah ", False), ("jahit", True))),
                (20.38, "02", G(("Klik ", True), ("dengan plier", False))),
                (22.54, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=23.68, y=1150, kicker="TAK PAYAH JAHIT", name=[G(("Plier", False)), G(("Butang Baju", True))],
           desc=G(("Siap set butang. ", False), ("Klik", True), (" saja.", False)),
           button="Tekan beg kuning", button_at=25.40)
COVERS = [  # at = masa ASAL
    dict(at=33.0, y=600, label="pasang butang", kicker="Tak payah jahit", name=[G(("Plier", False)), G(("Butang Baju", True))],
         points=[G(("Klik ", True), ("saja", False)), G(("Harga ", False), ("murah", True))]),
    dict(at=3.0, label="buat sendiri", kicker="Banyak set", name=[G(("Plier", False)), G(("Butang Baju", True))],
         points=[G(("Butang ", False), ("tercabut?", True), (" Klik saja", False))]),
]
