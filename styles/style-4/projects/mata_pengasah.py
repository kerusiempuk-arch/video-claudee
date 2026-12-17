# Mata Pengasah Grinder (Drive 1ueA8InAcGUzJVDz6hyJZehsv2AZLmUiX)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.36, 1.97),   # "aa" selepas "pengasah"
    (13.06, 13.46), # "aa" selepas "nak asah"
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # bunyi barang berlaga antara ayat ("BUNYI PENDEK?", tiada perkataan dalam transkrip ASAL) → buang di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # hujung perkataan sebelum potongan terpotong ("ban…") → semak RMS, mula REMOVE selepas hujung sebenar perkataan
    # gagap perkataan berulang ("pokok, pokok") → simpan perkataan PERTAMA yang lengkap (semak RMS), buang yang kedua
    (4.24, 6.68),   # "okay", "aa, tengok, tengok" – terus ke "set tiga pieces"
    (10.95, 11.40), # "okay?" sebelum "Nak asah parang"
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.5            # video pendek → CTA mula sebaik "Semua boleh." tamat
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 15.57
HEAD_Y = 1450         # baju hijau lime = warna aksen → tajuk di bawah produk (atas jeans)
CAPTION_Y = 1650
LABEL_Y = 46
PHOTO = dict(at=19.0, crop=(180, 960, 720, 540))   # dua mata pengasah dipegang ke kamera (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.04, [("Mata", 0.00, False), ("pengasah", 0.46, True)]),
    (2.20, [("pasang", 1.04, False), ("pada", 1.48, False), ("grinder,", 1.70, True)]),
    (3.10, [("tengok,", 2.22, False), ("boleh", 2.48, False), ("guna.", 2.68, True)]),
    (4.54, [("Set", 3.14, False), ("tiga", 3.50, True), ("pieces", 3.92, False)]),
    (5.62, [("dalam", 4.54, False), ("satu", 4.88, False), ("harga.", 5.18, True)]),
    (6.96, [("Sangat", 5.72, False), ("murah", 6.00, True), ("harga", 6.34, False), ("dia.", 6.72, False)]),
    (8.10, [("Nak", 7.26, False), ("asah", 7.30, False), ("parang,", 7.50, True)]),
    (9.46, [("nak", 8.20, False), ("asah", 8.26, False), ("mata", 8.72, False)]),
    (10.70, [("mesin", 9.46, False), ("rumput,", 9.98, True)]),
    (12.40, [("nak", 11.10, False), ("asah", 11.18, False), ("pisau", 11.62, True), ("ke?", 12.14, False)]),
    (13.20, [("Semua", 12.68, False), ("boleh.", 12.78, True)]),
]
HOOK = dict(end=3.10, x=40, y=880, kicker="Mata grinder", title="Pengasah.", title_at=0.2,
            sub=[(G(("Pasang pada ", False), ("grinder", True)), 1.04),
                 (G((" · boleh ", False), ("guna.", True)), 2.48)])
LABELS = [  # (mula, tamat, teks)
    (7.26, 13.20, "boleh asah"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (7.26, 8.15, G(("Asah ", False), ("parang", True), (" ✓", False))),
    (8.20, 11.05, G(("Mesin ", False), ("rumput", True), (" ✓", False))),
    (11.10, 12.62, G(("Asah ", False), ("pisau", True), (" ✓", False))),
    (12.68, 13.20, G(("Semua ", False), ("boleh.", True))),
]
PANELS = [
    dict(start=3.14, end=7.00, label="set 3 pieces", title=("Satu", "harga."),
         items=[(3.50, "01", G(("Set ", False), ("3 pieces", True))),
                (4.54, "02", G(("Dalam ", False), ("satu harga", True))),
                (5.72, "03", G(("Sangat ", False), ("murah", True)))]),
]
CTA = dict(at=13.22, y=1380, kicker="SET 3 PIECES", name=[G(("Mata", False)), G(("Pengasah", True))],
           desc=G(("Pasang pada grinder. ", False), ("Sangat murah", True), (".", False)),
           button="Tekan beg kuning", button_at=13.40)
COVERS = [  # at = masa ASAL
    dict(at=19.0, y=1300, label="pasang pada grinder", kicker="Set 3 pieces", name=[G(("Mata", False)), G(("Pengasah", True))],
         points=[G(("Asah ", False), ("parang & pisau", True)), G(("Mata ", False), ("mesin rumput", True))]),
    dict(at=17.0, y=1300, label="mata pengasah", kicker="Satu harga", name=[G(("Mata", False)), G(("Pengasah", True))],
         points=[G(("Pasang pada ", False), ("grinder", True))]),
]
