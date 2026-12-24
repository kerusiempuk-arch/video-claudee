# Paip Sinki Double (Drive 14S_lc5LjgzujYCgHHdA6v94lTTlnehxZ)
# RAW = raw_m.mp4 (bunyi selepas "beg kuning" disenyapkan):
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,30.60)'" -c:a aac -b:a 192k raw_m.mp4
REMOVE = [
    (2.66, 3.62),    # "okey"
    (12.60, 15.78),  # "nah" + "Air … sikit" (sebutan tak jelas – owner minta potong)
    (17.50, 17.82),  # jeda
    (20.45, 21.55),  # "nah"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.75
PUNCH_Y = 0.5
# 8.40 ("ti-ga ratus") dan 10.35 ("ki-ta") = suku kata, bukan "okey" → jangan potong

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.13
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
    (11.82, [("Air", 10.18, False), ("ke", 10.46, False), ("seluruh", 10.68, True), ("lubang", 11.04, True)]),
    (12.48, [("Dan", 11.90, False), ("ini", 12.10, False)]),
    (14.12, [("air", 12.52, False), ("yang", 12.76, False), ("lubang", 12.94, True), ("tengah", 13.22, True), ("saja", 13.58, False)]),
    (15.54, [("Tengok", 14.32, False), ("sangat", 14.72, False), ("senang", 15.02, True)]),
    (16.82, [("sangat", 15.57, False), ("memudahkan", 15.80, True)]),
]
HOOK = dict(end=3.18, x=40, y=40, kicker="Satu paip, dua kepala", title="Paip sinki.", title_at=0.10,
            sub=[(G(("Yang ", False), ("double", True), (".", False)), 1.24)])
LABELS = [
    (3.22, 8.20, "boleh laras"),
    (8.32, 14.17, "cara air keluar"),
]
HEADLINES = [
    (3.22, 4.14, G(("Nak ", False), ("tinggi", True), (" ✓", False))),
    (4.18, 4.80, G(("Nak ", False), ("rendah", True), (" ✓", False))),
    (4.84, 6.28, G(("Pusing ", False), ("kanan kiri", True), (" ✓", False))),
    (6.34, 8.20, G(("360", True), (" darjah.", False))),
    (10.68, 11.84, G(("Seluruh", True), (" lubang ✓", False))),
    (12.94, 14.17, G(("Lubang ", False), ("tengah", True), (" ✓", False))),
]
PANELS = [
    dict(start=14.26, end=16.84, label="paip sinki double", title=("Sangat", "senang."),
         items=[(14.72, "01", G(("Laras ", False), ("tinggi & rendah", True))),
                (15.22, "02", G(("Pusing ", False), ("360 darjah", True))),
                (15.72, "03", G(("Dua ", False), ("cara air keluar", True)))]),
]
CTA = dict(at=16.84, y=1170, kicker="SANGAT MEMUDAHKAN", name=[G(("Paip Sinki", False)), G(("Double", True))],
           desc=G(("Boleh laras. ", False), ("Pusing 360 darjah", True), (".", False)),
           button="Tekan beg kuning", button_at=17.72,
           photo_y=600, photo_right=590, photo_w=430, photo_h=327)   # atas dinding kosong di kiri (orang di kanan)
COVERS = [  # at = masa video ASAL
    dict(at=2.5, y=1180, label="dua kepala", kicker="Sangat memudahkan", name=[G(("Paip Sinki", False)), G(("Double", True))],
         points=[G(("Pusing ", False), ("360 darjah", True))]),
    dict(at=17.0, y=1180, label="dua cara air", kicker="Boleh laras", name=[G(("Paip Sinki", False)), G(("Double", True))],
         points=[G(("Seluruh lubang · ", False), ("lubang tengah", True))]),
]
