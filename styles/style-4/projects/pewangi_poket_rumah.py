# Pewangi Poket aer – rumah & kereta (Drive 1y0Un5hseA_Elwns0PKS-fbrqZbUb4Pj0) — produk sama: pewangi_poket.py, pewangi_poket_perisa.py (video lain)
# label balang di latar dikaburkan dahulu → RAW = raw_blur.mp4 (build + cover):
#   blur_label.py raw.mp4 raw_blur.mp4 blur.jpg --scene 0.6,4.23,1.5:10,440,95,135:-40,425,155,170 --scene 4.22,4.6,4.4:0,340,70,130:-60,335,155,165 --scene 4.6,8.4,6.4:105,260,105,135:88,248,140,172 --scene 11.1,13.2,11.3:25,490,85,120:8,475,122,155 --scene 18.4,19.75,19.6:105,470,100,135:88,460,135,172 --scene 19.74,20.6,20.1:150,440,90,115:130,420,150,165 --fix 18.5,18.97:-60,455,145,160 --fix 11.61,11.87:-60,500,165,170 --fix 11.87,12.3:-70,555,115,150 --fix 12.3,12.8:-70,600,130,145 --fix 12.8,13.25:-60,585,160,160
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.79),    # "haa" sebelum "perfume"
    (1.90, 2.90),    # "haa"
    (8.10, 11.24),   # "okay" + "haa, bau sangat… bau" (ambilan separuh); simpan "bau sangat menyamankan"
    (13.10, 14.05),  # "okay" + "haa"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.5            # video pendek, butang CTA ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 13.72
HEAD_Y = 1400         # kepala di bucu atas + pek di dada → tajuk bawah pek (atas baju hitam)
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(file="styles/style-1/projects/pewangi_poket_assets/6_perisa.jpg")   # gambar listing owner
G = lambda *p: list(p)
CAPTIONS = [
    (1.05, [("Perfume", 0.04, False), ("pocket", 0.60, True)]),
    (2.24, [("Letak", 1.18, False), ("dalam", 1.58, False), ("rumah", 1.80, True)]),
    (3.36, [("letak", 2.40, False), ("bilik", 2.72, False), ("air", 3.00, True)]),
    (4.04, [("bilik", 3.41, False), ("tidur", 3.58, True)]),
    (4.60, [("ruang", 4.08, False), ("tamu", 4.22, True)]),
    (5.22, [("ataupun", 4.68, False), ("letak", 5.02, False)]),
    (6.10, [("dalam", 5.26, False), ("kereta", 5.52, True)]),
    (8.00, [("Bau", 6.20, False), ("sangat", 6.62, False), ("menyamankan", 6.98, True)]),
    (9.10, [("Satu", 8.08, False), ("pieces", 8.40, True), ("ni", 8.82, False)]),
    (10.42, [("dia", 9.20, False), ("boleh", 9.38, False), ("tahan", 9.62, True)]),
    (11.30, [("sampai", 10.12, False), ("30", 10.46, True), ("hari", 10.80, True)]),
]
HOOK = dict(end=2.27, x=40, y=1230, kicker="Untuk rumah & kereta", title="Pewangi.", title_at=0.10,
            sub=[(G(("Perfume ", False), ("pocket", True), (".", False)), 0.60)])
LABELS = [
    (2.32, 6.12, "letak mana"),
]
HEADLINES = [
    (2.40, 3.37, G(("Bilik ", False), ("air", True), (" ✓", False))),
    (3.41, 4.04, G(("Bilik ", False), ("tidur", True), (" ✓", False))),
    (4.08, 4.62, G(("Ruang ", False), ("tamu", True), (" ✓", False))),
    (4.66, 6.14, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (6.20, 8.00, G(("Bau ", False), ("menyamankan.", True))),
]
PANELS = [
    dict(start=8.05, end=11.30, label="ketahanan", title=("Tahan", "lama."),
         items=[(8.40, "01", G(("Satu ", False), ("pieces", True), (" saja", False))),
                (9.40, "02", G(("Bau ", False), ("menyamankan", True))),
                (10.40, "03", G(("Sampai ", False), ("30 hari", True)))]),
]
CTA = dict(at=11.32, y=1270, kicker="BAU MENYAMANKAN", name=[G(("Pewangi", False)), G(("Poket", True))],
           desc=G(("Rumah & kereta. ", False), ("Tahan 30 hari", True), (".", False)),
           button="Tekan beg kuning", button_at=11.62)
COVERS = [  # at = masa video ASAL
    dict(at=18.6, y=1240, label="rumah & kereta", kicker="Tahan 30 hari", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Bau ", False), ("menyamankan", True))]),
    dict(at=5.17, y=1190, label="letak mana", kicker="Bau menyamankan", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Bilik air · bilik tidur · ", False), ("kereta", True))]),
]
