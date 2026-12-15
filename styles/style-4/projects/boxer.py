# Seluar boxer (Drive 1tRydME-s3BKv3elHvyDAvnGIwXsKmqrv) — berdiri, boxer dipegang paras pinggang (jenama "BECAUSE" pada getah, tak disebut)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.32),    # "aa" (RMS dip 0.30; "se-" mula ~0.35)
    (1.42, 2.64),    # "okay. aa"
    (4.30, 4.92),    # "okay"
    (7.24, 8.18),    # "okay. aa"
    (9.98, 14.68),   # "okay, getah dia fokus sini lah, dekat. okay, getah dia," (ayat tergantung → simpan "getah pinggang dia sangat lembut")
    (16.64, 18.12),  # "kain dia pun," (restart → simpan "material dia pun sangat lembut")
    (21.34, 22.66),  # "okay. aa"
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 18.02
# kepala di bucu atas frame (shot lebar) + close-up dada → tajuk paras dada, kapsyen bawah produk
HEAD_Y = 640
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=25.0, crop=(60, 560, 960, 720))
G = lambda *p: list(p)
CAPTIONS = [
    (1.15, [("Seluar", 0.00, False), ("boxer", 0.42, True)]),
    (2.55, [("Satu", 1.22, False), ("set", 1.38, True), ("terus", 1.64, False), ("beli", 2.16, False)]),
    (3.85, [("Ada", 2.66, False), ("pelbagai", 2.80, False), ("corak", 3.24, True)]),
    (4.85, [("pelbagai", 3.92, False), ("design", 4.22, True)]),
    (5.70, [("Dia", 4.88, False), ("juga", 5.02, False), ("ada", 5.32, False)]),
    (6.65, [("pelbagai", 5.72, False), ("saiz", 6.12, True)]),
    (7.55, [("Getah", 6.72, False), ("pinggang", 6.88, True), ("dia", 7.26, False)]),
    (8.45, [("sangat", 7.58, False), ("lembut", 8.00, True)]),
    (9.40, [("Material", 8.50, False), ("dia", 8.74, False), ("pun", 8.98, False)]),
    (9.95, [("sangat", 9.14, False), ("lembut", 9.44, True)]),
    (10.85, [("Tak", 9.98, False), ("berpeluh", 10.10, True)]),
    (11.65, [("bila", 10.64, False), ("dipakai", 10.88, False)]),
    (12.85, [("Zaman", 11.70, False), ("sekarang", 11.92, False), ("memang", 12.40, False)]),
    (13.85, [("orang", 12.88, False), ("pakai", 13.08, False), ("boxer", 13.44, True)]),
    (15.05, [("lagi", 13.88, False), ("selesa", 14.20, True)]),
]
HOOK = dict(end=4.85, x=40, y=700, kicker="Satu set terus beli", title="Boxer.", title_at=0.42,
            sub=[(G(("Pelbagai ", False), ("corak", True), (",", False)), 2.80),
                 (G(("pelbagai ", False), ("design", True), (".", False)), 3.92)])
LABELS = [
    (4.88, 6.70, "ada juga"),
    (6.72, 11.65, "kelebihan"),
]
HEADLINES = [
    (5.32, 6.70, G(("Pelbagai ", False), ("saiz", True), (" ✓", False))),
    (6.72, 8.45, G(("Getah ", False), ("lembut", True), (" ✓", False))),
    (8.50, 9.95, G(("Kain ", False), ("lembut", True), (" ✓", False))),
    (9.98, 11.65, G(("Tak ", False), ("berpeluh", True), (" ✓", False))),
]
PANELS = [
    dict(start=11.70, end=15.05, label="zaman sekarang", title=("Lagi", "selesa."),
         items=[(11.90, "01", "Getah lembut"), (12.90, "02", "Tak berpeluh"), (14.20, "03", G(("Lagi ", False), ("selesa", True)))]),
]
CTA = dict(at=15.12, y=1150, kicker="PELBAGAI CORAK", name=[G(("Seluar", False)), G(("Boxer", True))],
           desc=G(("Getah lembut. ", False), ("Tak berpeluh", True), (" · selesa.", False)),
           button="Tekan beg kuning", button_at=15.60)
COVERS = [  # at = masa ASAL
    dict(at=9.5, y=520, label="satu set", kicker="Pelbagai corak", name=[G(("Seluar", False)), G(("Boxer", True))],
         points=[G(("Getah ", False), ("lembut", True)), G(("Tak ", False), ("berpeluh", True))]),
    dict(at=25.0, y=1350, label="kelebihan", kicker="Lagi selesa", name=[G(("Seluar", False)), G(("Boxer", True))],
         points=[G(("Pelbagai ", False), ("corak & saiz", True))]),
]
