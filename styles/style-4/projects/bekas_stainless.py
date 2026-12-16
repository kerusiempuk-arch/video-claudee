# Set Bekas Stainless Steel (Drive 18OumRFpETuqUHypZCCGEmi_TkMg8n2jV)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.70, 5.95),  # bunyi bekas berlaga antara "hidangan," … "nak letak"
    (8.40, 8.95),  # "okey"
    (10.90, 11.52),  # bunyi bekas selepas "sekali."
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # bunyi barang berlaga antara ayat ("BUNYI PENDEK?", tiada perkataan dalam transkrip ASAL) → buang di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # hujung perkataan sebelum potongan terpotong ("ban…") → semak RMS, mula REMOVE selepas hujung sebenar perkataan
    # gagap perkataan berulang ("pokok, pokok") → simpan perkataan PERTAMA yang lengkap (semak RMS), buang yang kedua
    # (mula, tamat),  # "aa" / "okay" / ayat ulang (simpan ayat pembuka/lengkap)
]
SRC_END = 21.60
TAIL = 1.0            # video pendek, butang CTA < 2 s → 1.5 + CTA mula sebaik ayat terakhir tamat
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.38
HEAD_Y = 1490         # kepala di bucu atas + produk dipegang di dada → tajuk bawah produk (atas meja)
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=6.0, crop=(60, 1050, 860, 650))   # timbunan bekas dipegang depan badan (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.22, [("Set", 0.30, False), ("bekas", 0.74, True)]),
    (2.14, [("stainless", 1.22, True), ("steel.", 1.50, True)]),
    (3.30, [("Dia", 2.16, False), ("tak", 2.30, False), ("berkarat.", 2.48, True)]),
    (4.80, [("Nak", 3.56, False), ("letak", 3.62, False), ("hidangan,", 4.00, True)]),
    (6.40, [("nak", 4.90, False), ("letak", 4.94, False), ("kacang", 5.28, True), ("ke,", 5.94, False)]),
    (7.20, [("semua", 6.46, False), ("boleh.", 6.78, True)]),
    (8.18, [("Siap", 7.24, False), ("bagi", 7.40, False), ("penutup", 7.66, True)]),
    (9.10, [("lagi", 8.18, False), ("sekali.", 8.44, False)]),
    (10.28, [("Beli", 9.16, False), ("ini", 9.40, False), ("dengan", 9.60, False)]),
    (10.80, [("satu", 9.88, True), ("set,", 10.28, True)]),
    (12.00, [("dapat", 10.82, False), ("satu", 10.92, False), ("harga.", 11.24, True)]),
    (12.86, [("Harga", 12.04, False), ("memang", 12.34, False), ("sangat", 12.60, False)]),
    (13.60, [("berbaloi.", 12.86, True)]),
]
HOOK = dict(end=3.30, x=40, y=1280, kicker="Set dapur", title="Bekas.", title_at=0.0,
            sub=[(G(("Stainless steel", True), (" · ", False)), 1.22),
                 (G(("Tak ", False), ("berkarat", True)), 2.30)])
LABELS = [  # (mula, tamat, teks)
    (3.56, 7.08, "boleh letak"),
    (12.04, 13.46, "harga"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.56, 4.84, G(("Letak ", False), ("hidangan", True), (" ✓", False))),
    (4.90, 6.42, G(("Letak ", False), ("kacang", True), (" ✓", False))),
    (6.46, 7.10, G(("Semua ", False), ("boleh.", True))),
    (12.04, 13.50, G(("Sangat ", False), ("berbaloi.", True))),
]
PANELS = [
    dict(start=7.24, end=11.95, label="satu set", title=("Siap", "penutup."),
         items=[(7.66, "01", G(("Ada ", False), ("penutup", True))),
                (9.88, "02", G(("Satu ", False), ("set", True))),
                (10.92, "03", G(("Satu ", False), ("harga", True)))]),
]
CTA = dict(at=13.64, y=1150, kicker="STAINLESS STEEL", name=[G(("Set", False)), G(("Bekas", True))],
           desc=G(("Siap penutup. ", False), ("Tak berkarat", True), (".", False)),
           button="Tekan beg kuning", button_at=14.00)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=3.0, y=1290, label="satu set", kicker="Siap penutup", name=[G(("Set", False)), G(("Bekas", True))],
         points=[G(("Stainless ", False), ("steel", True)), G(("Tak ", False), ("berkarat", True))]),
    dict(at=20.5, label="boleh letak", kicker="Hidangan, kacang", name=[G(("Set", False)), G(("Bekas", True))],
         points=[G(("Harga ", False), ("berbaloi", True))]),
]
