# Set penyapu + penyodok lipat (Drive 1OuyXhsGgvYo-6RcXqc2PU5LRIKSpRC9r)
REMOVE = [
    (0.00, 0.95),    # "haa"
    (4.78, 5.02),    # "haa" sebelum "ini penyapu"
    (6.36, 8.06),    # "selain daripada nak cuci lan-" (ambilan tergantung) – simpan ambilan lengkap
    (13.10, 13.31),  # "haa" sebelum "boleh bengkok"
    (14.92, 15.14),  # bunyi pendek selepas "macam ni"
    (15.38, 15.80),  # "okay/lagi" pertama
    (17.25, 18.92),  # "lepas…" gagap pertama – simpan "lepas sapu sarang labah-labah"
    (24.28, 25.50),  # "menggunakan…" tergantung
    (26.95, 27.44),  # "haa" sebelum "penyodok"
    (29.85, 30.72),  # "lagi spesial dia" – simpan "dan lagi spesial lagi"
]
SRC_END = 44.55      # selepas "dapatkan di beg kuning" (bunyi lain selepasnya)
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.27
HEAD_Y = 800          # berdiri, kepala di atas frame dalam shot dekat → tajuk paras dada
LABEL_Y = 46
CAPTION_Y = 1380
PHOTO = dict(at=40.5, crop=(250, 1000, 560, 420))   # set berlipat (penyapu + penyodok)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.25, [("Kita", 0.00, False), ("nak", 0.62, False), ("sapu", 0.86, True)]),
    (2.25, [("sarang", 1.28, False), ("labah-labah", 1.60, True)]),
    (2.88, [("kat", 2.28, False), ("dinding", 2.50, True)]),
    (3.60, [("pun", 2.90, False), ("boleh", 3.14, False)]),
    (5.10, [("Ini", 3.86, False), ("penyapu", 4.20, True), ("ni", 4.84, False)]),
    (5.80, [("Selain", 5.12, False), ("daripada", 5.36, False)]),
    (6.70, [("nak", 5.64, False), ("sapu", 5.82, False), ("kat", 6.14, False), ("lantai", 6.24, True)]),
    (7.90, [("sapu", 6.74, False), ("kat", 7.04, False), ("dinding", 7.20, True)]),
    (8.95, [("sapu", 7.94, False), ("sarang", 8.18, False), ("labah-labah", 8.44, True)]),
    (9.70, [("boleh", 9.14, False)]),
    (10.95, [("Boleh", 9.72, False), ("bengkok", 9.98, True), ("macam", 10.42, False), ("ni", 10.74, False)]),
    (12.38, [("Lagi", 10.98, False), ("yang", 11.60, False), ("spesialnya", 11.64, True)]),
    (13.40, [("lepas", 12.40, False), ("sarang", 13.02, False)]),
    (14.40, [("labah-labah", 13.42, True), ("ataupun", 14.02, False)]),
    (15.40, [("rambut", 14.44, True), ("ke", 14.90, False), ("melekat", 15.06, False)]),
    (16.00, [("kat", 15.42, False), ("sini", 15.62, False)]),
    (17.40, [("kita", 16.02, False), ("boleh", 16.18, False), ("tanggalkan", 16.42, True), ("dia", 17.02, False)]),
    (18.90, [("Kita", 17.42, False), ("buat", 17.62, False), ("macam", 17.82, False), ("ni", 18.14, False), ("saja", 18.36, False)]),
]
CAPTIONS += [
    (19.95, [("Penyodok", 18.96, True), ("ni", 19.36, False)]),
    (21.30, [("Dia", 20.00, False), ("bergigi", 20.18, True)]),
    (22.65, [("Dan", 21.44, False), ("lagi", 21.58, False), ("spesial", 21.84, True), ("lagi", 22.26, False)]),
    (23.70, [("penyodok", 22.68, False), ("ni", 23.06, False), ("kita", 23.28, False)]),
    (24.80, [("boleh", 23.60, False), ("lipat", 23.76, True), ("macam", 24.18, False), ("tu", 24.48, False)]),
    (25.65, [("Nak", 24.86, False), ("simpan", 24.98, True)]),
    (26.40, [("ini", 25.70, False), ("kita", 25.86, False), ("letak", 26.14, False)]),
    (27.25, [("macam", 26.44, False), ("ni", 26.76, False), ("saja", 27.04, False)]),
    (28.80, [("Lagi", 27.28, False), ("kemas", 28.02, True)]),
    (30.20, [("lagi", 28.84, False), ("menjimatkan", 28.94, False), ("ruang", 29.62, True)]),
]
HOOK = dict(end=3.70, x=40, y=620, kicker="Set penyapu + penyodok", title="Penyapu.", title_at=0.30,
            sub=[(G(("Sapu ", False), ("sarang labah-labah", True)), 1.28),
                 (G(("kat ", False), ("dinding", True), (" pun boleh.", False)), 2.28)])
LABELS = [  # (mula, tamat, teks)
    (5.12, 9.70, "boleh sapu"),
    (24.86, 30.20, "nak simpan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.82, 6.72, G(("Lantai", True), (" ✓", False))),
    (6.74, 7.92, G(("Dinding", True), (" ✓", False))),
    (7.94, 9.70, G(("Labah-labah", True), (" ✓", False))),
    (9.72, 10.96, G(("Boleh ", False), ("bengkok.", True))),
    (11.00, 12.38, G(("Yang ", False), ("spesial.", True))),
    (14.44, 16.00, G(("Rambut ", False), ("melekat?", True))),
    (16.02, 18.90, G(("Senang ", False), ("tanggal.", True))),
    (25.70, 28.80, G(("Lagi ", False), ("kemas.", True))),
    (28.84, 30.20, G(("Jimat ", False), ("ruang.", True))),
]
PANELS = [
    dict(start=18.96, end=24.82, label="penyodok", title=("Penyodok", "bergigi."),
         items=[(20.18, "01", "Bergigi"), (21.40, "02", "Tanggal rambut"), (23.76, "03", G(("Boleh ", False), ("lipat", True)))]),
]
CTA = dict(at=30.22, y=1150, kicker="SAPU LANTAI · DINDING", name=[G(("Set", False)), G(("Penyapu", True))],
           desc=G(("Penyodok bergigi. ", False), ("Boleh lipat", True), (".", False)),
           button="Tekan beg kuning", button_at=30.90)
COVERS = [  # at = masa video ASAL
    dict(at=42.5, label="set penyapu", kicker="Penyodok bergigi", name=[G(("Set", False)), G(("Penyapu", True))],
         points=[G(("Boleh ", False), ("lipat", True)), G(("Lagi ", False), ("kemas", True))]),
    dict(at=2.0, label="boleh sapu", kicker="Sarang labah-labah", name=[G(("Set", False)), G(("Penyapu", True))],
         points=[G(("Lantai · ", False), ("dinding", True)), G(("Kepala ", False), ("boleh bengkok", True))]),
]
