# Mesin gunting rambut Kemei (Drive 14DS-_B4Pn30Usa2Gd27yieysQx70y9co)
# Diluluskan owner; render akhir + cover dihantar
# RAW = raw_b.mp4: styles/style-4/tools/prep_bright.sh raw.mp4 raw_b.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.52),     # bunyi mesin sebelum "Santai-santai"
    (2.45, 3.105),   # "o-key" sebelum "gunting" ("-key" tamat 3.10)
    (4.15, 5.01),    # bunyi mesin + "o-key" ("-key" tamat 4.99) sebelum "menggunakan"
    (5.88, 6.08),    # jeda
    (7.80, 8.32),    # "-key" (okey) selepas "Kemei"
    (11.82, 13.10),  # "-key" + "haa" sebelum "jimat"
    (14.52, 14.90),  # "-key" selepas "belanja"
    (16.16, 16.84),  # "nah" sebelum "setahun"
    (18.24, 18.58),  # "aa" sebelum "dua"
    (19.66, 20.42),  # jeda + "aa" sebelum "lagi"
    (21.98, 23.66),  # "aa, tengok" + jeda berjalan
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.75
PUNCH_Y = 0.35
VIDEO_AT = {8.32: 7.5}   # tiada muka: skrin bateri nampak semasa "indikator bateri" disebut
BRIGHTEN = None
G = lambda *p: list(p)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 20.05
HEAD_Y = 165         # hampir tiada muka dalam frame → tajuk di atas
CAPTION_Y = 1560     # atas baju budak, bawah kepala
SHADE = True
CAPTION_PILL = True  # baju berjalur biru cerah
CTA_DARK = True
PHOTO = dict(at=8.5, crop=(0, 600, 1080, 820))   # skrin bateri + jenama Kemei
CAPTIONS = [
    (1.06, [("Santai-santai", 0.08, True)]),
    (1.92, [("di", 1.06, False), ("hari", 1.24, False), ("minggu,", 1.42, True)]),
    (2.96, [("gunting", 1.95, False), ("rambut", 2.30, False), ("anak", 2.66, True)]),
    (3.84, [("menggunakan", 3.00, False)]),
    (4.76, [("mesin", 3.92, False), ("rambut", 4.28, False)]),
    (5.38, [("Kemei.", 4.80, True)]),
    (6.32, [("Ada", 5.60, False), ("indikator", 5.82, False)]),
    (7.20, [("bateri", 6.32, True), ("dia.", 6.78, False)]),
    (8.10, [("Sangat", 7.44, False), ("tajam", 7.76, True)]),
    (8.88, [("gunting", 8.10, False), ("rambut.", 8.32, False)]),
    (10.28, [("Jimat", 9.10, True), ("kos", 9.42, False), ("belanja", 9.70, False)]),
    (11.44, [("dalam", 10.36, False), ("setiap", 10.58, False), ("bulan.", 11.02, True)]),
    (12.84, [("Setahun", 11.60, True), ("dah", 12.08, False), ("berapa", 12.24, False), ("dah.", 12.66, False)]),
    (13.92, [("Dua,", 12.87, False), ("tiga", 13.09, False), ("orang", 13.35, False), ("anak,", 13.65, True)]),
    (14.72, [("lagi", 13.95, False), ("banyak", 14.26, True), ("kita", 14.52, False)]),
    (15.46, [("boleh", 14.74, False), ("jimat.", 14.92, True)]),
    (16.90, [("Desain", 15.60, False), ("pun", 15.98, False), ("sangat", 16.10, False), ("menarik.", 16.34, True)]),
]
HOOK = dict(end=3.75, x=40, y=60, kicker="Santai hari minggu", title="Gunting.", title_at=0.3,
            sub=[(G(("rambut ", False), ("anak", True)), 2.30)])
LABELS = [
    (3.90, 5.38, "mesin rambut"),
    (5.60, 8.88, "kelebihan"),
]
HEADLINES = [
    (4.80, 5.50, G(("Kemei.", True))),
    (5.82, 7.30, G(("Indikator ", False), ("bateri", True))),
    (7.44, 8.95, G(("Sangat ", False), ("tajam.", True))),
    (9.10, 10.28, G(("Jimat ", False), ("kos.", True))),
    (16.10, 16.90, G(("Sangat ", False), ("menarik.", True))),
]
PANELS = [
    dict(start=10.30, end=15.50, label="gunting sendiri", title=("Boleh", "jimat."),
         items=[(10.58, "01", G(("Setiap ", False), ("bulan", True))),
                (11.60, "02", G(("Setahun ", False), ("dah berapa", True))),
                (12.87, "03", G(("2–3 orang ", False), ("anak", True)))]),
]
CTA = dict(at=16.94, y=1150, photo_y=400, kicker="SANGAT TAJAM", name=[G(("Mesin", False)), G(("Rambut", True))],
           desc=G(("Kemei. ", False), ("Ada indikator bateri", True), (".", False)),
           button="Tekan beg kuning", button_at=17.95)
COVERS = [  # masa ASAL
    dict(at=8.1, y=240, label="kemei", kicker="Sangat tajam", name=[G(("Mesin", False)), G(("Rambut", True))], points=[]),
    dict(at=18.0, y=1130, label="kemei", kicker="Gunting rambut anak", name=[G(("Mesin", False)), G(("Rambut", True))],
         points=[G(("Jimat ", False), ("setiap bulan", True)), G(("Ada ", False), ("indikator bateri", True))]),
]
