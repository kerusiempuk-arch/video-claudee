# Stand laras (roda) mesin basuh / peti sejuk (Drive 1GIynXFoP_2XaavfPPw-ZzxJeEgHVR8ET) — siap, final dihantar
# Produk serupa pernah diedit (video lain): style-2 stand_peti.py & stand_roller.py, style-3 stand_peti.py
# RAW = raw_m.mp4 (bunyi selepas "beg kuning" disenyapkan):
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,33.80)'" -c:a aac -b:a 192k raw_m.mp4
REMOVE = [
    (0.0, 0.22),     # senyap sebelum "Adjustable"
    (5.92, 6.79),    # "okey, aa" sebelum "Boleh laras"
    (19.98, 28.02),  # "okey, aa" + "Tapak kekal ni…" kali pertama + demo tunduk + "haa" → simpan ambilan kedua
]
SRC_END = 33.95   # stand diangkat (kabur) selepas ini
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.25
PUNCH_Y = 0.25
G = lambda *p: list(p)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.70
# stand di pinggang, dada kosong → tajuk di dada (850); masa stand diangkat ke dada (16.7+) tiada tajuk, pil label + kapsyen sahaja
HEAD_Y = 850
LABEL_Y = 46
CAPTION_Y = 1690
CTA_DARK = True
CAPTION_PILL = True   # lantai & besi cerah di belakang kapsyen
PHOTO = dict(at=11.1, crop=(30, 890, 1040, 840))   # seluruh stand, 4 penjuru nampak
CAPTIONS = [
    (1.45, [("Adjustable", 0.05, True), ("stand,", 0.86, True)]),
    (2.12, [("untuk", 1.50, False), ("nak", 1.72, False), ("letak", 1.90, False)]),
    (3.20, [("mesin", 2.12, True), ("basuh", 2.38, True), ("boleh.", 2.74, False)]),
    (3.86, [("Untuk", 3.32, False), ("nak", 3.44, False), ("letak", 3.60, False)]),
    (5.28, [("peti", 3.86, True), ("sejuk", 4.48, True), ("pun boleh.", 4.74, False)]),
    (6.48, [("Boleh", 5.32, False), ("laras,", 5.66, True)]),
    (7.70, [("kesesuaian", 6.54, False), ("saiz", 7.06, True)]),
    (8.60, [("berdasarkan", 7.76, False), ("barang", 8.16, True)]),
    (9.38, [("yang kita", 8.50, False), ("nak", 8.82, False), ("letak.", 8.98, False)]),
    (10.28, [("Nak", 9.40, False), ("besar", 9.54, True), ("ke,", 9.94, False)]),
    (11.10, [("nak", 10.36, False), ("kecil.", 10.46, True)]),
    (12.24, [("Dia", 11.40, False), ("ada", 11.58, False), ("roda,", 11.74, True)]),
    (13.44, [("empat", 12.32, True), ("penjuru.", 12.56, True)]),
    (14.40, [("Boleh", 13.54, False), ("pusing", 13.78, True)]),
    (16.14, [("360", 14.46, True), ("darjah.", 15.48, False)]),
    (16.70, [("Lepas tu", 16.22, False), ("dia ada", 16.46, False)]),
    (17.82, [("tapak", 16.70, True), ("kekal", 17.02, True), ("dia.", 17.46, False)]),
    (18.80, [("Tapak", 17.88, True), ("kekal", 18.12, True), ("ni", 18.56, False)]),
    (20.30, [("supaya", 18.80, False), ("dia lagi", 19.18, False), ("stabil.", 19.56, True)]),
]
# dinding kosong atas kepala hanya ~2 s pertama (kepala naik lepas tu) → hook tamat awal
HOOK = dict(end=2.05, x=40, y=60, kicker="Mesin basuh & peti sejuk", title="Stand.", title_at=0.1,
            sub=[(G(("Boleh ", False), ("laras", True)), 0.75)])
LABELS = [(16.25, 18.76, "tapak kekal")]
HEADLINES = [
    (2.12, 3.28, [("Mesin basuh", False), (" \u2713", True)]),
    (3.86, 5.26, [("Peti sejuk", False), (" \u2713", True)]),
    (5.36, 7.68, [("Boleh ", False), ("laras.", True)]),
    (9.40, 10.32, [("Nak ", False), ("besar", True), (" \u2713", True)]),
    (10.36, 10.95, [("Nak ", False), ("kecil", True), (" \u2713", True)]),
]
PANELS = [
    dict(start=11.40, end=16.18, label="empat penjuru", title=("Dia ada", "roda."),
         items=[(12.32, "01", "Empat penjuru"), (13.54, "02", "Boleh pusing"), (14.46, "03", "360 darjah")]),
]
CTA = dict(at=20.40, y=1230, kicker="MESIN BASUH & PETI SEJUK", name=[G(("Adjustable", False)), G(("Stand", True))],
           desc=G(("Boleh laras. ", False), ("Roda 360°", True), (".", False)), button="Tekan beg kuning", button_at=21.4)
COVERS = [
    dict(at=19.5, y=1455, label="stand beroda", kicker="Mesin basuh & peti sejuk", name=[G(("Adjustable", False)), G(("Stand", True))], points=[]),
    dict(at=11.1, y=600, label="boleh laras", kicker="Mesin basuh & peti sejuk", name=[G(("Adjustable", False)), G(("Stand", True))], points=[]),
]
