# Full face mask v2 (Drive 1Dgy-6xf_7U-T6_HsAGt7XQ7s-VMrns5l) – final dihantar
# Plat 2 kereta di latar (0–1.7, 24.5–26.2, 29.1–29.5) dikaburkan dulu: projects/full_face_mask_v2_blur.py <raw> <raw_blur> <check.jpg> → guna raw_blur sebagai RAW
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (16.62, 19.04),  # senyap + bunyi angin antara "selesa" dan "bahagian mulut"
    (24.30, 24.62),  # jeda sebelum "Berminat"
]
SRC_END = 29.50
TAIL = 0.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 25.80
HEAD_Y = 650          # kepala di bucu kiri atas (dagu ~500), produk dipegang ke kanan → tajuk di dada
LABEL_Y = 525         # pil di bawah dagu (atas = rambut/muka)
CAPTION_Y = 1640      # bawah produk + lubang mulut
PHOTO = dict(at=28.2, crop=(0, 90, 1080, 890))   # logo SOLOEVER jelas
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.50, [("Full", 0.00, False), ("face", 0.70, True), ("mask", 1.04, True)]),
    (3.35, [("daripada", 1.52, False), ("Soloever.", 2.42, False)]),
    (4.60, [("Bahagian", 3.60, False), ("muka,", 4.16, True)]),
    (5.60, [("dia", 4.62, False), ("ada", 4.72, False), ("tali.", 4.92, True)]),
    (6.86, [("Kita", 5.68, False), ("nak", 5.90, False), ("ketatkan,", 6.12, True)]),
    (7.80, [("nak", 6.90, False), ("kendurkan.", 7.06, True)]),
    (8.60, [("Bahagian", 7.92, False), ("kepala,", 8.22, True)]),
    (9.44, [("atas", 8.64, False), ("kepala", 8.80, False), ("ni,", 9.22, False)]),
    (10.50, [("dia", 9.50, False), ("ada", 9.72, False), ("lubang.", 9.84, True)]),
    (11.20, [("Jadinya,", 10.64, False)]),
    (12.82, [("pengaliran", 11.24, False), ("udara", 11.94, True)]),
    (14.30, [("lebih", 12.82, False), ("lancar.", 13.60, True)]),
    (15.80, [("Pakai", 14.48, False), ("lebih", 14.78, False), ("selesa.", 15.08, True)]),
    (17.00, [("Bahagian", 16.02, False), ("mulut,", 16.36, True)]),
    (17.60, [("tengok,", 17.28, False)]),
    (19.10, [("dia", 17.60, False), ("ada", 17.80, False), ("lubang-lubang", 17.98, True)]),
    (19.90, [("Pernafasan", 19.24, True), ("pun", 19.78, False)]),
    (21.05, [("lebih", 20.10, False), ("selesa.", 20.44, True)]),
]
HOOK = dict(end=3.50, x=40, y=1150, kicker="Penutup kepala & muka", title="Face mask.", title_at=0.30,
            sub=[(G(("Ada tali ", False), ("boleh laras", True)), 1.00),
                 (G(("· ", False), ("berlubang", True)), 1.60)])
LABELS = [  # (mula, tamat, teks)
    (3.60, 7.80, "muka"),
    (7.92, 10.60, "kepala"),
    (16.02, 21.00, "mulut"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.62, 5.64, G(("Ada ", False), ("tali", True), (" ✓", False))),
    (5.68, 6.86, G(("Boleh ", False), ("ketatkan", True), (" ✓", False))),
    (6.90, 7.86, G(("Boleh ", False), ("kendurkan", True), (" ✓", False))),
    (9.50, 10.60, G(("Ada ", False), ("lubang", True), (" ✓", False))),
    (17.60, 19.15, G(("Lubang ", False), ("nafas", True), (" ✓", False))),
    (19.24, 21.00, G(("Lebih ", False), ("selesa.", True))),
]
PANELS = [
    dict(start=10.64, end=15.80, label="atas kepala", title=("Udara", "lancar."),
         items=[(10.90, "01", G(("Lubang ", False), ("atas kepala", True))),
                (12.40, "02", G(("Udara ", False), ("lebih lancar", True))),
                (14.60, "03", G(("Pakai ", False), ("lebih selesa", True)))]),
]
CTA = dict(at=21.10, y=1150, kicker="PENUTUP KEPALA & MUKA", name=[G(("Full Face", False)), G(("Mask", True))],
           desc=G(("Ada tali. ", False), ("Udara lancar", True), (" · selesa.", False)),
           button="Tekan beg kuning", button_at=22.00)
COVERS = [  # at = masa ASAL
    dict(at=28.2, label="ada tali", kicker="Penutup kepala & muka", name=[G(("Full Face", False)), G(("Mask", True))],
         points=[G(("Udara ", False), ("lancar", True)), G(("Pakai lebih ", False), ("selesa", True))]),
    dict(at=22.5, label="lubang nafas", kicker="Pernafasan lebih selesa", name=[G(("Full Face", False)), G(("Mask", True))],
         points=[G(("Tali ", False), ("boleh laras", True))]),
]
