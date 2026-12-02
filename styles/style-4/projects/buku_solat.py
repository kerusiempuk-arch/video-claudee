# Buku Solat – "Sempurnakan Solat Dalam 3 Hari" (Drive 1uqFpfSjm7ez-QNxF4X8byJG4rVKsrNwY)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.30, 12.85),   # "Kata penghantar daripada…" ambilan pertama (ulang)
    (4.00, 5.00),    # okay
    (26.70, 27.98),  # "Kertas sangat," (tersangkut)
    (20.40, 21.00),  # okay
    (30.76, 34.95),  # "Dia mengajar kita daripada…" (tersangkut)
    (38.00, 47.70),  # selak muka surat (bunyi pendek, tiada suara)
    (49.90, 51.22),  # okay, nah
    (60.30, 61.38),  # "ke? aaa"
    (73.46, 74.15),  # okey, nah
    (88.58, 88.95),  # okay
    (94.38, 94.58),  # okay
]
TAIL = 1.0
PUNCH_Y = 0.5         # tiada muka (tangan + produk)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 52.38
HEAD_Y = 165          # tajuk panjang bertindih pil label
LABEL_Y = 46
CAPTION_Y = 1600      # buku di tengah frame → kapsyen di bawah (paras tangan)
PHOTO = dict(at=93.5, crop=(0, 360, 1000, 1000))   # gambar buku (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.90, [("Solat.", 0.00, True)]),
    (2.24, [("Sempurnakan", 0.94, False), ("solat", 1.74, False)]),
    (3.30, [("dalam", 2.24, False), ("3 hari", 2.56, True)]),
    (4.90, [("Kata", 3.40, False), ("pengantar", 3.68, True), ("oleh", 4.48, False)]),
    (6.80, [("Sahibus", 4.96, False), ("Samahah", 5.58, False), ("Datuk Seri", 6.30, False)]),
    (8.90, [("Dr.", 6.84, False), ("Haji", 7.56, False), ("Zulkifli", 8.66, True)]),
    (10.55, [("Mohamad", 9.44, False), ("Al-Bakri", 10.02, True)]),
    (11.75, [("Buku", 10.62, False), ("ni", 10.92, False), ("dalam", 11.28, False)]),
    (13.58, [("dia", 11.78, False), ("cetakan", 12.16, False), ("berwarna", 12.82, True)]),
    (15.35, [("Tulisan", 13.66, False), ("pun", 14.14, False), ("sangat", 14.50, False), ("jelas", 14.90, True)]),
    (16.45, [("Kertas", 15.46, False), ("dia", 15.86, False), ("pun", 16.16, False)]),
    (17.95, [("licin", 16.46, True), ("dan", 16.88, False), ("berkualiti", 17.06, True)]),
    (19.15, [("Dia", 18.06, False), ("mengajar", 18.24, False), ("kita", 18.68, False)]),
    (20.68, [("dari", 19.16, False), ("aspek", 19.78, False), ("solat", 20.16, True)]),
    (21.88, [("Ini", 20.68, False), ("daripada", 20.94, False), ("peringkat", 21.46, False)]),
    (23.54, [("awal", 21.88, True), ("yang", 22.28, False), ("baru", 22.48, False), ("nak belajar", 22.72, False)]),
    (24.64, [("hingga", 23.54, False), ("ke", 24.30, False)]),
    (26.45, [("peringkat", 24.64, False), ("yang", 25.16, False), ("lebih tinggi", 25.70, True)]),
    (27.38, [("Beginner", 26.70, True)]),
    (28.34, [("Intermediate", 27.38, True)]),
    (28.88, [("Advanced", 28.34, True)]),
    (30.60, [("Dia", 28.88, False), ("juga", 29.38, False), ("mengajar", 29.74, False)]),
    (31.95, [("selain", 30.60, False), ("untuk", 31.18, False), ("solat", 31.44, False)]),
    (33.10, [("banyak", 32.24, False), ("lagi", 32.30, False), ("manfaat", 32.60, True)]),
    (34.38, [("kita", 33.10, False), ("boleh", 33.74, False), ("dapat", 34.00, False)]),
    (35.95, [("dengan", 34.38, False), ("membaca", 34.96, False), ("buku ni", 35.42, False)]),
    (37.15, [("Daripada", 36.14, False), ("berwudhu", 36.48, True)]),
    (38.00, [("mandi", 37.38, False), ("wajib", 37.60, True)]),
    (39.20, [("rukun", 38.40, True), ("semua", 38.70, False)]),
    (40.90, [("wirid", 39.44, False), ("doa", 39.74, True), ("selepas solat", 40.10, False)]),
    (42.10, [("panduan", 41.10, False), ("qada", 41.28, True), ("solat", 41.68, False)]),
    (43.40, [("panduan", 42.28, False), ("sujud sahwi", 42.54, True)]),
    (44.26, [("solat", 43.48, False), ("sunat", 43.82, True)]),
    (45.88, [("Sangat", 44.26, False), ("banyak", 44.80, False), ("manfaat", 45.06, True)]),
    (46.60, [("Dia", 45.90, False), ("malu", 46.10, True)]),
    (48.60, [("dia", 46.78, False), ("segan", 46.88, True), ("nak belajar", 47.16, False), ("dengan orang", 47.66, False)]),
]
HOOK = dict(end=3.30, x=40, y=110, kicker="Buku panduan", title="Solat.", title_at=0.20,
            sub=[(G(("Sempurnakan solat ", False)), 0.94), (G(("dalam ", False), ("3 hari.", True)), 2.24)])
LABELS = [  # (mula, tamat, teks)
    (3.40, 10.55, "kata pengantar"),
    (10.62, 17.95, "buku ni"),
    (18.06, 23.50, "belajar solat"),
    (28.95, 44.26, "isi buku"),
    (44.26, 48.60, "untuk siapa"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.40, 10.55, G(("Dr. ", False), ("Zulkifli", True))),
    (10.62, 13.60, G(("Cetakan ", False), ("berwarna.", True))),
    (13.66, 15.40, G(("Tulisan ", False), ("jelas.", True))),
    (15.46, 17.95, G(("Kertas ", False), ("licin.", True))),
    (18.06, 23.50, G(("Aspek ", False), ("solat.", True))),
    (28.95, 36.10, G(("Banyak ", False), ("manfaat.", True))),
    (36.14, 37.34, G(("Wudhu", True), (" ✓", False))),
    (37.38, 38.36, G(("Mandi wajib", True), (" ✓", False))),
    (38.40, 39.40, G(("Rukun", True), (" ✓", False))),
    (39.44, 41.06, G(("Wirid & doa", True), (" ✓", False))),
    (41.10, 42.24, G(("Qada solat", True), (" ✓", False))),
    (42.28, 43.44, G(("Sujud sahwi", True), (" ✓", False))),
    (43.48, 44.26, G(("Solat sunat", True), (" ✓", False))),
    (44.26, 45.88, G(("Sangat ", False), ("banyak.", True))),
    (45.90, 48.60, G(("Malu ", False), ("& segan?", True))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=23.54, end=28.90, label="peringkat", title=("Awal hingga", "lebih tinggi."),
         items=[(26.70, "01", G(("Beginner", True))),
                (27.38, "02", G(("Intermediate", True))),
                (28.34, "03", G(("Advanced", True)))]),
]
CTA = dict(at=48.60, y=1150, kicker="SEMPURNAKAN SOLAT", name=[G(("Buku", False)), G(("Solat", True))],
           desc=G(("Dalam ", False), ("3 hari", True), (" · beginner hingga advanced.", False)),
           button="Tekan beg kuning", button_at=49.40)
COVERS = [  # at = masa ASAL
    dict(at=93.5, label="buku panduan", kicker="Sempurnakan solat dalam 3 hari", name=[G(("Buku", False)), G(("Solat", True))],
         points=[G(("Beginner hingga ", False), ("advanced", True))]),
    dict(at=0.3, label="isi buku", kicker="Kata pengantar Dr. Zulkifli", name=[G(("Buku", False)), G(("Solat", True))],
         points=[G(("Wudhu · ", False), ("rukun", True), (" · sujud sahwi", False))]),
]
