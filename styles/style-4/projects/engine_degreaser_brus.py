# Engine Degreaser – demo brus (Drive 1EuNPMpdgvtXhYt3OAKHQPXL-XNfGJOQP)
REMOVE = [
    (8.44, 8.84),    # "okay"
    (11.46, 12.74),  # "okay, tengok"
    (16.30, 17.56),  # "okay, tengok"
    (21.30, 21.98),  # "okay" selepas "tengok"
    (31.46, 35.92),  # "okay, nanti dulu…" + "haa" (sampingan)
    (39.38, 42.66),  # "kita tengok" (ulang – simpan "kita tengok hasil dia") + "okay"
    (46.32, 48.42),  # "haa, tengok"
    (52.76, 56.18),  # jeda, tunduk ambil botol
]
SRC_END = 60.40
TAIL = 0.65
PUNCH_Y = 0.35

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 38.29
HEAD_Y = 165          # tajuk hanya semasa demo enjin (tiada muka); babak muka guna hook + panel
LABEL_Y = 46
CAPTION_Y = 1640      # bawah botol / tangan
PHOTO = dict(at=59.0, crop=(430, 870, 640, 480))
G = lambda *p: list(p)
CAPTIONS = [  # perkataan tak jelas ("alah kau… buruk" 14.4–15.4) tiada kapsyen
    (1.40, [("Engine", 0.05, False), ("degreaser", 0.54, True)]),
    (2.45, [("Masalah", 1.54, False)]),
    (3.40, [("enjin", 2.56, False), ("kereta,", 2.82, True)]),
    (4.40, [("enjin", 3.48, False), ("motor", 3.76, True)]),
    (5.28, [("dah", 4.58, False), ("berminyak,", 4.70, True)]),
    (6.10, [("dah", 5.34, False), ("berkelodak,", 5.46, True)]),
    (7.02, [("basuh", 6.16, False), ("dengan", 6.46, False), ("air", 6.68, True)]),
    (7.86, [("dia", 7.10, False), ("tak", 7.18, False), ("tanggal.", 7.34, True)]),
    (9.40, [("Sekarang", 8.12, False), ("aku", 8.76, False), ("buat", 9.22, False)]),
    (10.35, [("pakai", 9.44, False), ("benda", 9.80, False), ("ni.", 10.04, True)]),
    # demo enjin: kapsyen putih sahaja (hijau tenggelam atas pelindung haba yang cerah)
    (11.32, [("Senang", 10.50, False), ("saja", 10.92, False)]),
    (12.42, [("menggunakan", 11.36, False), ("berus", 12.08, False)]),
    (13.65, [("yang", 12.44, False), ("dia", 12.56, False), ("beri", 12.78, False), ("ni saja.", 13.10, False)]),
    (14.36, [("Kelodak", 13.70, False)]),
    (16.45, [("Tengok,", 15.82, False)]),
    (17.60, [("kehitaman", 16.90, False), ("tu", 17.46, False)]),
    (18.60, [("dah", 17.62, False), ("keluar", 17.74, False), ("dah.", 18.14, False)]),
    (19.66, [("Jadinya,", 18.74, False), ("lepas", 19.44, False), ("tu", 19.60, False)]),
    (21.38, [("kita", 19.68, False), ("siram", 20.36, False), ("dengan", 20.76, False), ("air,", 21.00, False)]),
    (22.14, [("lepas", 21.42, False), ("kita", 21.50, False), ("buat", 21.74, False), ("ni", 21.98, False)]),
    (23.92, [("kita", 22.18, False), ("akan", 22.48, False), ("nampak", 22.70, False), ("hasil dia.", 23.28, False)]),
    (25.05, [("Lepas", 23.94, False), ("aku", 24.16, False), ("cuci,", 24.44, False)]),
    (26.75, [("aku", 25.26, False), ("siram", 25.54, False), ("dengan", 25.96, False), ("air", 26.16, False), ("pula.", 26.48, False)]),
    (28.18, [("Kita", 27.02, False), ("tengok", 27.24, False), ("hasil dia,", 27.58, False)]),
    (29.14, [("ini", 28.22, False), ("baru", 28.54, False), ("sikit,", 28.76, False)]),
    (30.20, [("baru", 29.16, False), ("aku", 29.40, False), ("buat", 29.62, False), ("ni.", 30.10, False)]),
    (31.06, [("Warna", 30.24, False), ("dia,", 30.64, False)]),
    (31.88, [("kulit", 31.08, False), ("enjin", 31.40, False)]),
    (32.94, [("dah", 31.96, False), ("bersinar", 32.18, False)]),
    (34.20, [("seperti", 32.96, False), ("baru", 33.32, False), ("kembali.", 33.66, False)]),
]
HOOK = dict(end=4.50, x=370, y=790, kicker="Enjin kelodak?", title="Degreaser.", title_at=0.54,
            sub=[(G(("Enjin ", False), ("kereta", True)), 2.56),
                 (G((" · enjin ", False), ("motor", True)), 3.48)])
LABELS = [
    (8.12, 10.40, "pakai benda ni"),
    (10.50, 18.60, "cara guna"),
    (27.02, 34.10, "hasil"),
]
HEADLINES = [
    (10.50, 12.05, G(("Senang ", False), ("saja.", True))),
    (12.08, 13.62, G(("Berus ", False), ("diberi", True), (" ✓", False))),
    (13.70, 15.50, G(("Kelodak", True), (" ✗", False))),
    (16.90, 18.65, G(("Hitam dah ", False), ("keluar.", True))),
    (19.44, 21.38, G(("Lepas tu ", False), ("siram.", True))),
    (22.18, 23.92, G(("Nampak ", False), ("hasil.", True))),
    (25.26, 26.85, G(("Siram ", False), ("air", True), (" ✓", False))),
    (27.02, 28.18, G(("Tengok ", False), ("hasil.", True))),
    (30.24, 32.92, G(("Dah ", False), ("bersinar", True), (" ✓", False))),
    (32.96, 34.18, G(("Seperti ", False), ("baru", True), (" ✓", False))),
]
PANELS = [
    dict(start=4.55, end=8.05, label="masalah enjin", title=("Air saja", "tak tanggal."),
         items=[(4.70, "01", G(("Dah ", False), ("berminyak", True))),
                (5.46, "02", G(("Dah ", False), ("berkelodak", True))),
                (6.68, "03", G(("Basuh air ", False), ("✗", True)))]),
]
CTA = dict(at=34.25, y=1150, kicker="ENJIN BERSINAR", name=[G(("Engine", False)), G(("Degreaser", True))],
           desc=G(("Minyak & kelodak tanggal. ", False), ("Siap berus", True), (".", False)),
           button="Tekan beg kuning", button_at=35.36,
           photo_y=1480, photo_right=110)   # kanan bawah – muka bergerak ke kanan di hujung, botol sebenar di dada
COVERS = [  # at = masa ASAL
    dict(at=59.0, label="enjin kereta & motor", kicker="Enjin kelodak?", name=[G(("Engine", False)), G(("Degreaser", True))],
         points=[G(("Bersinar ", False), ("seperti baru", True))]),
    dict(at=50.5, label="hasil", kicker="Siap berus", name=[G(("Engine", False)), G(("Degreaser", True))],
         points=[G(("Kehitaman ", False), ("dah keluar", True))]),
]
