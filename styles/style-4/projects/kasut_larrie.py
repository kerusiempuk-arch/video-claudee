# Kasut Larrie hitam (Drive 13g1L23RtzEWaJ2l0zzVB2tVzVinFDkLh) — final dihantar
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.75),    # "haa" sebelum "kasut Larrie"
    (1.60, 1.91),    # "aa"
    (9.92, 12.60),   # "permukaan licin, dia tak…" (tergantung) → simpan "permukaan basah, dia tak licin"
    (19.42, 19.78),  # "aa"
    (26.12, 27.24),  # "okey, haa"
]
PAD = 0.12
MIN_SILENCE = 0.36
SRC_END = 32.50       # penyampai berpaling selepas "beg kuning"
TAIL = 0.45
PUNCH_Y = 0.25
END = 23.66
# ---------- overlay – masa ikut video SELEPAS dipotong
HEAD_Y = 690          # berdiri, kepala dekat atas, kasut di pinggang → tajuk di dada (bahagian baju merah)
LABEL_Y = 46
CAPTION_Y = 1740      # bawah kasut
SHADE = True          # baju bercorak (STEM) di belakang tajuk
PHOTO = dict(at=3.6, crop=(230, 1050, 860, 640))   # kasut sisi, tulisan LARRIE nampak
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (0.85, [("Kasut", 0.00, False), ("Larrie", 0.32, True)]),
    (2.10, [("pakai", 1.06, False), ("kasut", 1.46, True), ("ni", 1.86, False)]),
    (3.05, [("naik", 2.12, False), ("kereta", 2.42, True), ("ke", 2.96, False)]),
    (4.10, [("naik", 3.14, False), ("motor", 3.36, True), ("ke", 3.84, False)]),
    (5.25, [("sangat", 4.18, False), ("sesuai", 4.56, True)]),
    (6.60, [("Dia", 5.34, False), ("sangat", 5.48, False), ("selesa", 5.78, True)]),
    (7.85, [("Tapak", 6.72, False), ("dia", 6.98, False), ("tebal", 7.14, True)]),
    (8.72, [("anti-slip", 8.00, True)]),
    (9.72, [("Permukaan", 8.80, False), ("basah", 9.16, True)]),
    (10.72, [("dia", 9.74, False), ("tak", 9.88, False), ("licin", 10.00, True)]),
    (12.08, [("Desain", 10.84, False), ("sangat", 11.12, False), ("menarik", 11.38, True)]),
    (13.40, [("Dalam", 12.16, False), ("tebal", 12.72, True)]),
    (14.08, [("Span", 13.50, True), ("dia", 13.74, False)]),
    (14.90, [("Pelapik", 14.16, True), ("dia", 14.62, False)]),
    (15.52, [("belah", 15.14, False), ("dalam", 15.32, True)]),
    (16.70, [("kita", 15.54, False), ("boleh", 15.78, False), ("buka", 15.98, True)]),
    (17.62, [("Sekiranya", 16.78, False), ("kita", 17.30, False)]),
    (19.15, [("nak", 17.64, False), ("cuci", 17.82, True), ("kotoran", 18.44, False)]),
    (20.40, [("Dia", 19.52, False), ("pun", 19.66, False), ("tebal", 19.78, True)]),
]
HOOK = dict(end=4.10, x=40, y=660, kicker="Kasut", title="Larrie.", title_at=0.32,
            sub=[(G(("Naik ", False), ("kereta", True)), 2.12), (G(("· naik ", False), ("motor", True)), 3.14)])
LABELS = [
    (14.16, 16.60, "pelapik dalam"),
    (16.78, 19.12, "nak cuci"),
]
HEADLINES = [
    (4.18, 5.28, G(("Sangat ", False), ("sesuai.", True))),
    (10.84, 12.10, G(("Desain ", False), ("menarik.", True))),
    (12.16, 13.42, G(("Dalam ", False), ("tebal", True), (" ✓", False))),
    (13.50, 14.10, G(("Ada ", False), ("span", True), (" ✓", False))),
]
PANELS = [
    dict(start=5.34, end=10.76, label="kasut ni", title=("Sangat", "selesa."),
         items=[(6.72, "01", G(("Tapak ", False), ("tebal", True))),
                (8.00, "02", G(("Anti-", False), ("slip", True))),
                (8.80, "03", G(("Basah pun ", False), ("tak licin", True)))]),
]
CTA = dict(at=20.46, y=1150, kicker="SELESA & ANTI-SLIP", name=[G(("Kasut", False)), G(("Larrie", True))],
           desc=G(("Tapak tebal. ", False), ("Pelapik boleh buka", True), (".", False)),
           button="Tekan beg kuning", button_at=20.95)
# latar teks cover digelapkan (baju bercorak): bina cover daripada cover_raw.mp4 –
#   gradien hitam alpha 0→.6 pada y 560–1180 ditindih atas raw.mp4 (ffmpeg geq + overlay)
COVERS = [  # at = masa ASAL; kasut di pinggang → teks di dada (y 610)
    dict(at=30.6, y=610, label="anti-slip", kicker="Sangat selesa", name=[G(("Kasut", False)), G(("Larrie", True))],
         points=[G(("Tapak ", False), ("tebal", True))]),
    dict(at=3.6, y=610, label="naik kereta · motor", kicker="Desain menarik", name=[G(("Kasut", False)), G(("Larrie", True))],
         points=[G(("Pelapik ", False), ("boleh buka", True))]),
]
