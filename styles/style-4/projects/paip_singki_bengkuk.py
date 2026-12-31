# Paip Singki boleh bengkuk (Drive 13Ux_hz0RLol37SQK6Igrwe8rL6oWB1pZ)
# RAW untuk build.py + cover.py = raw_b.mp4 (30 fps; 0–6.6 s lebih gelap → lengkung lebih kuat):
#   ffmpeg -i raw.mp4 -vf "fps=30,curves=enable='lt(t,6.6)':all='0/0 0.1/0.19 0.3/0.46 0.6/0.75 1/1',curves=enable='gte(t,6.6)':all='0/0 0.1/0.16 0.3/0.40 0.6/0.67 1/1',eq=saturation=1.12" \
#     -c:v libx264 -preset veryfast -crf 14 -g 15 -pix_fmt yuv420p -c:a copy raw_b.mp4
REMOVE = [
    (0.00, 0.40),    # "haa"
    (6.34, 6.71),    # "haa" bersambung terus dengan "ini" (spektrogram)
    (8.38, 10.00),   # "singki" ulang + "okey" + "haa" sebelum "ni" (simpan "paip singki" pertama)
    (14.02, 14.385), # "(o)key" sebelum "desain" (letusan k 14.25)
]
MIN_SILENCE = 0.36
PAD = 0.12
TAIL = 0.42
PUNCH_Y = 0.25
BRIGHTEN = None

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 16.03
HEAD_Y = 165          # tajuk hanya pada shot tanpa muka (0–5 s, 11.3–12.4 s)
LABEL_Y = 1010        # pil di dada (5.7–7.2 s: paip di pinggang, muka di atas)
CAPTION_Y = 1690
PHOTO = dict(at=7.60, crop=(200, 1125, 880, 670))   # paip penuh depan baju
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.88, [("Pusing", 0.08, True)]),
    (2.14, [("atas,", 0.98, False), ("depan,", 1.68, False)]),
    (3.00, [("belakang,", 2.18, False)]),
    (4.10, [("kiri,", 3.04, False), ("kanan,", 3.40, False)]),
    # "nak bengkuk pun boleh" → tajuk sahaja (kapsyen jatuh atas paip close-up)
    # "ini tengok, paip singki" → pil label sahaja (kapsyen jatuh atas badan paip)
    (8.60, [("Ini", 7.36, False), ("kita", 7.62, False), ("pusing", 7.86, True), ("saja.", 8.22, False)]),
    (9.70, [("Nak", 8.66, False), ("keluar", 8.86, False), ("lubang", 9.10, False), ("tengah", 9.36, True)]),
    (10.28, [("ataupun", 9.70, False), ("nak", 10.06, False)]),
    (11.28, [("keseluruhan", 10.30, True), ("lubang.", 10.82, False)]),
    (12.52, [("Desain", 11.34, False), ("pun", 11.66, False), ("sangat", 11.80, False), ("menarik.", 12.04, True)]),
]
HOOK = dict(end=2.96, x=40, y=1180, kicker="Paip singki", title="Pusing.", title_at=0.12,
            sub=[(G(("Atas", True), (" ·", False)), 0.98), (G(("depan", True), (" ·", False)), 1.68), (G(("belakang", True)), 2.18)])
LABELS = [(5.68, 7.26, "paip singki")]
HEADLINES = [
    (3.02, 4.12, G(("Kiri, ", False), ("kanan", True), (" ✓", False))),
    (4.18, 5.02, G(("Boleh ", False), ("bengkuk", True), (" ✓", False))),
    (11.36, 12.30, G(("Desain ", False), ("menarik", True))),
]
PANELS = [
    dict(start=7.30, end=11.31, label="cara guna", title=("Pusing", "saja."),
         items=[(9.10, "01", G(("Lubang ", False), ("tengah", True))), (10.30, "02", G(("Keseluruhan", True), (" lubang", False)))]),
]
CTA = dict(at=12.55, y=1325, kicker="BOLEH BENGKUK", name=[G(("Paip", False)), G(("Singki", True))],
           desc=G(("Pusing ke mana pun ", False), ("boleh", True), (".", False)),
           button="Tekan beg kuning", button_at=13.20, photo_y=790)
COVERS = [  # at = masa ASAL (raw_b.mp4)
    dict(at=7.60, y=700, label="paip singki", kicker="Boleh bengkuk", name=[G(("Paip", False)), G(("Singki", True))], points=[]),
    dict(at=18.50, y=1330, label="desain menarik", kicker="Pusing saja", name=[G(("Paip", False)), G(("Singki", True))],
         points=[G(("Boleh ", False), ("bengkuk", True))]),
]
