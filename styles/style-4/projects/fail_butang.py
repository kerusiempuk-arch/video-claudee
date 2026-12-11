# Fail Butang A4 (Drive 16UNTaTdDF20MFBGymCp_6Hlwi6SzV16R)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (11.70, 11.96),  # okay
    (18.30, 21.10),  # "Ha, tengok. Banyak color. Ha, ini" (ulang "pelbagai color")
    (27.30, 28.42),  # "Nah, siap." (gagap – simpan "Siap ada kertas…")
    (37.20, 39.28),  # "Berminat dengan," (take pertama tergantung)
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.54
HEAD_Y = 870          # kepala di atas frame + punch-in (dagu ~780) → tajuk paras dada
LABEL_Y = 46
CAPTION_Y = 1380
PHOTO = dict(at=42.0, crop=(330, 880, 750, 570))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.70, [("Yang", 0.00, False), ("spesialnya", 0.36, True), ("fail ni", 1.10, False)]),
    (3.10, [("Hujan", 1.76, True), ("ke", 2.32, False), ("apa semua", 2.54, False)]),
    (3.80, [("Ribut", 3.22, True), ("ke", 3.58, False)]),
    (5.20, [("Terjatuh", 3.88, True), ("ke", 4.50, False), ("apa semua", 4.66, False)]),
    (6.90, [("Isi", 5.36, False), ("dalam", 5.54, False), ("dia", 6.14, False), ("selamat", 6.28, True)]),
    (8.50, [("Letak", 7.04, False), ("nota", 7.40, True), ("anak-anak", 7.80, False)]),
    (9.75, [("Ini", 8.74, False), ("butang", 9.04, True), ("ni", 9.54, False)]),
    (10.90, [("Kita", 9.82, False), ("butang", 10.02, True), ("saja", 10.50, False)]),
]
HOOK = dict(end=1.72, x=40, y=880, kicker="Fail butang A4", title="Spesial.", title_at=0.36,
            sub=[(G(("Yang spesial ", False), ("fail ni", True)), 1.10)])
LABELS = [  # (mula, tamat, teks)
    (1.76, 6.90, "isi selamat"),
    (7.04, 10.90, "fail ni"),
    (15.80, 21.30, "anak aku"),
    (21.58, 28.50, "ada label"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (1.76, 3.18, G(("Hujan", True), (" ✓", False))),
    (3.22, 3.84, G(("Ribut", True), (" ✓", False))),
    (3.88, 5.30, G(("Terjatuh", True), (" ✓", False))),
    (5.36, 6.95, G(("Isi ", False), ("selamat.", True))),
    (7.04, 8.60, G(("Letak ", False), ("nota", True), (" ✓", False))),
    (8.74, 10.95, G(("Ada ", False), ("butang.", True))),
    (15.80, 18.10, G(("Isi ", False), ("nota", True), (" ✓", False))),
    (18.28, 19.92, G(("Bawa ", False), ("sekolah", True), (" ✓", False))),
    (19.94, 21.40, G(("Tak ", False), ("berterabur.", True))),
    (21.58, 24.70, G(("Ada ", False), ("kertas label.", True))),
    (24.86, 28.50, G(("Letak ", False), ("nama", True), (" ✓", False))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=11.00, end=15.60, label="kelebihan", title=("Fail", "butang."),
         items=[(11.52, "01", G(("Barang ", False), ("tak jatuh", True))),
                (12.98, "02", G(("Hujan ", False), ("tak basah", True))),
                (14.38, "03", G(("Pelbagai ", False), ("color", True)))]),
]
CAPTIONS += [
    (12.10, [("Jadinya", 11.08, False), ("barang", 11.52, False), ("dalam", 11.82, False)]),
    (12.95, [("tak jatuh", 12.12, True)]),
    (14.30, [("Hujan", 12.98, False), ("tak basah", 13.42, True)]),
    (15.60, [("Ada", 14.38, False), ("pelbagai", 14.54, False), ("color", 14.96, True)]),
    (16.60, [("Anak", 15.80, False), ("aku", 15.88, False), ("dah letak", 16.06, False)]),
    (18.10, [("nota", 16.66, True), ("dia", 17.04, False), ("kat dalam ni", 17.22, False)]),
    (19.92, [("Senang", 18.28, False), ("nak bawa", 18.90, False), ("pergi sekolah", 19.30, True)]),
    (21.40, [("Barang", 19.94, False), ("tak", 20.26, False), ("berterabur", 20.42, True)]),
    (23.30, [("Siap", 21.58, False), ("ada", 21.84, False), ("kertas", 22.84, True)]),
    (24.70, [("untuk", 23.32, False), ("nak", 23.60, False), ("label", 23.80, True), ("lagi", 24.20, False)]),
    (26.20, [("Dia", 24.86, False), ("nak letak", 24.94, False), ("nama", 25.34, True), ("ke", 25.82, False)]),
    (28.00, [("nama", 26.34, False), ("nota", 26.64, True), ("kat dalam ke", 27.04, False)]),
    (28.54, [("Senang", 28.04, True)]),
]
CAPTIONS.sort(key=lambda c: c[1][0][1])
CTA = dict(at=28.56, y=1150, kicker="KALIS HUJAN", name=[G(("Fail Butang", False)), G(("Saiz A4", True))],
           desc=G(("Isi selamat. ", False), ("Pelbagai color", True), (" · ada label.", False)),
           button="Tekan beg kuning", button_at=30.50)
COVERS = [  # at = masa ASAL
    dict(at=43.0, label="saiz a4", kicker="Kalis hujan", name=[G(("Fail Butang", False)), G(("Saiz A4", True))],
         points=[G(("Isi ", False), ("selamat", True)), G(("Pelbagai ", False), ("color", True))]),
    dict(at=22.0, label="pelbagai color", kicker="Bawa ke sekolah", name=[G(("Fail Butang", False)), G(("Saiz A4", True))],
         points=[G(("Ada ", False), ("butang", True), (" · ada label", False))]),
]
