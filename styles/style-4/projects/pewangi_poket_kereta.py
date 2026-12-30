# Pewangi Poket – kereta & bilik (Drive 1LeCjLD6KSMvxT5JJEpQWssX0ALFm3Lhc)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 1.28),    # "aa" + "sangat ba–" (mula semula) → ambil "Sangat harum baunya"
    (2.75, 3.50),    # "aa"
    (3.90, 4.66),    # gagap "tak m–"
    (7.78, 7.99),    # "okey" (rapat dengan "ketahanan")
    (10.15, 10.96),  # "okey, aa" (bunyi "l" untuk "letak" dikekalkan)
    (21.56, 21.90),  # "okey"
]
SRC_END = 25.03      # selepas "beg kuning", sebelum barang berlaga
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.87
HEAD_Y = 1445         # kepala dekat atas, produk di dada/pinggang → teks bawah produk
CAPTION_Y = 1610
SHADE = True          # baju hijau pucat / meja cerah
PHOTO = dict(at=24.2, crop=(300, 780, 670, 500))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.26, [("Sangat", 0.05, False), ("harum", 0.40, True), ("baunya", 0.78, False)]),
    (1.80, [("tengok", 1.32, False)]),
    (3.02, [("tak", 1.84, False), ("menyengat", 2.04, True), ("hidung", 2.46, False)]),
    (4.44, [("tak", 3.10, False), ("memeningkan", 3.22, True), ("kepala", 3.78, False)]),
    (5.48, [("Ketahanan", 4.52, False), ("bau", 5.02, False), ("dia", 5.28, False)]),
    (6.46, [("30", 5.50, True), ("hari", 5.92, True)]),
    (7.44, [("Letak", 6.52, False), ("dalam", 6.86, False), ("kereta", 7.10, True)]),
    (8.70, [("sambil", 7.46, False), ("drive", 7.86, False), ("kereta", 8.10, False)]),
    (9.50, [("pergi", 8.80, False), ("kerja", 8.92, True)]),
    (10.34, [("balik", 9.56, False), ("kerja", 9.74, True)]),
    (11.20, [("ataupun", 10.42, False), ("jalan-jalan", 10.64, True)]),
    (12.48, [("bersama", 11.22, False), ("keluarga", 11.62, True)]),
    (13.60, [("sangat", 12.60, False), ("sesuai", 12.82, True)]),
    (14.74, [("Letak", 13.70, False), ("dalam", 13.84, False), ("bilik", 14.14, True)]),
    (15.34, [("tidur", 14.80, False)]),
    (16.20, [("lebih", 15.38, False), ("nyaman", 15.54, True)]),
    (16.92, [("lebih", 16.26, False), ("lena", 16.42, True)]),
]
HOOK = dict(end=3.02, x=40, y=1190, kicker="Pewangi poket", title="Harum.", title_at=0.30,
            sub=[(G(("Tak ", False), ("menyengat", True), (" hidung.", False)), 1.84)])
LABELS = [  # (mula, tamat, teks)
    (4.52, 6.46, "ketahanan bau"),
    (6.86, 12.50, "sesuai untuk"),
]
LABEL_Y = 1335        # di bawah produk, atas tajuk
HEADLINES = [
    (3.10, 4.44, G(("Tak ", False), ("pening", True), (" ✓", False))),
    (5.28, 6.46, G(("Tahan ", False), ("30 hari.", True))),
    (6.86, 8.72, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (8.80, 9.50, G(("Pergi ", False), ("kerja", True), (" ✓", False))),
    (9.56, 10.38, G(("Balik ", False), ("kerja", True), (" ✓", False))),
    (10.64, 11.58, G(("Jalan", False), ("-jalan", True), (" ✓", False))),
    (11.62, 12.50, G(("Satu ", False), ("keluarga", True), (" ✓", False))),
]
PANELS = [
    dict(start=12.58, end=16.95, label="dalam bilik", title=("Sangat", "sesuai."),
         items=[(13.84, "01", G(("Letak dalam ", False), ("bilik", True))), (15.38, "02", G(("Lebih ", False), ("nyaman", True))),
                (16.26, "03", G(("Lebih ", False), ("lena", True)))]),
]
SFX_QUIET = [(12.60, 13.55)]   # "sangat sesuai"
CTA = dict(at=17.00, y=1200, kicker="TAHAN 30 HARI", name=[G(("Pewangi", False)), G(("Poket", True))],
           desc=G(("Harum. ", False), ("Tak memeningkan", True), (".", False)),
           button="Tekan beg kuning", button_at=17.45, photo_y=520)
COVERS = [  # at = masa ASAL
    dict(at=24.2, y=1190, label="pewangi poket", kicker="Tahan 30 hari", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Harum · ", False), ("tak memeningkan", True))]),
    dict(at=0.0, y=1190, label="sesuai untuk", kicker="Tahan 30 hari", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Kereta · ", False), ("bilik", True))]),
]
