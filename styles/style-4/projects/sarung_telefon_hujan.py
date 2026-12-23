# Sarung Telefon kalis hujan (Drive 1JKYHC2_MqWz-vhUZSFPnDCr5-Z2qFf3f) — produk sama pernah: styles/style-4/projects/sarung_waterproof.py
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.44),    # senyap di awal
    (2.92, 4.87),    # "okay" + "dengan masuk," (mula semula → simpan "dengan letak telefon dalam ni")
    (8.22, 8.90),    # "haa" sebelum "ni siap ada"
    (19.24, 21.16),  # bunyi klik + jeda + "haa" sebelum "senang"
    (28.26, 28.64),  # "aa" sebelum "ni kita masuk"
    (29.32, 30.22),  # "wire cab-" (tersangkut → simpan "wire cable pengecas")
    (33.90, 34.90),  # "okey" + jeda
]
SRC_END = 38.40
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.25
HEAD_Y = 640          # kepala dekat atas frame → tajuk paras dada; shot dekat (10.4–14.8) tanpa tajuk supaya butang nampak
LABEL_Y = 46
CAPTION_Y = 1500      # bawah produk (dipegang di pinggang)
PHOTO = dict(at=36.4, crop=(0, 530, 790, 595))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
# tak jelas (tiada kapsyen, suara kekal): selepas "hujan" (2.02–2.46) dan sebelum "apa semua" (17.42–18.44)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.30, [("Sarung", 0.00, False), ("telefon", 0.54, True)]),
    (2.00, [("hujan", 1.50, True)]),
    (4.20, [("Dengan", 2.50, False), ("letak telefon", 2.74, False), ("dalam ni", 3.60, False)]),
    (5.00, [("lagi", 4.28, False), ("selamat", 4.44, True)]),
    (5.80, [("Dia", 5.02, False), ("tak basah", 5.16, True)]),
    (7.24, [("Siap ada", 5.82, False), ("2 butang", 6.22, True), ("lagi", 6.86, False)]),
    (9.10, [("Kita", 7.28, False), ("masukkan", 7.48, False), ("telefon", 7.96, True), ("dalam ni", 8.38, False)]),
    (10.36, [("Ini pun", 9.22, False), ("ada", 9.48, False), ("seal", 9.80, True), ("dia", 10.00, False)]),
    (11.50, [("Kita", 10.46, False), ("masukkan", 10.66, False), ("telefon", 11.02, False)]),
    (12.50, [("kita", 11.56, False), ("seal", 11.98, True), ("dia", 12.18, False)]),
    (13.66, [("Kemudian", 12.56, False), ("sekali lagi", 13.14, False)]),
    (14.80, [("kita", 13.70, False), ("buttonkan", 13.96, True), ("dia", 14.52, False)]),
    (16.24, [("Senang", 14.84, True), ("macam tu", 15.38, False), ("sahaja", 15.76, False)]),
    (17.42, [("Warna", 16.30, False), ("jernih", 16.60, True)]),
    (18.90, [("apa semua", 18.44, False)]),
    (19.86, [("dia", 18.94, False), ("tak ada", 19.04, False), ("masalah", 19.24, True)]),
    (20.56, [("Nak", 19.90, False), ("cas", 20.10, True)]),
    (21.44, [("tak payah", 20.62, True), ("nak buka", 20.96, False)]),
    (22.20, [("Ni kita", 21.46, False), ("masuk", 21.84, False)]),
    (23.34, [("wire cable", 22.24, True), ("pengecas", 22.88, False)]),
    (24.86, [("kat", 23.34, False), ("belah bawah", 23.54, True), ("ni sahaja", 24.06, False)]),
    (25.86, [("Tadi", 24.96, False), ("ada", 25.10, False), ("seal", 25.38, True), ("dia", 25.64, False)]),
    (26.88, [("Sangat", 25.90, False), ("murah", 26.20, True), ("harga", 26.48, False)]),
]
HOOK = dict(end=2.46, x=40, y=640, kicker="Sarung telefon", title="Tak basah.", title_at=0.30,
            sub=[(G(("Bila ", False), ("hujan", True)), 1.50)])
LABELS = [  # (mula, tamat, teks)
    (9.22, 14.80, "cara guna"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.60, 4.24, G(("Letak ", False), ("telefon.", True))),
    (4.28, 5.00, G(("Lagi ", False), ("selamat", True), (" ✓", False))),
    (5.02, 5.80, G(("Tak ", False), ("basah", True), (" ✓", False))),
    (5.82, 7.24, G(("Ada ", False), ("2 butang", True), (" ✓", False))),
    (7.28, 9.18, G(("Masukkan ", False), ("telefon.", True))),
    (9.22, 10.36, G(("Ada ", False), ("seal", True), (" ✓", False))),
    (14.84, 16.26, G(("Senang ", True), ("sahaja.", False))),
    (16.30, 17.80, G(("Warna ", False), ("jernih.", True))),
    (18.94, 19.86, G(("Tak ada ", False), ("masalah.", True))),
    (25.90, 26.86, G(("Sangat ", False), ("murah.", True))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=19.90, end=25.86, label="nak cas", title=("Boleh", "cas."),
         items=[(20.62, "01", G(("Tak payah ", False), ("buka", True))),
                (22.24, "02", G(("Kabel ", False), ("belah bawah", True))),
                (25.10, "03", G(("Ada ", False), ("seal", True)))]),
]
CTA = dict(at=26.90, y=1150, kicker="TAK BASAH", name=[G(("Sarung", False)), G(("Telefon", True))],
           desc=G(("Ada seal + 2 butang. ", False), ("Boleh cas", True), (".", False)),
           button="Tekan beg kuning", button_at=27.12)
COVERS = [  # at = masa ASAL
    dict(at=36.4, label="tak basah", kicker="Hujan pun selamat", name=[G(("Sarung", False)), G(("Telefon", True))],
         points=[G(("Ada ", False), ("seal + 2 butang", True)), G(("Boleh ", False), ("cas", True))]),
    dict(at=19.5, y=1200, label="warna jernih", kicker="Senang sahaja", name=[G(("Sarung", False)), G(("Telefon", True))],
         points=[G(("Seal · ", False), ("butang", True))]),
]
