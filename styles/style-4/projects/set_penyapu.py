# Set penyapu + penyodok lipat (Drive 1OuyXhsGgvYo-6RcXqc2PU5LRIKSpRC9r)
REMOVE = [
    (0.00, 1.77),    # "haa" + "aku nak" (saat pertama – permintaan owner)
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
END = 32.45
HEAD_Y = 800          # berdiri, kepala di atas frame dalam shot dekat → tajuk paras dada
LABEL_Y = 46
CAPTION_Y = 1380
PHOTO = dict(at=40.5, crop=(250, 1000, 560, 420))   # set berlipat (penyapu + penyodok)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.45, [("Sapu", 0.00, True)]),
    (1.43, [("sarang", 0.46, False), ("labah-labah", 0.78, True)]),
    (2.06, [("kat", 1.46, False), ("dinding", 1.68, True)]),
    (2.78, [("pun", 2.08, False), ("boleh", 2.32, False)]),
    (4.28, [("Ini", 3.04, False), ("penyapu", 3.38, True), ("ni", 4.02, False)]),
    (4.98, [("Selain", 4.30, False), ("daripada", 4.54, False)]),
    (5.88, [("nak", 4.82, False), ("sapu", 5.00, False), ("kat", 5.32, False), ("lantai", 5.42, True)]),
    (7.08, [("sapu", 5.92, False), ("kat", 6.22, False), ("dinding", 6.38, True)]),
    (8.13, [("sapu", 7.12, False), ("sarang", 7.36, False), ("labah-labah", 7.62, True)]),
    (8.88, [("boleh", 8.32, False)]),
    (10.13, [("Boleh", 8.90, False), ("bengkok", 9.16, True), ("macam", 9.60, False), ("ni", 9.92, False)]),
    (11.56, [("Lagi", 10.16, False), ("yang", 10.78, False), ("spesialnya", 10.82, True)]),
    (12.58, [("lepas", 11.58, False), ("sarang", 12.20, False)]),
    (13.58, [("labah-labah", 12.60, True), ("ataupun", 13.20, False)]),
    (14.58, [("rambut", 13.62, True), ("ke", 14.08, False), ("melekat", 14.24, False)]),
    (15.18, [("kat", 14.60, False), ("sini", 14.80, False)]),
    (16.58, [("kita", 15.20, False), ("boleh", 15.36, False), ("tanggalkan", 15.60, True), ("dia", 16.20, False)]),
    (18.08, [("Kita", 16.60, False), ("buat", 16.80, False), ("macam", 17.00, False), ("ni", 17.32, False), ("saja", 17.54, False)]),
]
CAPTIONS += [
    (19.13, [("Penyodok", 18.14, True), ("ni", 18.54, False)]),
    (20.48, [("Dia", 19.18, False), ("bergigi", 19.36, True)]),
    (21.83, [("Dan", 20.62, False), ("lagi", 20.76, False), ("spesial", 21.02, True), ("lagi", 21.44, False)]),
    (22.88, [("penyodok", 21.86, False), ("ni", 22.24, False), ("kita", 22.46, False)]),
    (23.98, [("boleh", 22.78, False), ("lipat", 22.94, True), ("macam", 23.36, False), ("tu", 23.66, False)]),
    (24.83, [("Nak", 24.04, False), ("simpan", 24.16, True)]),
    (25.58, [("ini", 24.88, False), ("kita", 25.04, False), ("letak", 25.32, False)]),
    (26.43, [("macam", 25.62, False), ("ni", 25.94, False), ("saja", 26.22, False)]),
    (27.98, [("Lagi", 26.46, False), ("kemas", 27.20, True)]),
    (29.38, [("lagi", 28.02, False), ("menjimatkan", 28.12, False), ("ruang", 28.80, True)]),
]
HOOK = dict(end=2.88, x=40, y=620, kicker="Set penyapu + penyodok", title="Penyapu.", title_at=0.10,
            sub=[(G(("Sapu ", False), ("sarang labah-labah", True)), 0.20),
                 (G(("kat ", False), ("dinding", True), (" pun boleh.", False)), 1.46)])
LABELS = [  # (mula, tamat, teks)
    (4.30, 8.88, "boleh sapu"),
    (24.04, 29.38, "nak simpan"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (5.00, 5.90, G(("Lantai", True), (" ✓", False))),
    (5.92, 7.10, G(("Dinding", True), (" ✓", False))),
    (7.12, 8.88, G(("Labah-labah", True), (" ✓", False))),
    (8.90, 10.14, G(("Boleh ", False), ("bengkok.", True))),
    (10.18, 11.56, G(("Yang ", False), ("spesial.", True))),
    (13.62, 15.18, G(("Rambut ", False), ("melekat?", True))),
    (15.20, 18.08, G(("Senang ", False), ("tanggal.", True))),
    (24.88, 27.98, G(("Lagi ", False), ("kemas.", True))),
    (28.02, 29.38, G(("Jimat ", False), ("ruang.", True))),
]
PANELS = [
    dict(start=18.14, end=24.00, label="penyodok", title=("Penyodok", "bergigi."),
         items=[(19.36, "01", "Bergigi"), (20.58, "02", "Tanggal rambut"), (22.94, "03", G(("Boleh ", False), ("lipat", True)))]),
]
CTA = dict(at=29.40, y=1150, kicker="SAPU LANTAI · DINDING", name=[G(("Set", False)), G(("Penyapu", True))],
           desc=G(("Penyodok bergigi. ", False), ("Boleh lipat", True), (".", False)),
           button="Tekan beg kuning", button_at=30.08)
COVERS = [  # at = masa video ASAL
    dict(at=42.5, label="set penyapu", kicker="Penyodok bergigi", name=[G(("Set", False)), G(("Penyapu", True))],
         points=[G(("Boleh ", False), ("lipat", True)), G(("Lagi ", False), ("kemas", True))]),
    dict(at=2.0, label="boleh sapu", kicker="Sarang labah-labah", name=[G(("Set", False)), G(("Penyapu", True))],
         points=[G(("Lantai · ", False), ("dinding", True)), G(("Kepala ", False), ("boleh bengkok", True))]),
]
