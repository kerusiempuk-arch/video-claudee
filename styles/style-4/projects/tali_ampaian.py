# Tali ampaian berlubang (Drive 1DH_QdyXMC-8I5Ug1RkjXQImhdr6DqD9F)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.64),    # "aa" sebelum "aku"
    (3.62, 4.40),    # "okey"
    (5.66, 5.96),    # gagap "lubang" (simpan "lubang-lubang" → "lubang dia")
    (13.75, 14.30),  # "aa"
    (14.30, 19.50),  # "Berbanding, ... belakang, alihkan ..." (ambilan tergantung; simpan "Berbanding pakai tali biasa")
    (27.70, 34.80),  # bunyi barang antara ayat (tiada perkataan dalam transkrip ASAL)
]
SRC_END = 40.60     # "emm" di hujung
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.67
HEAD_Y = 165
LABEL_Y = 46
PHOTO = dict(at=38.0, crop=(60, 0, 900, 675))   # tali + hanger di atas
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.24, [("Aku", 0.00, False), ("menggunakan", 0.22, False)]),
    (2.44, [("tali", 1.26, False), ("ampaian", 1.68, True), ("ni", 2.18, False)]),
    (3.34, [("Nak", 2.48, False), ("sangkut", 2.64, False), ("hanger", 2.98, True)]),
    (4.44, [("ikut", 3.36, False), ("lubang", 3.64, True), ("dia", 4.10, False)]),
    (5.40, [("Lagi", 4.58, False), ("senang", 4.74, True)]),
    (6.64, [("Dia", 5.46, False), ("lagi", 5.66, False), ("cepat", 5.96, False), ("kering", 6.26, True)]),
    (7.78, [("Sebabnya", 6.86, False)]),
    (8.88, [("hanger", 7.56, False), ("tak", 8.04, False), ("akan", 8.16, False), ("merapat", 8.36, True)]),
    (9.62, [("Dia", 8.92, False), ("berada", 9.12, False), ("di", 9.48, False)]),
    (10.40, [("tempat", 9.66, False), ("sama", 9.86, True)]),
    (11.30, [("Berbanding", 10.66, False)]),
    (12.50, [("pakai", 11.32, False), ("tali", 11.60, False), ("biasa", 11.90, True)]),
    (13.18, [("bila", 12.56, False), ("tali", 12.80, False)]),
    (14.28, [("menggeleduk", 13.20, True)]),
    (15.30, [("dia", 14.32, False), ("akan", 14.50, False), ("merapat", 14.68, True)]),
    (16.34, [("Jadinya", 15.34, False), ("pakaian", 15.88, False)]),
    (17.40, [("susah", 16.36, False), ("nak", 16.82, False), ("kering", 16.98, True)]),
    (18.00, [("Ini", 17.54, False), ("lebih", 17.74, False)]),
    (18.85, [("cepat", 18.00, False), ("kering", 18.32, True)]),
]
HOOK = dict(end=4.45, x=300, y=30, kicker="Tali ampaian berlubang", title="Ampaian.", title_at=0.25,
            sub=[(G(("Sangkut ", False), ("hanger", True)), 2.64),
                 (G((" ikut ", False), ("lubang.", True)), 3.36)])
LABELS = [  # (mula, tamat, teks)
    (10.66, 12.50, "tali biasa"),
    (17.54, 18.90, "tali ni"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (10.66, 12.52, G(("Tali ", False), ("biasa", True))),
    (12.56, 14.30, G(("Meng", False), ("geleduk", True), (" ✗", False))),
    (14.32, 15.32, G(("Hanger ", False), ("rapat", True), (" ✗", False))),
    (15.34, 17.45, G(("Susah ", False), ("kering", True), (" ✗", False))),
    (17.54, 18.90, G(("Lebih ", False), ("cepat kering.", True))),
]
PANELS = [
    dict(start=4.58, end=10.45, label="tali berlubang", title=("Lagi", "senang."),
         items=[(5.96, "01", "Cepat kering"), (8.04, "02", G(("Hanger ", False), ("tak rapat", True))), (9.66, "03", "Tempat sama")]),
]
CTA = dict(at=18.96, y=1150, kicker="TALI BERLUBANG", name=[G(("Tali", False)), G(("Ampaian", True))],
           desc=G(("Hanger tak rapat. ", False), ("Cepat kering", True), (".", False)),
           button="Tekan beg kuning", button_at=19.40, photo_y=1180)  # muka di paras dada kanan → gambar turun
COVERS = [  # at = masa video ASAL
    dict(at=36.0, label="tali berlubang", kicker="Cepat kering", name=[G(("Tali", False)), G(("Ampaian", True))],
         points=[G(("Hanger ", False), ("tak rapat", True))]),
    dict(at=2.0, label="ikut lubang", kicker="Lagi senang", name=[G(("Tali", False)), G(("Ampaian", True))],
         points=[G(("Sangkut ", False), ("hanger", True), (" ikut lubang", False))]),
]
