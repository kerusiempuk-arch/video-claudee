# Seluar trek sekolah (Drive 1WnWZtfzXgr2ymyiR9pSt9mF8WUlBeaol)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.46),    # "aa" sebelum "Seluar trek"
    (1.24, 1.66),    # "aa" (1.78 = "a-" dalam "aku", kekal)
    (6.88, 7.62),    # "okey, aa" selepas "nanti"
    (14.28, 14.48),  # "okey" selepas "kiri"
    (15.98, 16.24),  # "aa" sebelum "tak macam"
    (26.32, 27.26),  # "kain tebal" (ulang "kain dia tebal")
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.90
# baju berbelang kuning di dada → teks di atas seluar hitam (paras pinggang ke bawah)
HEAD_Y = 1400
LABEL_Y = 1310
CAPTION_Y = 1580
PHOTO = dict(file="styles/style-4/projects/seluar_trek_sekolah_assets/hitam_4x3.jpg")   # listing owner
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (0.98, [("Seluar", 0.00, False), ("trek", 0.40, True)]),
    (1.62, [("Aku", 1.04, False), ("beli", 1.18, False), ("ni", 1.46, False)]),
    (2.18, [("aku", 1.64, False), ("nak", 1.76, False), ("bagi", 1.88, False)]),
    (2.86, [("ke", 2.20, False), ("anak", 2.32, True), ("aku", 2.52, False)]),
    (4.12, [("untuk", 2.88, False), ("dia", 3.36, False), ("pakai", 3.60, False)]),
    (5.60, [("ke", 4.14, False), ("sekolah", 4.60, True), ("nanti", 5.02, False)]),
    (6.76, [("Warna", 5.70, False), ("hitam", 5.86, True)]),
    (7.52, [("Belah", 6.84, False), ("belakang", 7.00, True)]),
    (8.48, [("ada", 7.54, False), ("poket", 7.84, True), ("dan", 8.22, False)]),
    (9.70, [("siap ada", 8.50, False), ("zip", 9.02, True), ("lagi", 9.26, False)]),
    (10.46, [("Lepas tu", 9.76, False), ("ada", 10.00, False), ("poket", 10.18, True)]),
    (11.98, [("kanan", 10.48, True), ("dan", 11.08, False), ("kiri", 11.34, True)]),
    (13.44, [("Kain", 12.08, False), ("dia", 12.20, False), ("tebal", 12.52, True)]),
    (14.58, [("Tak macam", 13.50, False), ("kita", 13.88, False), ("beli", 14.14, False)]),
    (15.72, [("kat", 14.60, False), ("kedai-kedai", 14.80, False), ("biasa", 15.38, False)]),
    (16.62, [("yang", 15.74, False), ("murah-murah", 15.94, False), ("tu", 16.50, False)]),
    (17.80, [("kain", 16.64, False), ("dia", 16.88, False), ("nipis", 17.04, True)]),
    (18.96, [("Sekali", 17.84, False), ("jatuh", 18.06, True), ("saja", 18.42, False)]),
    (19.98, [("terus", 18.98, False), ("terkoyak", 19.16, True)]),
    (21.40, [("Ada", 20.02, False), ("tali", 20.22, True), ("dia lagi", 20.68, False)]),
    (22.86, [("Getah", 21.42, True), ("sangat", 21.84, False), ("selesa", 22.18, True)]),
]
HOOK = dict(end=3.50, x=40, y=1040, kicker="Seluar anak sekolah", title="trek.", title_at=0.30,
            sub=[(G(("Untuk ", False), ("anak", True), (" aku.", False)), 2.32)])
LABELS = [
    (3.60, 5.60, "untuk anak"),
    (6.84, 9.70, "poket belakang"),
    (9.76, 11.98, "poket tepi"),
    (14.60, 19.96, "kedai biasa"),
]
HEADLINES = [
    (3.60, 5.60, G(("Pakai ", False), ("sekolah.", True))),
    (5.70, 6.76, G(("Warna ", False), ("hitam.", True))),
    (7.84, 9.70, G(("Siap ada ", False), ("zip", True), (" ✓", False))),
    (10.18, 11.98, G(("Kanan & ", False), ("kiri", True), (" ✓", False))),
    (12.12, 13.44, G(("Kain ", False), ("tebal.", True))),
    (16.64, 17.80, G(("Kain ", False), ("nipis", True), (" ✗", False))),
    (18.98, 19.96, G(("Terus ", False), ("koyak", True), (" ✗", False))),
]
PANELS = [
    dict(start=20.00, end=22.86, label="seluar trek ni", title=("Sangat", "selesa."),
         items=[(20.22, "01", G(("Ada ", False), ("tali", True))), (21.42, "02", G(("Getah ", False), ("selesa", True))),
                (22.10, "03", G(("Kain ", False), ("tebal", True)))]),
]
CTA = dict(at=22.90, y=1150, kicker="ANAK SEKOLAH", name=[G(("Seluar", False)), G(("Trek", True))],
           desc=G(("Kain tebal. ", False), ("Poket berzip", True), (".", False)),
           button="Tekan beg kuning", button_at=23.50)
COVERS = [  # at = masa ASAL
    dict(at=27.2, label="anak sekolah", kicker="Kain tebal", name=[G(("Seluar", False)), G(("Trek", True))],
         points=[G(("Poket ", False), ("berzip", True)), G(("Getah ", False), ("selesa", True))], y=1180),
    dict(at=16.4, label="warna hitam", kicker="Pakai sekolah", name=[G(("Seluar", False)), G(("Trek", True))],
         points=[G(("Kain ", False), ("tebal", True)), G(("Poket ", False), ("kanan & kiri", True))], y=1180),
]
