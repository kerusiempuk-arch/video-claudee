# Full face mask (Drive 1XVd8U1TlAiiZ1KEdnvOg3TTXY3V7Me79)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # bunyi barang berlaga antara ayat ("BUNYI PENDEK?", tiada perkataan dalam transkrip ASAL) → buang di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # hujung perkataan sebelum potongan terpotong ("ban…") → semak RMS, mula REMOVE selepas hujung sebenar perkataan
    # gagap perkataan berulang ("pokok, pokok") → simpan perkataan PERTAMA yang lengkap (semak RMS), buang yang kedua
    (0.00, 0.45),    # senyap/hembus sebelum "Penutup"
    (22.55, 23.86),  # "okay / baiklah, nah"
    (34.55, 37.50),  # "ok… okay?" selepas "sejuk"
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0            # video pendek, butang CTA < 2 s → 1.5 + CTA mula sebaik ayat terakhir tamat
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 40.61
HEAD_Y = 800          # berdiri, kepala di bucu atas, produk di dada
LABEL_Y = 46
PHOTO = dict(at=44.5, crop=(0, 640, 1080, 810))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.60, [("Penutup", 0.00, False), ("kepala", 0.78, True)]),
    (2.90, [("penutup", 1.68, False), ("muka", 2.02, True)]),
    (4.20, [("ataupun", 3.06, False), ("full", 3.40, False), ("face", 3.72, False), ("mask", 4.00, True)]),
    (6.00, [("daripada", 4.20, False), ("Solo", 4.86, False), ("Ever", 5.26, False)]),
    (7.20, [("Dia", 6.44, False), ("ada", 6.44, False), ("dua", 6.68, False), ("lapis", 6.90, True)]),
    (8.00, [("macam", 7.36, False), ("ni", 7.68, False)]),
    (9.25, [("Ini", 8.06, False), ("lapisan", 8.40, False), ("luar", 8.76, True)]),
    (10.40, [("ini", 9.32, False), ("lapisan", 9.44, False), ("dalam", 9.74, True)]),
    (11.45, [("Lapisan", 10.56, False), ("dalam", 10.96, False)]),
    (12.85, [("dia", 11.42, False), ("ada", 12.10, False), ("lubang-lubang", 12.22, True)]),
    (14.25, [("bahagian", 12.80, False), ("pernafasan", 13.14, True), ("kita", 13.82, False)]),
    (15.35, [("untuk", 14.22, False), ("mulut", 14.46, True), ("dan", 14.78, False), ("hidung", 14.94, True)]),
    (16.60, [("Jadinya", 15.40, False), ("kita", 15.64, False), ("bernafas", 15.92, False)]),
    (17.50, [("lebih", 16.58, False), ("selesa", 16.90, True)]),
    (18.85, [("dan", 17.44, False), ("ada", 17.76, False), ("tali", 18.14, True), ("lagi", 18.54, False)]),
    (20.35, [("untuk", 18.86, False), ("bahagian", 19.34, False), ("leher", 19.68, True), ("kita", 20.00, False)]),
    (21.40, [("Bahagian", 20.50, False), ("belakang", 20.64, True)]),
    (22.46, [("atas", 21.72, False), ("kepala", 21.92, True), ("pun", 22.32, False)]),
    (23.55, [("dia", 22.46, False), ("ada", 22.64, False), ("lubang", 22.74, True), ("juga", 23.18, False)]),
    (24.75, [("Pengaliran", 23.82, False), ("udara", 24.32, True)]),
    (25.40, [("lebih", 24.70, False), ("lancar", 24.96, True)]),
    (26.40, [("bagi", 25.36, False), ("atas", 25.62, False), ("kepala", 25.88, False)]),
    (27.60, [("Kepala", 26.46, False), ("tak", 27.06, False), ("panas", 27.22, True)]),
    (28.40, [("Kain", 27.68, False), ("dia", 27.86, False), ("pun", 28.16, False)]),
    (29.38, [("elastik", 28.42, True), ("sejuk", 29.06, True)]),
    (31.10, [("Barang", 29.38, False), ("sangat", 29.88, False), ("berkualiti", 30.18, True)]),
    (32.30, [("Bahagian", 31.22, False), ("muka", 31.38, True), ("pun", 31.80, False)]),
    (33.25, [("dia", 32.12, False), ("ada", 32.28, False), ("tali", 32.44, True), ("juga", 32.84, False)]),
    (34.45, [("untuk", 33.42, False), ("kita", 33.46, False), ("nak", 33.68, False), ("ketatkan", 33.92, True)]),
    (35.55, [("bahagian", 34.44, False), ("mata", 34.76, True), ("kita", 35.16, False)]),
]
HOOK = dict(end=4.30, x=40, y=620, kicker="Penutup kepala & muka", title="Face mask.", title_at=0.30,
            sub=[(G(("Penutup ", False), ("kepala", True), (",", False)), 0.30),
                 (G(("penutup ", False), ("muka", True), (".", False)), 1.68)])
LABELS = [  # (mula, tamat, teks)
    (6.44, 15.30, "dua lapis"),
    (17.76, 20.35, "leher"),
    (20.50, 23.70, "atas kepala"),
    (31.22, 35.50, "bahagian muka"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (6.44, 8.02, G(("Dua ", False), ("lapis.", True))),
    (8.06, 9.28, G(("Lapisan ", False), ("luar", True))),
    (9.32, 12.15, G(("Lapisan ", False), ("dalam", True))),
    (12.22, 15.32, G(("Lubang ", False), ("nafas", True), (" ✓", False))),
    (15.40, 17.70, G(("Bernafas ", False), ("selesa.", True))),
    (17.76, 20.35, G(("Tali ", False), ("leher", True), (" ✓", False))),
    (20.50, 23.70, G(("Lubang ", False), ("atas", True), (" ✓", False))),
    (29.38, 31.15, G(("Sangat ", False), ("berkualiti.", True))),
    (31.22, 33.35, G(("Tali ", False), ("muka", True), (" ✓", False))),
    (33.42, 35.52, G(("Boleh ", False), ("ketatkan.", True))),
]
PANELS = [
    dict(start=23.82, end=29.38, label="atas kepala", title=("Udara", "lancar."),
         items=[(23.82, "01", "Pengaliran udara"), (26.46, "02", G(("Kepala ", False), ("tak panas", True))),
                (28.42, "03", G(("Kain ", False), ("elastik, sejuk", True)))]),
]
CTA = dict(at=35.58, y=1150, kicker="PENUTUP KEPALA & MUKA", name=[G(("Full Face", False)), G(("Mask", True))],
           desc=G(("Dua lapis. ", False), ("Udara lancar", True), (" · kain sejuk.", False)),
           button="Tekan beg kuning", button_at=36.34)
COVERS = [  # at = masa ASAL
    dict(at=45.5, label="dua lapis", kicker="Penutup kepala & muka", name=[G(("Full Face", False)), G(("Mask", True))],
         points=[G(("Udara ", False), ("lancar", True)), G(("Kain ", False), ("elastik, sejuk", True))]),
    dict(at=12.0, label="lubang nafas", kicker="Bernafas selesa", name=[G(("Full Face", False)), G(("Mask", True))],
         points=[G(("Tali ", False), ("leher & muka", True)), G(("Kepala ", False), ("tak panas", True))]),
]
