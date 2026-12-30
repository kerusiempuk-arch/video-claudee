# Minyak Aroma Terapi Bidara roll-on 10 ml (Drive 149RXbF7i-qUm683nHkj2IFuj3AR1GT7i)
# RAW = raw_b.mp4: styles/style-4/tools/prep_bright.sh raw.mp4 raw_b.mp4 (muka gelap depan dinding cerah)
# ---------- potongan – masa ikut video ASAL
REMOVE = [
    (3.18, 4.62),    # "okay…" + gumam tak jelas
    (13.06, 14.24),  # "okay" + "aa"
    (17.28, 19.10),  # "aa" + bunyi tak jelas sebelum "Cuba"
    (20.44, 20.86),  # "okay" selepas "diri"
    (28.74, 29.39),  # "nah"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25
BRIGHTEN = None      # dah dicerahkan dalam raw_b.mp4
SHADE = True         # baju biru cerah di belakang tajuk & kapsyen
CTA_DARK = True

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.76
HEAD_Y = 1400          # bawah botol (botol turun sampai ~1290)
LABEL_Y = 1310
CAPTION_Y = 1580
PHOTO = dict(at=32.4, crop=(660, 740, 400, 304))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.12, [("Ya", 0.00, False), ("Allah,", 0.34, False), ("bau", 0.66, True)]),
    (2.40, [("Memang", 1.22, False), ("sedap", 1.40, True), ("sekali", 1.84, False)]),
    (3.70, [("Masalah", 2.60, False), ("depresi,", 2.98, False)]),
    (4.96, [("masalah", 3.92, False), ("jiwa", 4.52, False)]),
    (6.52, [("tak", 4.98, False), ("tenteram", 5.60, False), ("tu,", 6.30, False)]),
    (7.76, [("cuba", 6.54, False), ("amalkan", 6.82, True), ("benda ni", 7.28, False)]),
    (8.80, [("Ini", 7.78, False), ("minyak", 8.34, True)]),
    (10.46, [("aroma", 8.80, True), ("terapi", 9.24, True), ("bidara", 9.72, True)]),
    (11.60, [("serabut,", 10.96, False)]),
    (13.40, [("fikiran", 11.78, False), ("selalu", 12.06, False), ("bercelaru tu", 12.44, False)]),
    (14.90, [("Cuba", 13.52, False), ("tenangkan", 13.76, True), ("diri", 14.40, False)]),
    (16.10, [("Pakai", 15.02, False), ("minyak", 15.54, True), ("ni,", 15.82, False)]),
    (17.58, [("dia", 16.16, False), ("membantu", 16.34, False), ("menenangkan", 16.88, True)]),
    (18.40, [("diri", 17.60, False), ("kita", 17.92, False)]),
    (19.56, [("Nak pakai", 18.54, False), ("pun", 18.90, False), ("senang", 19.08, True)]),
    (21.00, [("Dia bentuk", 19.60, False), ("roller", 20.06, True), ("macam ni", 20.36, False)]),
    (22.60, [("Harga memang", 21.06, False), ("sangat", 21.62, False), ("berbaloi", 21.88, True)]),
    (24.40, [("Bau memang", 22.72, False), ("sangat", 23.46, False), ("menenangkan", 23.74, True)]),
]
HOOK = dict(end=2.55, x=40, y=1080, kicker="Minyak aroma terapi", title="bidara.", title_at=0.30,
            sub=[(G(("Bau memang ", False), ("sedap", True), (" sekali.", False)), 1.22)])
LABELS = [
    (3.92, 6.50, "rasa macam ni?"),
    (7.80, 10.46, "aroma terapi"),
    (11.00, 13.40, "rasa macam ni?"),
    (15.02, 18.40, "roll-on"),
    (18.54, 21.00, "cara guna"),
]
HEADLINES = [
    (3.92, 6.50, G(("Jiwa tak ", False), ("tenteram?", True))),
    (7.80, 10.46, G(("Minyak ", False), ("bidara.", True))),
    (11.00, 13.40, G(("Fikiran ", False), ("serabut?", True))),
    (13.60, 14.90, G(("Cuba ", False), ("tenang.", True))),
    (16.34, 18.40, G(("Bantu ", False), ("tenangkan", True), (" diri", False))),
    (18.62, 19.56, G(("Senang ", False), ("pakai", True), (" ✓", True))),
    (19.70, 21.00, G(("Bentuk ", False), ("roller", True), (" ✓", True))),
]
PANELS = [
    dict(start=21.04, end=24.44, label="minyak bidara", title=("Sangat", "berbaloi."),
         items=[(21.62, "01", G(("Bentuk ", False), ("roller", True))), (22.72, "02", G(("Bau ", False), ("sedap", True))),
                (23.40, "03", G(("Bantu ", False), ("tenangkan", True), (" diri", False)))]),
]
CTA = dict(at=24.46, y=1200, kicker="AROMA TERAPI", name=[G(("Minyak", False)), G(("Bidara", True))],
           desc=G(("Bentuk roller. ", False), ("Bau sedap", True), (".", False)),
           button="Tekan beg kuning", button_at=24.72, photo_y=300, photo_right=690)
COVERS = [  # at = masa ASAL
    dict(at=32.4, label="roll-on 10 ml", kicker="Aroma terapi", name=[G(("Minyak", False)), G(("Bidara", True))],
         points=[G(("Bau ", False), ("sedap", True)), G(("Bentuk ", False), ("roller", True))], y=1180),
    dict(at=14.8, label="aroma terapi", kicker="Senang pakai", name=[G(("Minyak", False)), G(("Bidara", True))],
         points=[G(("Bentuk ", False), ("roller", True)), G(("Harga ", False), ("berbaloi", True))], y=1180),
]
