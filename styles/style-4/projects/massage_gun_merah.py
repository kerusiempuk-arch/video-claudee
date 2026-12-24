# Massage Gun merah, 4 kepala (Drive 17aKo1Ot7ATNORJfxSIxiGu3TiIJlobpo)
# (massage gun pernah diedit dalam Style 2: projects/massage_gun.py – video lain)
# RAW = raw_m.mp4 (bunyi angin selepas "beg kuning" disenyapkan):
#   ffmpeg -i raw.mp4 -c:v copy -af "afade=t=out:st=32.46:d=0.12" -c:a aac -b:a 192k raw_m.mp4
# logo jenama lain pada seluar dipadam → RAW build + cover = raw_b.mp4:
#   .venv-style1/bin/python -I styles/style-4/projects/massage_gun_merah_assets/padam_logo.py raw_m.mp4 raw_b.mp4
# ---------- potongan (build.py) – masa ikut video ASAL. Latar berangin → jeda dibuang manual, auto dimatikan
SILENCE_DB = -90
REMOVE = [
    (0.0, 0.965),    # "aa" (spektrogram: /s/ "sangat" mula 0.97)
    (2.10, 2.60),    # "aa"
    (3.57, 3.70),    # jeda
    (4.74, 5.46),    # "nah"
    (7.25, 7.70),    # "okay"
    (9.08, 9.82),    # "aa, tengah" (gagap)
    (10.74, 11.50),  # jeda + "aa"
    (12.22, 13.12),  # jeda
    (14.34, 14.60),  # jeda
    (16.02, 16.55),  # "okay"
    (19.40, 21.86),  # "okay, aa"
    (26.54, 26.70),  # jeda
    (29.52, 29.70),  # jeda
]
SRC_END = 33.35
TAIL = 0.9
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 24.59
HEAD_Y = 1400         # berdiri, alat dipegang di dada/pinggang → teks di bawah tangan
CAPTION_Y = 1580
LABEL_Y = 1290        # kepala di kiri atas frame → pil di atas tajuk, bukan 46
SHADE = True          # baju biru cerah di belakang tajuk/kapsyen
PHOTO = dict(at=31.0, crop=(150, 1060, 900, 680))
G = lambda *p: list(p)
CAPTIONS = [
    (1.12, [("Sangat", 0.05, False), ("selesa", 0.53, True)]),
    (2.10, [("Nak", 1.18, False), ("urut", 1.40, False), ("bahu", 1.60, True)]),
    (3.14, [("urut", 2.28, False), ("leher", 2.52, True)]),
    (4.92, [("Ini", 3.22, False), ("menggunakan", 3.55, False), ("massage gun", 4.07, True), ("ni", 4.69, False)]),
    (6.30, [("Kepala", 5.23, False), ("yang", 5.68, False), ("bulat", 6.00, True)]),
    (7.23, [("tengah", 6.33, False), ("vibrate", 6.65, True), ("tu", 7.08, False)]),
    (7.95, [("Yang", 7.33, False), ("macam", 7.42, False), ("ni", 7.73, False)]),
    (9.20, [("yang", 8.08, False), ("panjang", 8.21, True), ("macam", 8.69, False), ("ni", 8.95, False)]),
    (10.59, [("dan", 9.33, False), ("yang", 9.45, False), ("bercabang", 9.57, True), ("macam ni", 10.12, False)]),
    (11.70, [("Kita", 10.74, False), ("boleh", 10.87, False), ("tukar-tukar", 11.07, True)]),
    (13.44, [("ikut", 11.71, False), ("kesesuaian", 12.03, True), ("yang", 12.59, False), ("kita nak", 12.98, False)]),
    (14.68, [("Urut", 13.60, False), ("badan", 13.82, True)]),
    (15.90, [("sangat", 14.71, False), ("selesa", 14.96, True)]),
    (17.06, [("Balik", 15.95, False), ("kerja", 16.12, False), ("penat-penat", 16.40, True)]),
    (18.10, [("sambil", 17.08, False), ("baring-baring", 17.51, True)]),
    (19.14, [("Tengok", 18.27, False), ("TV", 18.54, True), ("ke", 18.84, False)]),
    (20.02, [("melayan", 19.17, False), ("anak-anak", 19.48, True)]),
    # "awak/buat sendiri" (20.0–20.9) tak jelas → suara kekal, tiada kapsyen
]
HOOK = dict(end=3.14, x=40, y=1080, kicker="Sangat selesa", title="Massage gun.", title_at=0.25,
            sub=[(G(("Urut ", False), ("bahu", True)), 1.40), (G(("· urut ", False), ("leher", True)), 2.28)])
LABELS = [
    (5.10, 10.60, "pilihan kepala"),
]
HEADLINES = [
    (5.23, 7.22, G(("Kepala ", False), ("bulat", True), (" ✓", False))),
    (8.10, 9.18, G(("Yang ", False), ("panjang", True), (" ✓", False))),
    (9.45, 10.60, G(("Bercabang", True), (" ✓", False))),
    (10.80, 13.40, G(("Boleh ", False), ("tukar-tukar.", True))),
    (18.27, 19.12, G(("Tengok ", False), ("TV", True), (" ✓", False))),
    (19.17, 20.60, G(("Layan ", False), ("anak-anak", True), (" ✓", False))),
]
PANELS = [
    dict(start=13.50, end=18.18, label="massage gun", title=("Sangat", "selesa."),
         items=[(13.85, "01", G(("Urut ", False), ("badan", True))),
                (16.12, "02", G(("Balik kerja ", False), ("penat", True))),
                (17.10, "03", G(("Sambil ", False), ("baring-baring", True)))]),
]
CTA = dict(at=21.00, y=1250, photo_y=740, kicker="SANGAT SELESA", name=[G(("Massage", False)), G(("Gun", True))],
           desc=G(("Pelbagai kepala. ", False), ("Boleh tukar-tukar", True), (".", False)),
           button="Tekan beg kuning", button_at=21.70)
COVERS = [  # at = masa video ASAL
    dict(at=22.95, y=1130, label="pelbagai kepala", kicker="Sangat selesa", name=[G(("Massage", False)), G(("Gun", True))],
         points=[G(("Bahu · leher · ", False), ("badan", True))]),
    dict(at=17.5, y=1200, label="boleh tukar kepala", kicker="Sangat selesa", name=[G(("Massage", False)), G(("Gun", True))],
         points=[G(("Bulat · panjang · ", False), ("bercabang", True))]),
]
