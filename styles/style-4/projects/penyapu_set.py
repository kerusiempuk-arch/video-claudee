# Set penyapu + penyodok (Drive 1HJp5LiiagwNg6eJu8VGNUYt-G2b90veD)
REMOVE = [
    (4.85, 5.45),    # "okay"
    (8.15, 9.38),    # "dia ada bergigi." (ambilan pertama; simpan "Dia ada bergigi-gigi macam ni")
    (11.85, 12.15),  # "okay"
    (17.60, 19.45),  # "Just kita fokus dia tu." (tergantung)
    (22.50, 25.60),  # "Ha, tengok." + "Nah,"
    (35.40, 38.66),  # "okay. Pemegang." (ambilan pertama)
    (39.48, 40.50),  # "puh, dia" gagap
    (43.40, 46.10),  # "Just kita lekat macam tu," (ambilan pertama)
    (51.80, 52.38),  # "Nah,"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 39.75
HEAD_Y = 640          # kepala di bucu atas frame → tajuk paras dada
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=20.3, crop=(130, 640, 920, 690))   # penyodok + penyapu (kad panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.40, [("Beli", 0.00, False), ("penyapu", 0.36, True), ("ni", 0.88, False)]),
    (3.05, [("bagi", 1.50, False), ("dengan", 1.70, False), ("penyodok", 2.10, True), ("sekali", 2.58, False)]),
    (3.70, [("Satu", 3.16, False), ("set", 3.46, True)]),
    (5.90, [("Yang", 3.70, False), ("spesialnya", 4.32, True), ("penyodok", 5.02, False), ("dia", 5.50, False)]),
    (6.70, [("Tengok", 5.98, False), ("dia", 6.48, False)]),
    (8.70, [("ada", 6.72, False), ("bergigi-gigi", 7.20, True), ("macam", 8.14, False), ("ni", 8.46, False)]),
    (10.25, [("Fungsi", 8.82, False), ("dia", 9.20, False), ("kita", 9.44, False), ("sapu", 9.68, True)]),
    (11.55, [("Ada", 10.28, False), ("terlekat", 10.52, False), ("habuk", 11.02, True)]),
    (13.00, [("ke", 11.54, False), ("rambut", 11.82, True), ("ke", 12.34, False), ("apa", 12.50, False), ("semua", 12.64, False)]),
    (14.65, [("Just", 13.44, False), ("kita", 13.54, False), ("buat", 13.76, False), ("macam", 13.90, False), ("ni", 14.22, False), ("saja", 14.38, False)]),
    (15.90, [("dia", 14.78, False), ("akan", 14.94, False), ("terus", 15.24, False), ("keluar", 15.40, True)]),
    (16.90, [("Sangat", 16.16, False), ("senang", 16.40, True)]),
    (18.20, [("sangat", 16.96, False), ("memudahkan", 17.26, True)]),
    (19.55, [("Nak", 18.24, False), ("sapu", 18.34, False), ("bagi", 18.72, False), ("atas", 19.02, True)]),
    (21.50, [("sarang", 19.84, False), ("labah-labah", 20.16, True), ("ke", 20.90, False), ("apa", 21.00, False), ("semua", 21.12, False)]),
    (23.10, [("kita", 21.98, False), ("lipat", 22.16, True), ("macam", 22.54, False), ("tu", 22.92, False)]),
    (25.30, [("dan", 23.36, False), ("kita", 23.46, False), ("sapu", 23.66, False), ("saja", 24.06, False), ("bagi", 24.32, False), ("atas", 24.78, True)]),
    (26.40, [("Pemegang", 25.32, True), ("dia", 25.94, False), ("ada", 26.14, False)]),
    (28.65, [("untuk", 26.40, False), ("lekat", 26.90, True), ("penyapu", 27.72, False), ("ni", 28.28, False)]),
    (30.15, [("Just", 28.70, False), ("kita", 29.10, False), ("lekat", 29.38, True), ("macam", 29.70, False), ("tu", 29.86, False)]),
    (32.00, [("dia", 30.16, False), ("terus", 30.66, False), ("sekali", 31.14, False), ("dengan", 31.74, False)]),
    (33.30, [("penyodok", 32.00, False), ("nak", 32.58, False), ("simpan", 32.74, True)]),
]
HOOK = dict(end=3.70, x=40, y=420, kicker="Satu set lengkap", title="Penyapu.", title_at=0.30,
            sub=[(G(("+ ", False), ("penyodok", True), (" sekali. ", False)), 2.10),
                 (G(("Satu ", False), ("set.", True)), 3.16)])
LABELS = [  # (mula, tamat, teks)
    (3.70, 8.70, "penyodok dia"),
    (8.82, 16.10, "fungsi dia"),
    (18.24, 25.30, "sapu atas"),
    (25.32, 33.28, "pemegang"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.32, 6.70, G(("Yang ", False), ("spesial.", True))),
    (7.20, 8.75, G(("Ada ", False), ("gigi-gigi.", True))),
    (11.02, 11.82, G(("Habuk", True), (" ✓", False))),
    (11.82, 13.40, G(("Rambut", True), (" ✓", False))),
    (15.24, 16.10, G(("Terus ", False), ("keluar.", True))),
    (16.16, 18.20, G(("Sangat ", False), ("senang.", True))),
    (19.02, 20.10, G(("Sapu ", False), ("atas", True), (" ✓", False))),
    (20.16, 21.90, G(("Labah-labah", True), (" ✓", False))),
    (22.16, 25.30, G(("Boleh ", False), ("lipat.", True))),
    (26.90, 30.15, G(("Lekat ", False), ("penyapu.", True))),
    (30.66, 33.28, G(("Simpan ", False), ("sekali.", True))),
]
PANELS = [
    dict(start=33.28, end=37.62, label="simpan sekali", title=("Lagi", "senang"),
         items=[(34.46, "01", "Lagi memudahkan"), (35.26, "02", G(("Jimat ", True), ("ruang", False))),
                (36.92, "03", G(("Design ", False), ("menarik", True)))]),
]
CTA = dict(at=37.62, y=1150, kicker="SATU SET", name=[G(("Penyapu", False)), G(("+ Penyodok", True))],
           desc=G(("Penyodok bergigi. ", False), ("Boleh lipat", True), (" · jimat ruang.", False)),
           button="Tekan beg kuning", button_at=37.70)
COVERS = [  # at = masa video ASAL
    dict(at=0.8, label="satu set", kicker="Penyodok bergigi", name=[G(("Penyapu", False)), G(("+ Penyodok", True))],
         points=[G(("Habuk & rambut ", False), ("terus keluar", True))]),
    dict(at=20.3, label="penyodok dia", kicker="Jimat ruang", name=[G(("Penyapu", False)), G(("+ Penyodok", True))],
         points=[G(("Boleh ", False), ("lipat", True), (" · sapu atas", False)), G(("Simpan ", False), ("sekali", True))]),
]
