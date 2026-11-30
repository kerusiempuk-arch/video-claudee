# Tai Chi Wellness Patch (Drive 1zVIrYmFimML8zIiuucQC9XtS13X96Xy2) — Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.85, 3.30),    # "ah" sebelum "masalah"
    (6.98, 7.45),    # "haa" sebelum "senang saja"
    (16.76, 16.97),  # "okey" pendek sebelum "bangun"
    (20.62, 22.03),  # ayat terputus "badan akan terasa sek…" – simpan "badan akan rasa lebih ringan"
]
SRC_END = 30.8
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.86
CAPTION_Y = 900       # duduk, muka rendah dalam frame
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.80, W_(("Tai", 0.00, False), ("Chi", 0.40, False))),
    (1.90, W_(("Wellness", 0.80, True), ("Patch", 1.28, True))),
    (3.30, W_(("Masalah", 1.92, False), ("sakit", 2.24, False), ("pinggang", 2.62, True))),
    (4.28, W_(("lenguh-lenguh", 3.36, False), ("urat", 3.80, True))),
    (5.22, W_(("sakit", 4.30, False), ("otot", 4.48, True))),
    (6.20, W_(("Senang", 5.24, True), ("saja", 5.72, False))),
    (7.22, W_(("Tak payah", 6.22, False), ("nak", 6.60, False), ("makan", 6.74, True))),
    (8.32, W_(("tak payah", 7.24, False), ("nak", 7.50, False), ("telan", 7.68, True))),
    (9.10, W_(("Ini", 8.34, False), ("patch", 8.82, False), ("ni", 8.92, False))),
    (10.18, W_(("kita", 9.12, False), ("buka", 9.76, True))),
    (10.90, W_(("dia punya", 10.20, False), ("pelekat", 10.58, True))),
    (11.96, W_(("kita", 10.92, False), ("tampal", 11.22, True), ("saja", 11.68, False))),
    (12.66, W_(("kat", 11.98, False), ("belakang", 12.14, True))),
    (14.00, W_(("sebelum", 12.68, False), ("tidur", 13.06, True), ("malam", 13.38, False))),
    (15.10, W_(("Bangun", 14.02, False), ("pagi", 14.30, False), ("esok", 14.52, True))),
    (16.54, W_(("tengok", 15.14, False), ("perubahan", 15.46, True), ("dia", 16.00, False))),
    (17.88, W_(("Memang", 16.56, False), ("badan", 16.95, False))),
    (18.52, W_(("akan", 17.90, False), ("rasa", 18.24, False))),
    (19.50, W_(("lebih", 18.54, False), ("ringan", 18.90, True))),
    (20.18, W_(("lebih", 19.52, False), ("ceria", 19.70, True))),
    (21.00, W_(("lebih", 20.20, False), ("sihat", 20.38, True))),
    (21.74, W_(("Berminat", 21.06, False), ("dengan", 21.46, False))),
    (23.82, W_(("Tai Chi", 21.76, False), ("Wellness", 22.64, True), ("Patch", 23.16, True))),
    (24.24, W_(("Dapatkan", 23.84, False), ("di", 24.18, False))),
    (24.86, W_(("beg", 24.26, True), ("kuning", 24.40, True))),
]
HOOK = dict(end=5.2, y=100, kicker="tai chi wellness", title="patch",
            options=[("Sakit pinggang", "01"), ("Lenguh-lenguh urat", "02"), ("Sakit otot", "03")],
            select_at=[2.24, 3.36, 4.30])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (5.24, 8.32, "kelebihan", "1 / 3", "senang, tak payah makan"),
    (8.34, 14.00, "kelebihan", "2 / 3", "tampal sebelum tidur"),
    (14.02, 21.00, "kelebihan", "3 / 3", "badan rasa lebih ringan"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.74, 8.2, "tak payah makan ✓", 50, 260, 2.0),
    (7.68, 8.2, "tak payah telan ✓", 80, 340, -1.5),
    (9.76, 13.9, "buka pelekat", 50, 260, 2.0),
    (11.22, 13.9, "tampal kat belakang", 80, 340, -1.5),
    (13.06, 13.9, "sebelum tidur", 110, 420, 1.5),
    (18.90, 20.9, "lebih ringan ✓", 50, 260, 2.0),
    (19.70, 20.9, "lebih ceria ✓", 80, 340, -1.5),
    (20.38, 20.9, "lebih sihat ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(15.46, 16.50, "perubahan", True)]
COVERS = [  # at = masa video ASAL
    dict(at=28.4, name="Tai Chi Wellness Patch", lines=["Tai Chi", "Wellness Patch"], points=["tampal saja", "sebelum tidur", "badan rasa ringan"]),
    dict(at=13.0, name="Tai Chi Wellness Patch", lines=["Tai Chi", "Wellness Patch"], points=["tak payah makan", "tak payah telan", "lebih sihat"]),
]
CTA = dict(title="sihat", title_at=21.06, title_y=230, card_at=21.2, card_y=1460,
           card_label="Tai Chi Wellness Patch", name="Tai Chi Wellness Patch", tags="tampal saja · sebelum tidur · badan ringan",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
