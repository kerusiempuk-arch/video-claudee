# Rod Welding (Drive 1_uyoQQOptFh3qyl9pxSgcSq7-TFoixwx)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # bunyi barang berlaga antara ayat ("BUNYI PENDEK?", tiada perkataan dalam transkrip ASAL) → buang di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # hujung perkataan sebelum potongan terpotong ("ban…") → semak RMS, mula REMOVE selepas hujung sebenar perkataan
    # gagap perkataan berulang ("pokok, pokok") → simpan perkataan PERTAMA yang lengkap (semak RMS), buang yang kedua
    # (mula, tamat),  # "aa" / "okay" / ayat ulang (simpan ayat pembuka/lengkap)
    (6.38, 6.96),    # "nak ia mana" (tak jelas)
    (15.45, 17.96),  # CTA tergantung "Berminat dengan…" + "rod untuk weld…" – simpan ambilan terakhir
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0            # video pendek, butang CTA < 2 s → 1.5 + CTA mula sebaik ayat terakhir tamat
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.68
HEAD_Y = 600
LABEL_Y = 46
PHOTO = dict(at=9.0, crop=(160, 760, 760, 570))   # rod dalam bekas kuning (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.02, [("Rod", 0.00, False), ("welding", 0.50, True)]),
    (2.50, [("atau", 1.02, False), ("welding", 1.56, False), ("rod", 1.80, True)]),
    (3.24, [("dalam", 2.50, False), ("bekas", 2.84, True)]),
    (4.32, [("macam", 3.24, False), ("ni,", 3.48, False)]),
    (5.20, [("harga", 4.32, False), ("memang", 4.86, False)]),
    (5.98, [("sangat", 5.20, False), ("murah.", 5.48, True)]),
    (6.95, [("Nak", 5.98, False), ("buat", 6.26, False), ("welding,", 6.40, True)]),
    (7.70, [("nak", 7.04, False), ("buat", 7.14, False), ("DIY", 7.30, True)]),
    (8.50, [("sendiri", 7.72, False), ("tu", 8.16, False)]),
    (9.44, [("sangat", 8.52, False), ("sesuai,", 8.80, True)]),
    (10.15, [("beli", 9.44, False), ("ni.", 9.82, False)]),
    (11.54, [("Dia", 10.50, False), ("sangat", 10.62, False), ("murah.", 10.90, True)]),
    (12.28, [("Yang", 11.60, False), ("aku", 11.94, False), ("ni", 12.06, False)]),
    (12.96, [("lebih", 12.28, False), ("kurang", 12.46, False)]),
    (13.64, [("100", 12.96, True), ("pieces.", 13.24, False)]),
]
HOOK = dict(end=4.30, x=40, y=620, kicker="untuk welding", title="Rod.", title_at=0.0,
            sub=[(G(("Dalam ", False), ("bekas", True), (".", False)), 2.50)])
LABELS = [  # (mula, tamat, teks)
    (4.32, 5.98, "harga"),
    (5.98, 10.15, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.32, 5.98, G(("Sangat ", False), ("murah.", True))),
    (5.98, 7.00, G(("Buat ", False), ("welding", True), (" ✓", False))),
    (7.04, 8.50, G(("Buat ", False), ("DIY", True), (" ✓", False))),
    (8.52, 10.15, G(("Sangat ", False), ("sesuai.", True))),
]
PANELS = [
    dict(start=10.45, end=13.64, label="rod welding", title=("Sangat", "murah."),
         items=[(10.90, "01", G(("Harga ", False), ("murah", True))),
                (11.60, "02", G(("Siap ", False), ("bekas", True))),
                (12.96, "03", G(("±100 ", True), ("pieces", False)))]),
]
CTA = dict(at=13.64, y=1420, kicker="UNTUK WELDING", name=[G(("Rod", False)), G(("Welding", True))],
           desc=G(("±100 pieces. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=14.00)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=1.5, y=1300, label="untuk welding", kicker="Harga sangat murah", name=[G(("Rod", False)), G(("Welding", True))],
         points=[G(("±100 ", True), ("pieces", False)), G(("Dalam ", False), ("bekas", True))]),
    dict(at=9.0, y=1300, label="rod welding", kicker="Sangat sesuai", name=[G(("Rod", False)), G(("Welding", True))],
         points=[G(("Buat ", False), ("welding", True))]),
]
