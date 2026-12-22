# Fail Daun A4 – anak sekolah (Drive 1i1d-Yy8NneC2l3FOHOSv_4N8n9qOg7M1)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.26, 6.74),    # "Tak lama lagi dah nak buka sekolah" + ulangan (owner: buang)
    (15.87, 16.38),  # "dia tak" (gagap – simpan "dia tak basah")
    (17.32, 18.20),  # "Nah"
    (22.08, 22.92),  # "okey"
    (29.07, 29.90),  # "Nah"
    (34.95, 35.25),  # "Ok" (simpan "Harga" penuh)
]
SRC_END = 41.0
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 31.21
HEAD_Y = 870          # kepala di atas frame → tajuk paras dada (sama macam fail_butang)
LABEL_Y = 46
CAPTION_Y = 1380
PHOTO = dict(at=1.0, crop=(400, 1020, 680, 510))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.02, [("Fail", 0.00, False), ("daun", 0.46, True)]),
    (1.84, [("sesuai", 1.04, False), ("bagi", 1.56, False)]),
    (3.08, [("kanak-kanak", 1.86, False), ("sekolah", 2.42, True)]),
    (4.04, [("Fail", 3.26, False), ("ini", 3.58, False)]),
    (5.34, [("letak", 4.10, False), ("nota", 4.36, True), ("untuk", 4.84, False)]),
    (6.52, [("bawa", 5.38, False), ("pergi", 5.72, False), ("tuition", 5.94, True)]),
    (7.79, [("pergi", 6.58, False), ("kelas", 6.74, False), ("tambahan", 6.98, True)]),
    (8.84, [("Sangat", 7.88, False), ("sesuai", 8.12, True)]),
    (10.19, [("Dia", 8.88, False), ("plastik", 9.08, True), ("saja", 9.62, False)]),
    (11.36, [("Hujan", 10.26, True), ("barang", 10.74, False), ("dalam", 10.96, False)]),
    (12.09, [("dia", 11.40, False), ("tak", 11.54, False), ("basah", 11.68, True)]),
    (13.46, [("Dia", 12.12, False), ("ada", 12.26, False), ("poket", 13.14, True)]),
    (14.52, [("untuk", 13.50, False), ("kita", 13.78, False), ("nak letak", 14.02, False)]),
    (15.62, [("Dia", 14.56, False), ("punya", 14.70, False), ("label", 14.90, True), ("dia", 15.30, False)]),
    (16.79, [("Ada", 15.66, False), ("pelbagai", 15.84, False), ("color", 16.20, True)]),
    (17.64, [("Hitam", 16.90, True), ("ada", 17.20, False)]),
    (18.79, [("warna", 17.70, False), ("pink", 17.92, True), ("ada", 18.18, False)]),
    (20.04, [("oren", 18.88, True), ("ada", 19.12, False)]),
    (20.89, [("purple", 20.14, True), ("ada", 20.42, False)]),
    (21.84, [("biru", 20.96, True), ("ada", 21.34, False)]),
    (22.66, [("Anak", 21.94, False), ("aku", 22.10, False), ("dah letak", 22.26, False)]),
    (24.06, [("nota", 22.70, True), ("dia", 23.10, False), ("kat dalam ni", 23.34, False)]),
    (25.32, [("Senang", 24.10, True), ("nak bawa", 24.92, False)]),
    (26.06, [("pergi", 25.34, False), ("sekolah", 25.54, True)]),
    (27.41, [("Harga", 26.10, False), ("sangat", 26.63, False), ("murah", 26.89, True)]),
]
HOOK = dict(end=3.06, x=400, y=110, kicker="Untuk anak sekolah", title="Fail daun.", title_at=0.30,
            sub=[(G(("Sesuai bagi ", False), ("kanak-kanak sekolah", True)), 1.86)])
LABELS = [  # (mula, tamat, teks)
    (3.26, 7.84, "fail ini"),
    (15.66, 21.86, "pelbagai color"),
    (21.94, 26.06, "anak aku"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.10, 5.36, G(("Letak ", False), ("nota", True), (" ✓", False))),
    (5.38, 6.54, G(("Pergi ", False), ("tuition", True), (" ✓", False))),
    (6.58, 7.82, G(("Kelas ", False), ("tambahan", True), (" ✓", False))),
    (13.86, 15.62, G(("Letak ", False), ("label.", True))),
    (16.90, 17.66, G(("Hitam", True), (" ✓", False))),
    (17.70, 18.82, G(("Pink", True), (" ✓", False))),
    (18.88, 20.08, G(("Oren", True), (" ✓", False))),
    (20.14, 20.92, G(("Purple", True), (" ✓", False))),
    (20.96, 21.86, G(("Biru", True), (" ✓", False))),
    (22.38, 24.06, G(("Isi ", False), ("nota", True), (" ✓", False))),
    (24.10, 26.06, G(("Senang ", False), ("bawa.", True))),
    (26.10, 27.43, G(("Harga ", False), ("murah.", True))),
]
PANELS = [  # dibuka pada ayat pujian
    dict(start=7.86, end=13.79, label="kelebihan", title=("Sangat", "sesuai."),
         items=[(9.08, "01", G(("Bahan ", False), ("plastik", True))),
                (10.26, "02", G(("Hujan ", False), ("tak basah", True))),
                (13.14, "03", G(("Ada ", False), ("poket", True)))]),
]
CTA = dict(at=27.47, y=1150, kicker="ANAK SEKOLAH", name=[G(("Fail Daun", False)), G(("Saiz A4", True))],
           desc=G(("Hujan tak basah. ", False), ("Pelbagai color", True), (".", False)),
           button="Tekan beg kuning", button_at=29.11)
COVERS = [  # at = masa ASAL
    dict(at=38.0, label="saiz a4", kicker="Anak sekolah", name=[G(("Fail Daun", False)), G(("Saiz A4", True))],
         points=[G(("Hujan ", False), ("tak basah", True)), G(("Pelbagai ", False), ("color", True))]),
    dict(at=28.4, label="pelbagai color", kicker="Bawa ke sekolah", name=[G(("Fail Daun", False)), G(("Saiz A4", True))],
         points=[G(("Hitam · pink · oren · ", False), ("purple · biru", True))]),
]
