# Engine Degreaser – demo brus (Drive 1EuNPMpdgvtXhYt3OAKHQPXL-XNfGJOQP)
REMOVE = [
    (8.44, 8.84),    # "okay"
    (11.46, 12.74),  # "okay, tengok"
    (16.30, 17.56),  # "okay, tengok"
    (18.28, 19.90),  # "alah kok ni la pulok" (owner: buang)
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
END = 36.75
HEAD_Y = 165          # tajuk hanya semasa demo enjin (tiada muka); babak muka guna hook + panel
LABEL_Y = 46
CAPTION_Y = 1640      # bawah botol / tangan
PHOTO = dict(at=59.0, crop=(430, 870, 640, 480))
G = lambda *p: list(p)
CAPTIONS = [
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
    (14.22, [("Kelodak", 13.70, False)]),
    (14.91, [("Tengok,", 14.28, False)]),
    (16.06, [("kehitaman", 15.36, False), ("tu", 15.92, False)]),
    (17.06, [("dah", 16.08, False), ("keluar", 16.20, False), ("dah.", 16.60, False)]),
    (18.12, [("Jadinya,", 17.20, False), ("lepas", 17.90, False), ("tu", 18.06, False)]),
    (19.84, [("kita", 18.14, False), ("siram", 18.82, False), ("dengan", 19.22, False), ("air,", 19.46, False)]),
    (20.60, [("lepas", 19.88, False), ("kita", 19.96, False), ("buat", 20.20, False), ("ni", 20.44, False)]),
    (22.38, [("kita", 20.64, False), ("akan", 20.94, False), ("nampak", 21.16, False), ("hasil dia.", 21.74, False)]),
    (23.51, [("Lepas", 22.40, False), ("aku", 22.62, False), ("cuci,", 22.90, False)]),
    (25.21, [("aku", 23.72, False), ("siram", 24.00, False), ("dengan", 24.42, False), ("air", 24.62, False), ("pula.", 24.94, False)]),
    (26.64, [("Kita", 25.48, False), ("tengok", 25.70, False), ("hasil dia,", 26.04, False)]),
    (27.60, [("ini", 26.68, False), ("baru", 27.00, False), ("sikit,", 27.22, False)]),
    (28.66, [("baru", 27.62, False), ("aku", 27.86, False), ("buat", 28.08, False), ("ni.", 28.56, False)]),
    (29.52, [("Warna", 28.70, False), ("dia,", 29.10, False)]),
    (30.34, [("kulit", 29.54, False), ("enjin", 29.86, False)]),
    (31.40, [("dah", 30.42, False), ("bersinar", 30.64, False)]),
    (32.66, [("seperti", 31.42, False), ("baru", 31.78, False), ("kembali.", 32.12, False)]),
]
HOOK = dict(end=4.50, x=370, y=790, kicker="Enjin kelodak?", title="Degreaser.", title_at=0.54,
            sub=[(G(("Enjin ", False), ("kereta", True)), 2.56),
                 (G((" · enjin ", False), ("motor", True)), 3.48)])
LABELS = [
    (8.12, 10.40, "pakai benda ni"),
    (10.50, 17.06, "cara guna"),
    (25.48, 32.56, "hasil"),
]
HEADLINES = [
    (10.50, 12.05, G(("Senang ", False), ("saja.", True))),
    (12.08, 13.62, G(("Berus ", False), ("diberi", True), (" ✓", False))),
    (13.70, 15.30, G(("Kelodak", True), (" ✗", False))),
    (15.36, 17.11, G(("Hitam dah ", False), ("keluar.", True))),
    (17.90, 19.84, G(("Lepas tu ", False), ("siram.", True))),
    (20.64, 22.38, G(("Nampak ", False), ("hasil.", True))),
    (23.72, 25.31, G(("Siram ", False), ("air", True), (" ✓", False))),
    (25.48, 26.64, G(("Tengok ", False), ("hasil.", True))),
    (28.70, 31.38, G(("Dah ", False), ("bersinar", True), (" ✓", False))),
    (31.42, 32.64, G(("Seperti ", False), ("baru", True), (" ✓", False))),
]
PANELS = [
    dict(start=4.55, end=8.05, label="masalah enjin", title=("Air saja", "tak tanggal."),
         items=[(4.70, "01", G(("Dah ", False), ("berminyak", True))),
                (5.46, "02", G(("Dah ", False), ("berkelodak", True))),
                (6.68, "03", G(("Basuh air ", False), ("✗", True)))]),
]
CTA = dict(at=32.71, y=1150, kicker="ENJIN BERSINAR", name=[G(("Engine", False)), G(("Degreaser", True))],
           desc=G(("Minyak & kelodak tanggal. ", False), ("Siap berus", True), (".", False)),
           button="Tekan beg kuning", button_at=33.82,
           photo_y=1480, photo_right=110)   # kanan bawah – muka bergerak ke kanan di hujung, botol sebenar di dada
COVERS = [  # at = masa ASAL
    dict(at=59.0, label="enjin kereta & motor", kicker="Enjin kelodak?", name=[G(("Engine", False)), G(("Degreaser", True))],
         points=[G(("Bersinar ", False), ("seperti baru", True))]),
    dict(at=50.5, label="hasil", kicker="Siap berus", name=[G(("Engine", False)), G(("Degreaser", True))],
         points=[G(("Kehitaman ", False), ("dah keluar", True))]),
]
