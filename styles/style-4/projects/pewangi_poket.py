# Pewangi Poket 5 bau (Drive 1h-lebc1DK60lKIw5UGcQRb_EF-nKS6sA)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.40),    # hujung bunyi "aa"
    (2.71, 3.54),    # "okay" + "aa" sebelum "lemon"
    (11.38, 11.76),  # "haa" selepas "delight"
    (14.64, 15.04),  # bunyi/nafas selepas "kereta"
    (18.20, 18.86),  # "okay"
    (23.68, 24.28),  # "okay"
]
SRC_END = 32.85       # bunyi di hujung video dibuang
TAIL = 0.65
PUNCH_Y = 0.5         # tiada muka (tangan + produk)
DARK_Y = 110          # footage malam YAVG 104 -> cerahkan sikit
# Gambar dianjak (audio kekal) supaya pek yang nampak = bau yang disebut; {mula segmen ASAL: mula gambar}.
# Dipakai oleh pewangi_poket_video.py SELEPAS build.py
VIDEO_AT = {3.54: 2.92, 5.22: 4.25, 6.64: 5.62, 8.36: 7.66, 27.12: 26.52}

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.74
HEAD_Y = 165
LABEL_Y = 46
PHOTO = dict(at=1.0, crop=(0, 400, 1080, 860))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # 15.9–16.6: perkataan tak jelas – suara kekal, tiada kapsyen
    (1.05, [("Tengok", 0.05, False), ("pewangi", 0.48, True)]),
    (2.36, [("Ini", 1.10, False), ("pewangi", 1.34, True), ("poket", 1.78, True)]),
    (2.90, [("Lemon", 2.34, True)]),
    (3.52, [("rose", 2.94, True)]),
    (4.52, [("sea", 3.84, True), ("breeze", 4.02, True)]),
    (5.08, [("berry", 4.86, True)]),
    (6.02, [("jasmine", 5.34, True)]),
    (6.62, [("floral", 6.06, True), ("delight", 6.36, True)]),
    (7.91, [("Letak", 6.86, False), ("dalam", 7.08, False), ("poket", 7.34, True)]),
    (8.96, [("letak", 7.98, False), ("dalam", 8.12, False), ("kereta", 8.42, True)]),
    (9.94, [("letak", 9.02, False), ("dalam", 9.16, False), ("bilik", 9.42, True)]),
    (10.78, [("letak", 10.00, False), ("bilik", 10.08, True), ("air", 10.40, True)]),
    (11.92, [("letak", 10.86, False), ("ruang", 11.10, True), ("tamu", 11.38, True)]),
    (13.11, [("Harga", 11.98, False), ("sangat", 12.28, False), ("murah", 12.68, True)]),
    (14.08, [("Ketahanan", 13.16, False), ("bau", 13.70, False), ("dia", 13.90, False)]),
    (15.16, [("30", 14.12, True), ("hari", 14.52, True)]),
    (15.84, [("Sangat", 15.24, False), ("lama", 15.48, True)]),
    (18.06, [("dengan", 16.66, False), ("ada", 17.06, False), ("benda ni", 17.58, False)]),
    (19.40, [("rasa", 18.12, False), ("lebih", 18.64, False), ("segar", 18.92, True)]),
    (20.21, [("lebih", 19.48, False), ("nyaman", 19.64, True)]),
]
HOOK = dict(end=2.30, x=40, y=60, kicker="Tengok ni", title="Pewangi.", title_at=0.10,
            sub=[(G(("Ini pewangi ", False), ("poket", True), (".", False)), 1.10)])
LABELS = [  # (mula, tamat, teks)
    (2.34, 6.62, "pilihan bau"),
    (6.86, 11.92, "letak di mana"),
]
HEADLINES = [
    (2.34, 2.89, G(("Lemon", True), (" ✓", False))),
    (2.92, 3.51, G(("Rose", True), (" ✓", False))),
    (3.54, 4.51, G(("Sea ", False), ("breeze", True), (" ✓", False))),
    (4.54, 5.07, G(("Berry", True), (" ✓", False))),
    (5.10, 6.62, G(("Jasmine", True), (" ✓", False))),
    (7.08, 7.94, G(("Dalam ", False), ("poket", True), (" ✓", False))),
    (7.98, 8.98, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (9.02, 9.96, G(("Dalam ", False), ("bilik", True), (" ✓", False))),
    (10.00, 10.82, G(("Bilik ", False), ("air", True), (" ✓", False))),
    (10.86, 11.92, G(("Ruang ", False), ("tamu", True), (" ✓", False))),
    (18.12, 19.42, G(("Lebih ", False), ("segar.", True))),
    (19.48, 20.24, G(("Lebih ", False), ("nyaman.", True))),
]
PANELS = [
    dict(start=11.96, end=15.86, label="pewangi poket", title=("Murah &", "tahan lama."),
         items=[(12.68, "01", G(("Harga ", False), ("murah", True))), (14.12, "02", G(("Bau ", False), ("30 hari", True))),
                (15.24, "03", "Sangat lama")]),
]
CTA = dict(at=20.28, y=1150, kicker="LEBIH SEGAR", name=[G(("Pewangi", False)), G(("Poket", True))],
           desc=G(("5 pilihan bau. ", False), ("Tahan 30 hari", True), (".", False)),
           button="Tekan beg kuning", button_at=20.86, photo_y=780)
COVERS = [  # at = masa ASAL
    dict(at=1.0, label="pilihan bau", kicker="Tahan 30 hari", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("5 pilihan ", False), ("bau", True)), G(("Harga ", False), ("murah", True))]),
    dict(at=23.0, label="lebih segar", kicker="Tahan 30 hari", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Poket · ", False), ("kereta", True)), G(("Bilik · ", False), ("bilik air", True))]),
]
