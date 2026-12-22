# Fail Daun A4 – anak sekolah (Drive 1i1d-Yy8NneC2l3FOHOSv_4N8n9qOg7M1)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.02, 6.74),    # "Dah nak buka sekolah dah" (ulang)
    (15.87, 16.38),  # "dia tak" (gagap – simpan "dia tak basah")
    (17.32, 18.20),  # "Nah"
    (22.08, 22.92),  # "okey"
    (29.07, 29.90),  # "Nah"
    (34.95, 35.62),  # "Ok"
]
SRC_END = 41.0
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 32.60
HEAD_Y = 870          # kepala di atas frame → tajuk paras dada (sama macam fail_butang)
LABEL_Y = 46
CAPTION_Y = 1380
PHOTO = dict(at=1.0, crop=(400, 1020, 680, 510))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.02, [("Fail", 0.00, False), ("daun", 0.46, True)]),
    (1.84, [("sesuai", 1.04, False), ("bagi", 1.56, False)]),
    (3.08, [("kanak-kanak", 1.86, False), ("sekolah", 2.42, True)]),
    (4.04, [("Tak", 3.10, False), ("lama", 3.44, False), ("lagi", 3.70, False)]),
    (4.98, [("dah nak", 4.10, False), ("buka", 4.34, False), ("sekolah", 4.54, True)]),
    (5.80, [("Fail", 5.02, False), ("ini", 5.34, False)]),
    (7.10, [("letak", 5.86, False), ("nota", 6.12, True), ("untuk", 6.60, False)]),
    (8.28, [("bawa", 7.14, False), ("pergi", 7.48, False), ("tuition", 7.70, True)]),
    (9.55, [("pergi", 8.34, False), ("kelas", 8.50, False), ("tambahan", 8.74, True)]),
    (10.60, [("Sangat", 9.64, False), ("sesuai", 9.88, True)]),
    (11.95, [("Dia", 10.64, False), ("plastik", 10.84, True), ("saja", 11.38, False)]),
    (13.12, [("Hujan", 12.02, True), ("barang", 12.50, False), ("dalam", 12.72, False)]),
    (13.85, [("dia", 13.16, False), ("tak", 13.30, False), ("basah", 13.44, True)]),
    (15.22, [("Dia", 13.88, False), ("ada", 14.02, False), ("poket", 14.90, True)]),
    (16.28, [("untuk", 15.26, False), ("kita", 15.54, False), ("nak letak", 15.78, False)]),
    (17.38, [("Dia", 16.32, False), ("punya", 16.46, False), ("label", 16.66, True), ("dia", 17.06, False)]),
    (18.55, [("Ada", 17.42, False), ("pelbagai", 17.60, False), ("color", 17.96, True)]),
    (19.40, [("Hitam", 18.66, True), ("ada", 18.96, False)]),
    (20.55, [("warna", 19.46, False), ("pink", 19.68, True), ("ada", 19.94, False)]),
    (21.80, [("oren", 20.64, True), ("ada", 20.88, False)]),
    (22.65, [("purple", 21.90, True), ("ada", 22.18, False)]),
    (23.60, [("biru", 22.72, True), ("ada", 23.10, False)]),
    (24.42, [("Anak", 23.70, False), ("aku", 23.86, False), ("dah letak", 24.02, False)]),
    (25.82, [("nota", 24.46, True), ("dia", 24.86, False), ("kat dalam ni", 25.10, False)]),
    (27.08, [("Senang", 25.86, True), ("nak bawa", 26.68, False)]),
    (27.98, [("pergi", 27.10, False), ("sekolah", 27.30, True)]),
    (28.80, [("Sangat", 28.02, False), ("murah", 28.28, True)]),
]
HOOK = dict(end=3.06, x=400, y=110, kicker="Untuk anak sekolah", title="Fail daun.", title_at=0.30,
            sub=[(G(("Sesuai bagi ", False), ("kanak-kanak sekolah", True)), 1.86)])
LABELS = [  # (mula, tamat, teks)
    (3.10, 5.00, "tak lama lagi"),
    (5.02, 9.60, "fail ini"),
    (17.42, 23.62, "pelbagai color"),
    (23.70, 28.00, "anak aku"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.10, 5.00, G(("Buka ", False), ("sekolah.", True))),
    (5.86, 7.12, G(("Letak ", False), ("nota", True), (" ✓", False))),
    (7.14, 8.30, G(("Pergi ", False), ("tuition", True), (" ✓", False))),
    (8.34, 9.58, G(("Kelas ", False), ("tambahan", True), (" ✓", False))),
    (15.62, 17.38, G(("Letak ", False), ("label.", True))),
    (18.66, 19.42, G(("Hitam", True), (" ✓", False))),
    (19.46, 20.58, G(("Pink", True), (" ✓", False))),
    (20.64, 21.84, G(("Oren", True), (" ✓", False))),
    (21.90, 22.68, G(("Purple", True), (" ✓", False))),
    (22.72, 23.62, G(("Biru", True), (" ✓", False))),
    (24.14, 25.82, G(("Isi ", False), ("nota", True), (" ✓", False))),
    (25.86, 28.00, G(("Senang ", False), ("bawa.", True))),
    (28.02, 28.82, G(("Sangat ", False), ("murah.", True))),
]
PANELS = [  # dibuka pada ayat pujian
    dict(start=9.62, end=15.55, label="kelebihan", title=("Sangat", "sesuai."),
         items=[(10.84, "01", G(("Bahan ", False), ("plastik", True))),
                (12.02, "02", G(("Hujan ", False), ("tak basah", True))),
                (14.90, "03", G(("Ada ", False), ("poket", True)))]),
]
CTA = dict(at=28.86, y=1150, kicker="ANAK SEKOLAH", name=[G(("Fail Daun", False)), G(("Saiz A4", True))],
           desc=G(("Hujan tak basah. ", False), ("Pelbagai color", True), (".", False)),
           button="Tekan beg kuning", button_at=30.50)
COVERS = [  # at = masa ASAL
    dict(at=38.0, label="saiz a4", kicker="Anak sekolah", name=[G(("Fail Daun", False)), G(("Saiz A4", True))],
         points=[G(("Hujan ", False), ("tak basah", True)), G(("Pelbagai ", False), ("color", True))]),
    dict(at=28.4, label="pelbagai color", kicker="Bawa ke sekolah", name=[G(("Fail Daun", False)), G(("Saiz A4", True))],
         points=[G(("Hitam · pink · oren · ", False), ("purple · biru", True))]),
]
