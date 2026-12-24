# Paip Sinki Double (Drive 14S_lc5LjgzujYCgHHdA6v94lTTlnehxZ)
# RAW = raw_m.mp4 (bunyi selepas "beg kuning" disenyapkan):
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,30.60)'" -c:a aac -b:a 192k raw_m.mp4
REMOVE = [
    (2.66, 3.62),    # "okey"
    (12.60, 13.52),  # "nah" + bunyi paip dibuka
    (13.96, 14.32),  # jeda (bunyi air, tak dikesan auto)
    (15.36, 15.78),  # jeda
    (17.50, 17.82),  # jeda
    (20.45, 21.55),  # "nah"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.75
PUNCH_Y = 0.5
# 8.40 ("ti-ga ratus") dan 10.35 ("ki-ta") = suku kata, bukan "okey" → jangan potong

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.61
HEAD_Y = 165          # hampir tiada muka (tangan + paip) → tajuk atas dinding
LABEL_Y = 46
SHADE = True          # dinding jubin putih → bayang di belakang tajuk & kapsyen
PHOTO = dict(at=2.5, crop=(90, 340, 960, 730))
G = lambda *p: list(p)
CAPTIONS = [
    (1.20, [("Paip", 0.05, False), ("sinki", 0.46, True)]),
    (1.95, [("double", 1.24, True)]),
    (3.18, [("Boleh", 2.05, False), ("nak", 2.48, False), ("laras", 2.72, True)]),
    (4.08, [("Nak", 3.22, False), ("tinggi", 3.40, True)]),
    (4.76, [("nak", 4.18, False), ("rendah", 4.32, True)]),
    (6.25, [("nak", 4.84, False), ("pusing", 5.00, False), ("kanan", 5.36, True), ("kiri", 5.82, True)]),
    (8.15, [("360", 6.34, True), ("darjah", 7.46, True)]),
    (9.26, [("Kita", 8.32, False), ("tengok", 8.82, False)]),
    (10.00, [("air", 9.36, True), ("keluar", 9.54, True)]),
    # 10.18–11.40 "Air … sikit" tak jelas → suara kekal, tiada kapsyen
    (13.30, [("Air", 11.66, False), ("ke", 11.94, False), ("seluruh", 12.16, True), ("lubang", 12.52, True)]),
    (13.96, [("Dan", 13.38, False), ("ini", 13.58, False)]),
    (15.60, [("air", 14.00, False), ("yang", 14.24, False), ("lubang", 14.42, True), ("tengah", 14.70, True), ("saja", 15.06, False)]),
    (17.02, [("Tengok", 15.80, False), ("sangat", 16.20, False), ("senang", 16.50, True)]),
    (18.30, [("sangat", 17.05, False), ("memudahkan", 17.28, True)]),
]
HOOK = dict(end=3.18, x=40, y=40, kicker="Satu paip, dua kepala", title="Paip sinki.", title_at=0.10,
            sub=[(G(("Yang ", False), ("double", True), (".", False)), 1.24)])
LABELS = [
    (3.22, 8.20, "boleh laras"),
    (8.32, 15.65, "cara air keluar"),
]
HEADLINES = [
    (3.22, 4.14, G(("Nak ", False), ("tinggi", True), (" ✓", False))),
    (4.18, 4.80, G(("Nak ", False), ("rendah", True), (" ✓", False))),
    (4.84, 6.28, G(("Pusing ", False), ("kanan kiri", True), (" ✓", False))),
    (6.34, 8.20, G(("360", True), (" darjah.", False))),
    (12.16, 13.32, G(("Seluruh", True), (" lubang ✓", False))),
    (14.42, 15.65, G(("Lubang ", False), ("tengah", True), (" ✓", False))),
]
PANELS = [
    dict(start=15.74, end=18.32, label="paip sinki double", title=("Sangat", "senang."),
         items=[(16.20, "01", G(("Laras ", False), ("tinggi & rendah", True))),
                (16.70, "02", G(("Pusing ", False), ("360 darjah", True))),
                (17.20, "03", G(("Dua ", False), ("cara air keluar", True)))]),
]
CTA = dict(at=18.32, y=1170, kicker="SANGAT MEMUDAHKAN", name=[G(("Paip Sinki", False)), G(("Double", True))],
           desc=G(("Boleh laras. ", False), ("Pusing 360 darjah", True), (".", False)),
           button="Tekan beg kuning", button_at=19.20,
           photo_y=600, photo_right=590, photo_w=430, photo_h=327)   # atas dinding kosong di kiri (orang di kanan)
COVERS = [  # at = masa video ASAL
    dict(at=2.5, y=1180, label="dua kepala", kicker="Sangat memudahkan", name=[G(("Paip Sinki", False)), G(("Double", True))],
         points=[G(("Pusing ", False), ("360 darjah", True))]),
    dict(at=17.0, y=1180, label="dua cara air", kicker="Boleh laras", name=[G(("Paip Sinki", False)), G(("Double", True))],
         points=[G(("Seluruh lubang · ", False), ("lubang tengah", True))]),
]
