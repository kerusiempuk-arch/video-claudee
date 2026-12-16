# Payung Auto (Drive 17ShmgMS584RN0cvhvEEKs90OUl9RvmBa)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # bunyi barang berlaga antara ayat ("BUNYI PENDEK?", tiada perkataan dalam transkrip ASAL) → buang di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # hujung perkataan sebelum potongan terpotong ("ban…") → semak RMS, mula REMOVE selepas hujung sebenar perkataan
    # gagap perkataan berulang ("pokok, pokok") → simpan perkataan PERTAMA yang lengkap (semak RMS), buang yang kedua
    (0.00, 0.56),    # "aa"
    (4.45, 4.81),    # "okey"
    (6.55, 7.07),    # "aa"
    (14.30, 15.20),  # "okey"
    (18.55, 19.05),  # "aa"
    (19.90, 20.50),  # bunyi pendek antara "tengok" dan "kemudian"
    (23.75, 24.62),  # "aa"
    (27.08, 27.83),  # jeda "pemegang dia, … dia"
    (29.10, 30.46),  # mula tergantung "ca-" sebelum "kita boleh cangkuk"
    (33.18, 33.44),  # "okay"
]
SRC_END = 39.75
TAIL = 1.0            # video pendek, butang CTA < 2 s → 1.5 + CTA mula sebaik ayat terakhir tamat
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 30.32
HEAD_Y = 800          # berdiri, kepala di atas frame (shot lebar + close-up)
LABEL_Y = 46
PHOTO = dict(at=1.0, crop=(100, 200, 980, 720))   # payung terbuka (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.95, [("Musim", 0.00, False), ("hujan", 0.20, True)]),
    (1.86, [("sekarang", 0.58, False), ("ni", 1.16, False)]),
    (2.84, [("elok", 1.88, False), ("sangatlah", 2.16, True)]),
    (3.90, [("dapat", 2.84, False), ("payung", 3.08, True), ("macam ni", 3.46, False)]),
    (4.56, [("Payung", 3.98, False), ("ni", 4.28, False)]),
    (5.58, [("saiz", 4.60, False), ("dia", 4.86, False), ("besar", 5.14, True)]),
    (6.84, [("Dua orang", 5.68, True), ("pun", 6.12, False), ("boleh", 6.44, False)]),
    (8.52, [("Dia ada", 7.24, False), ("pelbagai", 7.58, False), ("warna", 7.96, True)]),
    (9.62, [("Ini", 8.68, False), ("payung", 8.78, False), ("auto", 9.14, True)]),
    (10.66, [("Setiap", 9.80, False), ("jejari", 10.14, True)]),
    (12.14, [("dia ada", 10.86, False), ("spring", 11.14, True), ("macam ni", 11.48, False)]),
    (12.82, [("Fungsi", 12.26, False), ("dia", 12.58, False)]),
    (13.56, [("untuk", 12.94, False), ("nak", 13.02, False), ("tutup", 13.20, True)]),
    (14.26, [("dia", 13.58, False), ("akan", 13.76, False), ("berlipat", 13.90, True)]),
    (15.28, [("dengan", 14.26, False), ("sendiri", 14.50, True), ("Tengok", 15.14, False)]),
    (16.76, [("Kemudian", 15.56, False), ("dah", 16.38, False), ("siap", 16.48, False)]),
    (17.60, [("kita", 16.84, False), ("ikat", 17.10, True), ("saja", 17.40, False)]),
    (18.36, [("dengan", 17.60, False), ("tali", 17.86, True), ("ni", 18.24, False)]),
    (19.98, [("Tengok", 18.54, False), ("sangat", 18.90, False), ("senang", 19.16, True)]),
    (21.82, [("Pemegang", 20.14, True), ("dia", 20.58, False), ("macam ni", 21.38, False)]),
    (22.75, [("Kita", 21.90, False), ("boleh", 22.04, False)]),   # perkataan selepas tak jelas → tiada kapsyen
    (23.66, [("kita", 22.80, False), ("boleh", 22.98, False), ("gantung", 23.14, True)]),
    (24.46, [("kat", 23.50, False), ("tali", 23.66, True)]),
    (25.90, [("Pegang", 24.88, False), ("tengok", 25.46, False)]),
    (27.20, [("kemas", 26.02, True), ("menarik", 26.60, True)]),
]
HOOK = dict(end=3.95, x=40, y=60, kicker="Musim hujan sekarang ni", title="Payung.", title_at=0.3,
            sub=[(G(("Elok ", False), ("sangatlah", True), (".", False)), 1.88)])
LABELS = [  # (mula, tamat, teks)
    (3.98, 8.60, "payung ni"),
    (9.80, 12.20, "setiap jejari"),
    (20.14, 24.50, "pemegang"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.60, 5.64, G(("Saiz ", False), ("besar.", True))),
    (5.68, 7.20, G(("Dua orang", True), (" ✓", False))),
    (7.24, 8.62, G(("Pelbagai ", False), ("warna.", True))),
    (8.68, 9.76, G(("Payung ", False), ("auto.", True))),
    (10.86, 12.20, G(("Ada ", False), ("spring.", True))),
    (13.20, 15.50, G(("Lipat ", False), ("sendiri.", True))),
    (21.38, 24.50, G(("Gantung ", False), ("kat tali", True), (" ✓", False))),
    (24.88, 27.20, G(("Kemas, ", False), ("menarik.", True))),
]
PANELS = [
    dict(start=15.56, end=20.06, label="payung auto", title=("Sangat", "senang."),
         items=[(15.70, "01", "Lipat sendiri"), (17.10, "02", "Ikat dengan tali"), (19.16, "03", G(("Sangat ", False), ("senang", True)))]),
]
CTA = dict(at=27.24, y=1150, kicker="MUSIM HUJAN", name=[G(("Payung", False)), G(("Auto", True))],
           desc=G(("Saiz besar. ", False), ("Lipat sendiri", True), (".", False)), button="Tekan beg kuning", button_at=27.90)
COVERS = [  # at = masa ASAL
    dict(at=1.0, label="musim hujan", kicker="Saiz besar", name=[G(("Payung", False)), G(("Auto", True))],
         points=[G(("Dua orang ", False), ("pun boleh", True))]),
    dict(at=10.5, label="payung auto", kicker="Lipat sendiri", name=[G(("Payung", False)), G(("Auto", True))],
         points=[G(("Spring ", False), ("setiap jejari", True)), G(("Pelbagai ", False), ("warna", True))]),
]
