# Koyok Halia (Drive 1uIK3K7aCT2sIGCTEp4VpZiZ5pD5HJkpA)
# RAW: tools/prep_bright.sh raw.mp4 raw_b.mp4 (muka gelap depan dinding cerah), kemudian senyapkan hujung:
#   ffmpeg -i raw_b.mp4 -c:v copy -af "volume=0:enable='gte(t,28.72)'" -c:a aac -b:a 192k raw_m.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.04, 2.32),    # "aa" sebelum "sebabnya"
    (2.98, 3.40),    # "aa" sebelum "sangat"
    (4.42, 4.85),    # "haa" bersambung dengan "ini"
    (7.39, 7.77),    # "aa" sebelum "halia"
    (8.44, 9.10),    # "okey, haa"
    (10.64, 11.14),  # "aa" sebelum "drive"
    (13.38, 15.93),  # "ataupun outstation" (ambilan pertama, ada suara lain) → simpan yang kedua
    (18.72, 20.93),  # "aa" + "lenguh betis, tampal kat be–" (hujung "betis" putus) → simpan ambilan kedua yang lengkap
    (23.80, 24.21),  # "aa" sebelum "sebelum"
    (26.04, 26.30),  # "okey" sebelum "sangat"
]
SRC_END = 28.95      # sebelum berpaling dari kamera
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.24
PUNCH_Y = 0.25
BRIGHTEN = None

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 20.25
HEAD_Y = 720          # kepala di atas frame, pek di pinggang → tajuk di dada
LABEL_Y = 800
CAPTION_Y = 1700
CAPTION_PILL = True   # baju biru kehijauan cerah
CTA_DARK = True
PHOTO = dict(at=11.7, crop=(0, 860, 640, 500))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (0.88, [("Aku", 0.05, False), ("dah", 0.46, False), ("repeat", 0.58, True)]),
    (2.04, [("banyak kali", 0.88, True), ("dah", 1.44, False), ("benda ni", 1.64, False)]),
    (2.68, [("sebabnya", 2.08, False)]),
    (3.66, [("sangat", 2.72, False), ("berpuas hati", 3.02, True)]),
    (4.86, [("Ini", 3.74, False), ("pelekat", 4.30, False)]),
    (6.70, [("ataupun", 4.92, False), ("koyok", 5.52, False), ("halia", 6.06, True)]),
    (8.24, [("Dia", 6.74, False), ("rasa", 6.94, False), ("berangin", 7.24, True), ("saja", 7.78, False)]),
    (9.64, [("Drive", 8.36, False), ("kereta", 8.58, False), ("jauh-jauh", 9.00, True)]),
    (10.46, [("balik", 9.68, False), ("kampung", 9.84, True)]),
    (11.70, [("ataupun", 10.52, False), ("outstation", 10.92, True)]),
    (12.98, [("tampal", 11.90, False), ("kat", 12.24, False), ("bahu ni", 12.38, True)]),
    (13.62, [("Lenguh", 13.03, False), ("betis", 13.29, True)]),
    (14.66, [("tampal", 13.67, False), ("kat", 14.03, False), ("betis", 14.17, True)]),
    (15.80, [("Sakit", 14.74, False), ("tapak kaki", 15.12, True)]),
    (16.82, [("sebelum", 15.94, False), ("tidur tu", 16.20, True)]),
    (17.58, [("cuba", 16.90, False), ("tampal", 17.14, True)]),
]
HOOK = dict(end=3.62, x=40, y=745, kicker="Dah repeat banyak kali", title="Koyok.", title_at=0.35,
            sub=[(G(("Sangat ", False), ("berpuas hati", True)), 2.72)])
LABELS = [  # (mula, tamat, teks)
    (3.74, 8.24, "koyok halia"),
    (8.36, 11.75, "sesuai untuk"),
]
HEADLINES = [  # baju biru kehijauan → tajuk putih, ✓ sahaja hijau
    (5.52, 6.70, G(("Koyok halia.", False))),
    (6.74, 8.26, G(("Rasa berangin.", False))),
    (8.36, 9.64, G(("Drive jauh", False), (" ✓", True))),
    (9.68, 10.86, G(("Balik kampung", False), (" ✓", True))),
    (10.92, 11.75, G(("Outstation", False), (" ✓", True))),
]
PANELS = [
    dict(start=11.82, end=17.60, label="bila lenguh", title=("Cuba", "tampal."),
         items=[(12.24, "01", G(("Kat ", False), ("bahu", True))), (13.03, "02", G(("Lenguh ", False), ("betis", True))),
                (14.74, "03", G(("Sakit ", False), ("tapak kaki", True))), (15.94, "04", G(("Sebelum ", False), ("tidur", True)))]),
]
CTA = dict(at=17.64, y=1150, kicker="SANGAT MEMBANTU", name=[G(("Koyok", False)), G(("Halia", True))],
           desc=G(("Bahu · betis · ", False), ("tapak kaki", True)), button="Tekan beg kuning", button_at=17.99)
COVERS = [  # at = masa ASAL
    dict(at=11.7, y=1330, label="koyok halia", kicker="Bila lenguh", name=[G(("Koyok", False)), G(("Halia", True))], points=[]),
    dict(at=26.7, y=1130, label="koyok halia", kicker="Cuba tampal", name=[G(("Koyok", False)), G(("Halia", True))],
         points=[G(("Bahu · betis · ", False), ("tapak kaki", True))]),
]
