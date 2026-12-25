# Kiub Rubik 2 (Drive 1OoKYSwpgANvytRNOGT_vt0rl6PJniNXI)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.42, 2.22),    # "aa"
    (5.74, 6.50),    # "aa"
    (10.06, 10.66),  # "okey"
    (12.56, 13.16),  # "okey"
    (14.42, 15.68),  # "okey" + "aa"
    (16.90, 17.74),  # "aa"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.6
PUNCH_Y = 0.35


# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.44
HEAD_Y = 165
LABEL_Y = 46
CAPTION_Y = 1380
SHADE = True          # baju cerah + lampu hijau di belakang teks
PHOTO = dict(file="styles/style-4/projects/kiub_rubik2_assets/kiub.jpg")   # frame ASAL 19.0 s, dicerahkan
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.46, [("Mainan", 0.20, False), ("kiub", 0.80, True), ("Rubik", 1.00, True)]),
    (2.78, [("untuk", 1.50, False), ("menambahkan", 2.04, False)]),
    (4.34, [("lagi", 2.78, False), ("kreativiti", 3.20, True), ("anak", 3.88, False)]),
    (5.50, [("bagi", 4.42, False), ("benda", 4.78, False), ("ni.", 5.02, False)]),
    (6.18, [("Anak-anak", 5.62, True), ("lebih", 5.96, False)]),
    (7.38, [("senang", 6.20, True), ("nak", 6.52, False), ("belajar.", 6.68, False)]),
    (8.34, [("Aku", 7.44, False), ("belum", 7.56, False), ("belajar", 7.78, False), ("lagi", 8.20, False)]),
    (9.26, [("benda", 8.36, False), ("ni", 8.64, False), ("macam", 8.74, False), ("mana,", 8.92, False)]),
    (10.08, [("nanti", 9.28, False), ("aku", 9.40, False), ("nak", 9.60, False), ("belajar", 9.72, True)]),
    (10.60, [("nak", 10.10, False), ("buat.", 10.30, False)]),
    (11.80, [("Tengok,", 10.66, False), ("sangat", 10.92, False), ("menarik.", 11.20, True)]),
    (13.08, [("Mainan", 11.84, False), ("nampak", 12.28, False), ("simple", 12.58, True)]),
    (14.26, [("tapi", 13.10, False), ("efek", 13.76, False)]),
    (15.50, [("dia", 14.28, False), ("sangat", 14.68, False), ("besar.", 15.02, True)]),
]
HOOK = dict(end=4.34, x=40, y=1070, kicker="Mainan kiub", title="Rubik.", title_at=0.40,
            sub=[(G(("Tambah lagi", False)), 2.04), (G(("kreativiti", True), (" anak.", False)), 3.20)])
LABELS = [(5.62, 7.38, "untuk anak"), (7.44, 10.60, "belum belajar")]
HEADLINES = [
    (5.62, 7.38, G(("Senang ", False), ("belajar", True), (" ✓", True))),
    (7.56, 9.22, G(("Macam ", False), ("mana?", True))),
    (9.28, 10.60, G(("Nak ", False), ("belajar.", True))),
]
PANELS = [
    dict(start=10.64, end=15.55, label="kiub rubik", title=("Sangat", "menarik."),
         items=[(11.30, "01", G(("Tambah ", False), ("kreativiti", True))), (12.28, "02", G(("Nampak ", False), ("simple", True))),
                (13.76, "03", G(("Efek sangat ", False), ("besar", True)))]),
]
CTA = dict(at=15.62, y=1230, kicker="MAINAN ANAK", name=[G(("Kiub", False)), G(("Rubik", True))],
           desc=G(("Efek ", False), ("besar", True), (".", False)),
           button="Tekan beg kuning", button_at=16.10)
# cover guna salinan cerah: ffmpeg -i raw.mp4 -vf eq=gamma=1.35:contrast=1.06:saturation=1.12 raw_cover.mp4
COVERS = [  # at = masa ASAL
    dict(at=24.6, y=660, label="mainan anak", kicker="Tambah kreativiti", name=[G(("Kiub", False)), G(("Rubik", True))],
         points=[G(("Senang ", False), ("belajar", True))]),
    dict(at=19.0, label="sangat menarik", kicker="Nampak simple", name=[G(("Kiub", False)), G(("Rubik", True))],
         points=[G(("Efek sangat ", False), ("besar", True))]),
]
