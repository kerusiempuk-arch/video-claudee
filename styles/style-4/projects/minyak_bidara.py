# Minyak Aroma Terapi Bidara roll-on 10 ml (Drive 149RXbF7i-qUm683nHkj2IFuj3AR1GT7i)
# RAW = raw_b.mp4: styles/style-4/tools/prep_bright.sh raw.mp4 raw_b.mp4 (muka gelap depan dinding cerah)
# ---------- potongan – masa ikut video ASAL
REMOVE = [
    (3.18, 6.28),    # "okay…" + gumam + "Masalah depresi" (dakwaan kesihatan – owner setuju buang)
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
END = 25.44
HEAD_Y = 1400          # bawah botol (botol turun sampai ~1290)
LABEL_Y = 1310
CAPTION_Y = 1580
PHOTO = dict(at=32.4, crop=(660, 740, 400, 304))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.12, [("Ya", 0.00, False), ("Allah,", 0.34, False), ("bau", 0.66, True)]),
    (2.40, [("Memang", 1.22, False), ("sedap", 1.40, True), ("sekali", 1.84, False)]),
    (3.64, [("masalah", 2.60, False), ("jiwa", 3.20, False)]),
    (5.20, [("tak", 3.66, False), ("tenteram", 4.28, False), ("tu,", 4.98, False)]),
    (6.44, [("cuba", 5.22, False), ("amalkan", 5.50, True), ("benda ni", 5.96, False)]),
    (7.48, [("Ini", 6.46, False), ("minyak", 7.02, True)]),
    (9.14, [("aroma", 7.48, True), ("terapi", 7.92, True), ("bidara", 8.40, True)]),
    (10.28, [("serabut,", 9.64, False)]),
    (12.08, [("fikiran", 10.46, False), ("selalu", 10.74, False), ("bercelaru tu", 11.12, False)]),
    (13.58, [("Cuba", 12.20, False), ("tenangkan", 12.44, True), ("diri", 13.08, False)]),
    (14.78, [("Pakai", 13.70, False), ("minyak", 14.22, True), ("ni,", 14.50, False)]),
    (16.26, [("dia", 14.84, False), ("membantu", 15.02, False), ("menenangkan", 15.56, True)]),
    (17.08, [("diri", 16.28, False), ("kita", 16.60, False)]),
    (18.24, [("Nak pakai", 17.22, False), ("pun", 17.58, False), ("senang", 17.76, True)]),
    (19.68, [("Dia bentuk", 18.28, False), ("roller", 18.74, True), ("macam ni", 19.04, False)]),
    (21.28, [("Harga memang", 19.74, False), ("sangat", 20.30, False), ("berbaloi", 20.56, True)]),
    (23.08, [("Bau memang", 21.40, False), ("sangat", 22.14, False), ("menenangkan", 22.42, True)]),
]
HOOK = dict(end=2.55, x=40, y=1080, kicker="Minyak aroma terapi", title="bidara.", title_at=0.30,
            sub=[(G(("Bau memang ", False), ("sedap", True), (" sekali.", False)), 1.22)])
LABELS = [
    (2.60, 5.18, "rasa macam ni?"),
    (6.48, 9.14, "aroma terapi"),
    (9.68, 12.08, "rasa macam ni?"),
    (13.70, 17.08, "roll-on"),
    (17.22, 19.68, "cara guna"),
]
HEADLINES = [
    (2.60, 5.18, G(("Jiwa tak ", False), ("tenteram?", True))),
    (6.48, 9.14, G(("Minyak ", False), ("bidara.", True))),
    (9.68, 12.08, G(("Fikiran ", False), ("serabut?", True))),
    (12.28, 13.58, G(("Cuba ", False), ("tenang.", True))),
    (15.02, 17.08, G(("Bantu ", False), ("tenangkan", True), (" diri", False))),
    (17.30, 18.24, G(("Senang ", False), ("pakai", True), (" ✓", True))),
    (18.38, 19.68, G(("Bentuk ", False), ("roller", True), (" ✓", True))),
]
PANELS = [
    dict(start=19.72, end=23.12, label="minyak bidara", title=("Sangat", "berbaloi."),
         items=[(20.30, "01", G(("Bentuk ", False), ("roller", True))), (21.40, "02", G(("Bau ", False), ("sedap", True))),
                (22.08, "03", G(("Bantu ", False), ("tenangkan", True), (" diri", False)))]),
]
CTA = dict(at=23.14, y=1200, kicker="AROMA TERAPI", name=[G(("Minyak", False)), G(("Bidara", True))],
           desc=G(("Bentuk roller. ", False), ("Bau sedap", True), (".", False)),
           button="Tekan beg kuning", button_at=23.40, photo_y=300, photo_right=690)
COVERS = [  # at = masa ASAL
    dict(at=32.4, label="roll-on 10 ml", kicker="Aroma terapi", name=[G(("Minyak", False)), G(("Bidara", True))],
         points=[G(("Bau ", False), ("sedap", True)), G(("Bentuk ", False), ("roller", True))], y=1180),
    dict(at=14.8, label="aroma terapi", kicker="Senang pakai", name=[G(("Minyak", False)), G(("Bidara", True))],
         points=[G(("Bentuk ", False), ("roller", True)), G(("Harga ", False), ("berbaloi", True))], y=1180),
]
