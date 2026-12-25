# Water bottle Tyeso 1500 ml (Drive 1IaI2H4je3ez108FpivdMRsP3PxWB5lGg)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.12),    # "se-" tak jelas sebelum "botol"
    (6.76, 7.50),    # "okay"
    (10.38, 11.86),  # "okay" + "yang aku ni" tak jelas → terus "kapasiti dia"
    (20.12, 21.27),  # "memang sangat" (ambilan tergantung) → "memang cukup"
    (22.84, 23.27),  # "okay"
    (24.66, 25.03),  # "okay"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.7
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 24.25
HEAD_Y = 80
LABEL_Y = 46
CAPTION_Y = 1560      # bawah botol (atas meja)
SHADE = True          # dinding cerah + meja cerah
PHOTO = dict(at=2.0, crop=(20, 630, 1040, 800))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (2.26, [("Botol", 0.03, False), ("daripada", 0.92, False), ("Tyeso", 1.38, True)]),
    (3.36, [("Nak", 2.30, False), ("buka", 2.42, True), ("ini", 2.96, False)]),
    (4.72, [("kita", 3.40, False), ("tekan ke bawah", 3.54, True), ("saja", 4.24, False)]),
    (5.74, [("dia", 4.74, False), ("terus", 4.92, False), ("keluar", 5.12, True)]),
    (7.16, [("Sangat", 5.78, False), ("besar", 6.06, True), ("botol ni", 6.40, False)]),
    (8.60, [("Ada", 7.20, False), ("pelbagai", 7.44, False), ("warna", 7.86, True)]),
    (9.55, [("Kapasiti", 8.66, False), ("dia", 9.24, False)]),
    (12.10, [("1500 ml", 9.74, True)]),
    (13.48, [("Untuk", 12.10, False), ("bekal", 12.50, False), ("seharian", 12.92, True)]),
    (14.80, [("ke", 13.50, False), ("tempat", 13.68, False), ("kerja", 13.88, True)]),
    (16.10, [("memang", 14.86, False), ("cukup", 15.40, True)]),
    (17.36, [("Ini", 16.22, False), ("pemegang", 16.54, True), ("dia", 17.10, False)]),
    (18.45, [("Sangat", 17.40, False), ("selesa", 17.66, True)]),
    (19.62, [("Desain", 18.50, False), ("terbaru", 18.78, True)]),
]
HOOK = dict(end=3.36, x=470, y=60, kicker="Water bottle", title="Tyeso.", title_at=0.30,
            sub=[(G(("Nak ", False), ("buka", True), ("?", False)), 2.30)])
LABELS = []
HEADLINES = [
    (3.54, 4.70, G(("Tekan ", False), ("saja ✓", True))),
    (4.76, 5.72, G(("Terus ", False), ("keluar ✓", True))),
    (5.80, 7.14, G(("Sangat ", False), ("besar.", True))),
    (7.22, 8.60, G(("Pelbagai ", False), ("warna.", True))),
    (9.74, 10.80, G(("Kapasiti ", False), ("1500 ml", True))),
    (16.40, 17.34, G(("Ada ", False), ("pemegang", True))),
    (17.40, 18.44, G(("Sangat ", False), ("selesa.", True))),
    (18.52, 19.60, G(("Desain ", False), ("terbaru.", True))),
]
PANELS = [
    dict(start=12.08, end=16.12, label="kapasiti besar", title=("Memang", "cukup."),
         items=[(12.60, "01", G(("Bekal ", False), ("seharian", True))), (13.68, "02", G(("Ke tempat ", False), ("kerja", True))),
                (14.90, "03", G(("Kapasiti ", False), ("1500 ml", True)))]),
]
CTA = dict(at=19.64, y=1150, kicker="WATER BOTTLE", name=[G(("Botol", False)), G(("Tyeso", True))],
           desc=G(("Tekan saja, terus buka. ", False), ("1500 ml", True), (".", False)),
           button="Tekan beg kuning", button_at=20.20, photo_y=985)
COVERS = [  # at = masa ASAL
    dict(at=27.0, label="1500 ml", kicker="Water bottle", name=[G(("Botol", False)), G(("Tyeso", True))], y=1180,
         points=[G(("Bekal ", False), ("seharian", True))]),
    dict(at=2.0, label="tekan & buka", kicker="Ada pemegang", name=[G(("Botol", False)), G(("Tyeso", True))], y=1180,
         points=[G(("Pelbagai ", False), ("warna", True))]),
]
