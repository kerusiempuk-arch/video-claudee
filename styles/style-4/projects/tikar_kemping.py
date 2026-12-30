# Tikar kemping / berkelah waterproof, dua warna (Drive 1aA1jn-pv1AfAyA7Ut1LOFB9Hz95Zg6ru)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.34),
    (1.50, 2.06),    # "aa" sebelum "belah kat tanah"
    (6.95, 7.48),    # jeda + bunyi pendek selepas "waterproof"
    (18.88, 19.19),  # "aa" sebelum "dia saiz besar"
    (20.08, 20.68),  # "haa" sebelum "ini"
    (25.98, 27.03),  # "okay" + + "aa" sebelum "hujan"
    (27.70, 28.38),  # bunyi kain selepas "hujan"
    (33.02, 33.80),  # bunyi "haa" selepas "pelekat dia"
    (38.38, 38.92),  # "okay" sebelum "harga"
]
PAD = 0.12
MIN_SILENCE = 0.36
SRC_END = 42.94
TAIL = 0.45
PUNCH_Y = 0.12
G = lambda *p: list(p)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 36.48
# kepala kadang di bucu atas, dada sempit → tajuk + hook atas kain tikar (bawah beg kuning), bukan atas kepala
HEAD_Y = 1290
LABEL_Y = 1170
CAPTION_Y = 1510
SHADE = True         # kain hijau pucat → bayang gelap di belakang tajuk & kapsyen
BRIGHTEN = dict(shadows=0.30, blacks=0.08)   # YAVG 111, muka gelap
CTA_DARK = True
PHOTO = dict(at=37.0, crop=(0, 500, 1080, 820))   # tikar hijau terbuka + beg kuning berlipat
CAPTIONS = [
    (1.36, [("Tikar", 0.00, True), ("kemping,", 0.46, True)]),
    (2.84, [("belah", 1.40, False), ("kat", 1.80, False), ("tanah", 1.98, False), ("basah", 2.38, True)]),
    (3.60, [("ke", 2.84, False), ("apa", 2.96, False), ("semua,", 3.04, False)]),
    (4.42, [("tempat", 3.64, False), ("kita", 3.78, False), ("duduk", 4.08, False)]),
    (5.06, [("tak", 4.42, True), ("basah.", 4.56, True)]),
    (6.10, [("Dia", 5.10, False), ("waterproof.", 5.36, True)]),
    (7.16, [("Nak", 6.28, False), ("kemping", 6.46, True)]),
    (8.45, [("kat", 7.16, False), ("tepi", 7.36, False), ("sungai,", 7.58, True)]),
    (10.10, [("tempat", 8.58, False), ("berkelah", 8.80, True), ("mana-mana,", 9.36, False)]),
    (11.25, [("tepi", 10.20, False), ("pantai,", 10.38, True)]),
    (12.95, [("ataupun", 11.30, False), ("taman", 11.58, False), ("rekreasi", 11.92, True), ("ke,", 12.58, False)]),
    (14.44, [("dekat-dekat", 13.04, False), ("bersama", 13.56, False), ("keluarga", 13.96, True)]),
    (15.48, [("sambil", 14.44, False), ("makan-makan", 14.70, True)]),
    (16.60, [("sangat", 15.48, False), ("sesuai.", 16.00, True)]),
    (17.60, [("Dia", 16.64, False), ("saiz", 16.82, False), ("besar.", 17.00, True)]),
    # 17.64–18.06 sebutan tak jelas ("ini dah ni") → tiada kapsyen
    (19.08, [("Aku", 18.24, False), ("belum", 18.36, False), ("buka", 18.52, True), ("lagi", 18.84, False)]),
    (20.10, [("lipatan", 19.08, True), ("ni.", 19.64, False)]),
    (21.46, [("Jadinya,", 20.28, False), ("saiz", 21.02, False), ("dia", 21.16, False)]),
    (22.78, [("sekali", 21.46, True), ("ganda", 21.82, True), ("daripada", 22.20, False), ("ni.", 22.56, False)]),
    (24.48, [("Hujan,", 22.84, True), ("dia", 23.32, False), ("tak", 23.72, True), ("basah.", 23.90, True)]),
    (25.25, [("Nak", 24.56, False), ("simpan,", 24.70, True)]),
    (26.60, [("nak", 25.30, False), ("kemas", 25.36, True), ("pun", 25.68, False), ("senang", 25.92, True)]),
    (28.05, [("sebab", 26.60, False), ("dia", 27.02, False), ("ada", 27.20, False), ("pelekat", 27.34, True), ("dia.", 27.82, False)]),
    (29.10, [("Aku", 28.12, False), ("tengok", 28.46, False), ("sekali", 28.84, False)]),
    (30.50, [("aku", 29.10, False), ("dapat", 29.36, False), ("dua", 29.76, True), ("terus,", 30.02, False)]),
    # senarai warna → tajuk sahaja
]
HOOK = dict(end=5.05, x=40, y=900, kicker="Untuk kemping & berkelah", title="Tikar.", title_at=0.1,
            sub=[(G(("Tanah ", False), ("basah,", True)), 1.98), (G(("duduk ", False), ("tak basah.", True)), 4.08)])
LABELS = [
    (7.16, 15.40, "sesuai untuk"),
    (30.60, 32.60, "dua warna"),
]
HEADLINES = [
    (5.10, 6.20, G(("Waterproof.", True))),
    (7.36, 8.50, G(("Tepi ", False), ("sungai", True), (" ✓", True))),
    (8.72, 10.10, G(("Berkelah", True), (" ✓", True))),
    (10.20, 11.25, G(("Tepi ", False), ("pantai", True), (" ✓", True))),
    (11.50, 12.95, G(("Taman ", False), ("rekreasi", True), (" ✓", True))),
    (13.50, 14.60, G(("Satu ", False), ("keluarga", True), (" ✓", True))),
    (14.66, 15.44, G(("Makan-makan", True), (" ✓", True))),
    (15.48, 16.58, G(("Sangat ", False), ("sesuai.", True))),
    (16.64, 18.10, G(("Saiz ", False), ("besar.", True))),
    (18.36, 20.10, G(("Belum ", False), ("buka", True), (" habis", False))),
    (21.40, 22.76, G(("Sekali ", False), ("ganda.", True))),
    (29.30, 30.50, G(("Dapat ", False), ("dua", True), (" terus", False))),
    (30.64, 31.55, G(("Warna ", False), ("hijau", True), (" ✓", True))),
    (31.60, 32.62, G(("Warna ", False), ("kuning", True), (" ✓", True))),
]
PANELS = [
    dict(start=22.80, end=28.08, label="kelebihan", title=("Senang", "kemas."),
         items=[(22.90, "01", G(("Hujan ", False), ("tak basah", True))),
                (24.70, "02", G(("Senang ", False), ("simpan", True))),
                (27.20, "03", G(("Ada ", False), ("pelekat", True)))]),
]
SFX_QUIET = [(15.40, 15.60)]
CTA = dict(at=32.72, y=1150, kicker="HARGA BERBALOI", name=[G(("Tikar", False)), G(("Kemping", True))],
           desc=G(("Waterproof. ", False), ("Ada dua warna", True), (".", False)),
           button="Tekan beg kuning", button_at=34.15)
COVERS = [  # masa ASAL
    dict(at=37.0, label="dua warna", kicker="Waterproof", name=[G(("Tikar", False)), G(("Kemping", True))],
         points=[G(("Tanah basah, ", False), ("duduk tak basah", True)), G(("Senang ", False), ("kemas", True))]),
    dict(at=9.0, label="waterproof", kicker="Untuk berkelah", name=[G(("Tikar", False)), G(("Kemping", True))],
         points=[G(("Saiz ", False), ("besar", True))]),
]
