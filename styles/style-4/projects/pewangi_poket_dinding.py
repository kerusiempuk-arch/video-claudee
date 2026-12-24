# Pewangi Poket – dinding kuning (Drive 1I1llb8lQoCRj82Zf5j3WmXH5pwUmExS0)
REMOVE = [
    (0.00, 1.26),    # "haa"
    (11.90, 12.98),  # "okay, sa–" (mula tak jadi)
    (16.70, 17.34),  # "tak terla–" (mula tak jadi)
    (20.46, 20.86),  # "okay"
    (21.80, 22.86),  # "perfume" ulang (simpan "perfume pocket")
]
SRC_END = 24.86      # dia berpaling selepas ini
TAIL = 1.0
PUNCH_Y = 0.25
BRIGHTEN = dict(shadows=0.28)   # dinding cerah tapi muka gelap → cerahkan bahagian gelap sahaja
PAD = 0.12
MIN_SILENCE = 0.36

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 18.80
HEAD_Y = 955          # kepala di atas (punch-in), belang kuning di dada → tajuk atas kain hitam, atas pek
LABEL_Y = 46
CAPTION_Y = 1690      # bawah pek
PHOTO = dict(file="styles/style-1/projects/pewangi_poket_assets/6_perisa.jpg")   # gambar listing owner
G = lambda *p: list(p)
CAPTIONS = [
    (0.78, [("Pewangi", 0.05, True)]),
    (1.52, [("ataupun", 0.80, False)]),
    (2.50, [("perfume", 1.54, True), ("pocket", 1.90, True)]),
    (3.24, [("Ketahanan", 2.62, False), ("dia", 3.10, False)]),
    (4.30, [("30", 3.28, True), ("hari", 3.76, True)]),
    (6.05, [("Letak", 4.48, False), ("dalam", 4.76, False), ("bilik tidur", 5.04, True)]),
    (7.18, [("letak", 6.22, False), ("ruang", 6.44, True), ("tamu", 6.70, True)]),
    (8.30, [("letak", 7.26, False), ("dalam", 7.48, False), ("bilik air", 7.72, True)]),
    (9.98, [("ataupun", 8.34, False), ("dalam", 8.94, False), ("kereta", 9.20, True)]),
    (11.36, [("Sangat", 10.10, False), ("menyamankan", 10.44, True)]),
    (12.75, [("sangat", 11.46, False), ("menyegarkan", 11.70, True)]),
    (13.24, [("Bau", 12.86, False)]),
    (14.40, [("tak", 13.28, True), ("menyakit", 13.46, True), ("hidung", 13.90, True)]),
    (15.84, [("Ada", 14.48, False), ("pelbagai", 14.70, False), ("perisa", 15.20, True)]),
]
HOOK = dict(end=2.58, x=40, y=640, kicker="Tahan 30 hari", title="Pewangi.", title_at=0.08,
            sub=[(G(("Perfume ", False), ("pocket", True), (".", False)), 1.54)])
LABELS = [
    (2.62, 4.36, "ketahanan"),
    (4.48, 9.95, "letak di mana"),
    (14.48, 15.84, "perisa"),
]
HEADLINES = [
    (3.10, 4.40, G(("Tahan ", False), ("30 hari.", True))),
    (5.04, 6.16, G(("Bilik ", False), ("tidur", True), (" ✓", False))),
    (6.44, 7.20, G(("Ruang ", False), ("tamu", True), (" ✓", False))),
    (7.72, 8.36, G(("Bilik ", False), ("air", True), (" ✓", False))),
    (8.94, 9.96, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (14.70, 15.84, G(("Pelbagai ", False), ("perisa.", True))),
]
PANELS = [
    dict(start=10.02, end=14.42, label="pewangi poket", title=("Tahan", "30 hari."),
         items=[(10.44, "01", G(("Sangat ", False), ("menyamankan", True))),
                (11.70, "02", G(("Sangat ", False), ("menyegarkan", True))),
                (13.28, "03", G(("Tak menyakit ", False), ("hidung", True)))]),
]
CTA = dict(at=15.88, y=1150, kicker="PELBAGAI PERISA", name=[G(("Pewangi", False)), G(("Poket", True))],
           desc=G(("Sangat menyegarkan. ", False), ("Tahan 30 hari", True), (".", False)),
           button="Tekan beg kuning", button_at=16.30)
COVERS = [  # at = masa video ASAL
    dict(at=24.0, y=600, label="pelbagai perisa", kicker="Tahan 30 hari", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Sangat ", False), ("menyegarkan", True))]),
    dict(at=5.4, y=600, label="letak di mana", kicker="Tahan 30 hari", name=[G(("Pewangi", False)), G(("Poket", True))],
         points=[G(("Bilik · bilik air · ", False), ("kereta", True))]),
]
