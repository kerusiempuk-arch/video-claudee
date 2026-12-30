# Ninjago Block Series – rumah banglo (Drive 1ANEGr9QCweTJNptqBF2IXpgq4oZCeAKA)
# RAW = raw_blur.mp4 (tulisan pada pakaian di latar kanan dikaburkan):
#   .venv-style1/bin/python -I styles/style-4/tools/blur_label.py raw.mp4 raw_blur.mp4 check.jpg \\
#     --scene 17.0,25.6,17.5:720,270,120,200:865,375,240,270
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.10, 5.41),    # "haa" sebelum "dengan dilengkapi"
    (8.95, 9.73),    # "okay. Haa" sebelum "satu kawasan"
    (12.08, 12.92),  # "dengan ba–" tergantung (diulang penuh selepasnya)
    (16.72, 17.17),  # "okay" sebelum "pemikiran"
]
SRC_END = 25.15      # selepas ni kamera/produk bergerak
TAIL = 0.3
BRIGHTEN = dict(exposure=0.32, shadows=0.12)   # cerah tapi hitam kekal pekat
CAPTION_PILL = True   # kapsyen atas lantai marmar / blok berwarna (SHADE buat jalur gelap melintang produk)
PAD = 0.12
MIN_SILENCE = 0.36
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.17
HEAD_Y = 790          # dada, bawah dagu, atas menara merah
LABEL_Y = 46
CAPTION_Y = 1745      # bawah produk
PHOTO = dict(at=22.5, crop=(0, 900, 1080, 860))
G = lambda *p: list(p)
CAPTIONS = [
    (1.10, [("Ninjago", 0.30, True)]),
    (2.05, [("Block", 1.10, False), ("Series", 1.36, False)]),
    (2.66, [("Hari", 2.05, False), ("ini", 2.48, False)]),
    (3.16, [("anak", 2.66, False), ("aku", 2.88, False)]),
    (4.15, [("buat", 3.16, False), ("rumah", 3.34, True), ("pula", 3.74, False)]),
    (5.15, [("Rumah", 4.15, False), ("banglo", 4.58, True)]),
    (6.46, [("Dengan", 5.22, False), ("dilengkapi", 5.48, False)]),
    (7.80, [("aksesori-aksesori", 6.46, True)]),
    (8.72, [("Super", 7.80, False), ("Heroes", 8.14, False)]),
    (9.95, [("Satu", 8.76, False), ("kawasan", 9.06, False), ("rumah", 9.42, True)]),
    (10.90, [("Sangat", 10.08, False), ("menarik", 10.40, True)]),
    (11.58, [("Dengan", 10.92, False), ("bagi", 11.22, False)]),
    (12.12, [("mainan", 11.58, True)]),
    (12.90, [("Ninjago", 12.12, False)]),
    (13.54, [("Block", 12.90, False), ("Series", 13.16, False)]),
    (14.46, [("ke", 13.54, False), ("anak-anak", 13.76, True), ("ini", 14.16, False)]),
    (15.26, [("Pemikiran", 14.46, False), ("dia", 14.96, False)]),
    (16.25, [("akan", 15.26, False), ("lebih", 15.44, False), ("fokus", 15.64, True)]),
    (17.25, [("lebih", 16.34, False), ("kreatif", 16.56, True)]),
    (18.45, [("Macam-macam", 17.32, True), ("boleh", 17.78, False), ("buat", 17.98, False)]),
]
HOOK = dict(end=3.25, x=40, y=1405, kicker="Mainan blok", title="Ninjago.", title_at=0.3,
            sub=[(G(("Block Series · ", False),), 1.10), (G(("rumah banglo", True),), 1.50)])
LABELS = [
    (3.34, 5.20, "rumah"),
    (11.00, 14.30, "mainan anak"),
]
HEADLINES = [
    (3.34, 4.18, G(("Buat ", False), ("rumah.", True))),
    (4.22, 5.22, G(("Rumah ", False), ("banglo.", True))),
    (15.44, 16.28, G(("Lebih ", False), ("fokus", True), (" ✓", True))),
    (16.34, 17.26, G(("Lebih ", False), ("kreatif", True), (" ✓", True))),
    (17.32, 18.46, G(("Macam-macam ", False), ("boleh.", True))),
]
PANELS = [
    dict(start=6.40, end=10.92, label="satu kawasan rumah", title=("Sangat", "menarik."),
         items=[(6.55, "01", G(("Lengkap ", False), ("aksesori", True))),
                (7.80, "02", G(("Super ", False), ("Heroes", True))),
                (8.86, "03", G(("Satu ", False), ("kawasan rumah", True)))]),
]
CTA = dict(at=18.48, y=1150, kicker="MAINAN BLOK KREATIF", name=[G(("Ninjago", False)), G(("Block Series", True))],
           desc=G(("Lebih fokus. ", False), ("Lebih kreatif", True), (".", False)), button="Tekan beg kuning", button_at=19.30)
COVERS = [
    dict(at=22.5, y=610, label="rumah banglo", kicker="MAINAN BLOK KREATIF", name=[G(("Ninjago", False)), G(("Block Series", True))],
         points=["Lebih fokus & kreatif"]),
    dict(at=0.3, y=1230, label="rumah banglo", kicker="MAINAN BLOK KREATIF", name=[G(("Ninjago", False)), G(("Block Series", True))],
         points=["Lengkap aksesori", "Super Heroes"]),
]
