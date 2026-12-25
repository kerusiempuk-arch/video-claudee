# Payung Auto (Drive 1iJMUZd6qt00_DeO89z8BJIbGCkpQFZ5g)
# RAW = raw_m.mp4 – senyapkan suara selepas "beg kuning":
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,34.6)'" -c:a aac -b:a 192k raw_m.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.46),    # sebelum payung dibuka
    (1.20, 1.70),    # "aaa"
    (6.86, 7.05),    # jeda
    (12.02, 12.32),  # jeda
    (14.20, 14.56),  # nafas
    (17.34, 17.60),  # angin
    (20.88, 21.44),  # jeda
    (23.16, 23.36),  # jeda
    (25.32, 25.70),  # angin
    (27.24, 28.50),  # "okay" + jeda
    (29.46, 29.67),  # "haa"
    (30.30, 30.50),  # angin
]
SRC_END = 35.30
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.8
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.74
HEAD_Y = 62
HEAD_PX = 74          # kepala dekat atas → tajuk kecil sikit, tak kena rambut
LABEL_Y = 160         # kepala di kanan → pil di bawah tajuk, kiri (atas payung)
CAPTION_Y = 1500
PHOTO = dict(at=24.3, crop=(0, 470, 880, 680))   # payung berlipat + pemegang
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.20, [("Tengok", 0.64, False)]),
    (1.90, [("Buka", 1.24, False)]),
    (2.42, [("Senang", 2.02, False)]),
    (3.85, [("Ini", 2.46, False), ("payung", 2.72, False), ("auto", 3.12, False)]),
    (4.84, [("Pemegang", 4.04, False), ("dia", 4.54, False)]),
    (6.00, [("lain", 4.88, False), ("pada", 5.10, False), ("lain", 5.36, False)]),
    (7.02, [("Dia", 6.22, False), ("ada", 6.36, False), ("macam ni", 6.60, False)]),
    (7.95, [("cangkuk", 7.04, False), ("macam ni", 7.38, False)]),
    (8.64, [("Tak", 8.00, False), ("nak", 8.12, False), ("guna", 8.28, False)]),
    (9.62, [("kita", 8.66, False), ("boleh", 8.84, False), ("sangkut", 9.02, False)]),
    (10.42, [("gantung", 9.68, False)]),
    (11.44, [("Penat", 10.60, False), ("pegang", 10.82, False)]),
    (12.30, [("sangat", 11.48, False), ("selesa", 11.70, False)]),
    (13.60, [("Setiap", 12.60, False), ("jejari", 12.88, False)]),
    (14.60, [("ada", 13.68, False), ("spring", 13.94, True)]),
    (15.30, [("Jadinya", 14.75, False)]),
    (16.06, [("bila", 15.32, False), ("kita", 15.44, False), ("tutup", 15.68, True)]),
    (16.78, [("dia", 16.08, False), ("akan", 16.24, False), ("berlipat", 16.40, True)]),
    (17.80, [("dengan", 16.78, False), ("sendiri", 17.00, True)]),
    (18.60, [("Tengok", 17.98, False)]),
    (19.66, [("Sangat", 18.80, False), ("senang", 19.10, True)]),
    (20.35, [("Kemudian", 19.74, False)]),
    (21.12, [("tali", 20.52, True), ("ni", 20.84, False)]),
    (22.10, [("kita", 21.18, False), ("ikat", 21.34, True), ("saja", 21.70, False)]),
    (23.66, [("dan kita", 22.30, False), ("boleh", 22.84, False), ("gantung", 23.00, True)]),
    (24.60, [("Nak", 23.76, False), ("buka", 23.90, False)]),
    (25.36, [("macam", 24.76, False), ("tu", 24.98, False)]),
]
HOOK = dict(end=3.90, x=40, y=40, kicker="Ini payung", title="Auto.", title_at=0.05,
            sub=[(G(("Buka. ", False), ("Senang.", True)), 1.24)])
LABELS = [
    (4.04, 7.98, "pemegang"),
    (12.60, 14.70, "jejari"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.04, 6.10, G(("Pemegang ", False), ("lain.", True))),
    (6.22, 7.98, G(("Ada ", False), ("cangkuk.", True))),
    (8.66, 9.62, G(("Boleh ", False), ("sangkut", True), (" ✓", True))),
    (9.68, 10.50, G(("Boleh ", False), ("gantung", True), (" ✓", True))),
    (11.48, 12.52, G(("Sangat ", False), ("selesa.", True))),
    (12.88, 14.70, G(("Ada ", False), ("spring.", True))),
    (15.68, 17.90, G(("Lipat ", False), ("sendiri.", True))),
    (23.76, 24.70, G(("Nak ", False), ("buka?", True))),
    (24.76, 25.40, G(("Macam ", False), ("tu.", True))),
]
PANELS = [
    dict(start=18.80, end=23.66, label="bila tutup", title=("Sangat", "senang."),
         items=[(19.30, "01", G(("Lipat ", False), ("sendiri", True))), (21.34, "02", G(("Tali ", False), ("ikat saja", True))),
                (23.00, "03", G(("Boleh ", False), ("gantung", True)))]),
]
CTA = dict(at=25.44, y=1150, kicker="BUKA & LIPAT SENDIRI", name=[G(("Payung", False)), G(("Auto", True))],
           desc=G(("Pemegang selesa. ", False), ("Ada cangkuk", True), (".", False)),
           button="Tekan beg kuning", button_at=26.60)
COVERS = [  # at = masa ASAL
    dict(at=33.6, label="ada spring", kicker="Lipat sendiri", name=[G(("Payung", False)), G(("Auto", True))],
         points=[G(("Pemegang ", False), ("selesa", True))]),
    dict(at=1.5, label="ada cangkuk", kicker="Senang buka", name=[G(("Payung", False)), G(("Auto", True))],
         points=[G(("Boleh ", False), ("gantung", True))]),
]
