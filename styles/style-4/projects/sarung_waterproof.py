# Sarung Telefon Waterproof (Drive 1XXYyVGc82RF-SiXMYnPqADimlZ9eT903)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.30, 6.76),    # okay
    (10.30, 11.22),  # okay
    (13.40, 17.30),  # "masuk telefon dalam ni" (ulang) + okay
    (21.10, 22.70),  # okay + "lipat" (terpotong)
    (24.40, 27.50),  # okay + "tekan button macam tu" (ulang)
    (29.18, 29.92),  # okey
    (30.28, 30.81),  # jeda
    (34.28, 41.00),  # okey + "selagi plastik, selagi plastik" (tersangkut)
    (54.38, 54.68),  # bunyi pendek
    (44.70, 52.34),  # jeda + "berminat…" (ulang, take pertama)
]
SRC_END = 56.6
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 27.05
HEAD_Y = 800          # kepala di atas frame → tajuk paras dada
LABEL_Y = 46
PHOTO = dict(at=53.0, crop=(30, 580, 660, 500))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.12, [("Sarung", 0.00, False), ("telefon", 0.46, False)]),
    (2.70, [("Tengok", 1.26, False), ("simple", 1.80, True), ("sahaja", 2.20, False)]),
    (4.28, [("Warna", 2.96, False), ("jernih", 3.24, True), ("macam ni", 3.74, False)]),
    (5.06, [("Transparent", 4.38, True)]),
    (6.10, [("Macam mana", 5.14, False), ("nak guna", 5.44, False)]),
    (7.70, [("Aku", 6.18, False), ("masukkan", 6.28, False), ("telefon", 6.80, True), ("dalam ni", 7.22, False)]),
    (8.44, [("Senang", 7.82, True), ("sahaja", 7.96, False)]),
    (9.76, [("Siapa-siapa", 8.54, False), ("pun", 9.02, False), ("boleh buat", 9.12, True)]),
    (10.44, [("Kemudian", 9.90, False)]),
    (12.46, [("dia", 10.80, False), ("bagi", 11.00, False), ("button", 11.30, True), ("macam ni", 11.74, False)]),
    (14.00, [("Tekan", 12.64, False), ("button", 12.92, True), ("macam tu", 13.30, False)]),
    (15.60, [("Nah", 14.22, False), ("ini", 14.42, False), ("bahagian", 14.58, False), ("nak cas", 14.92, True)]),
    (17.20, [("Sini", 16.00, False), ("pun", 16.40, False), ("waterproof", 16.58, True)]),
    (18.42, [("Tapi", 17.36, False), ("kita", 17.54, False), ("boleh buka", 17.80, True)]),
    (19.50, [("dia", 18.46, False), ("ada", 18.52, False), ("lubang", 18.64, True)]),
    (21.36, [("Selagi", 19.64, False), ("plastik", 19.98, False), ("ni", 20.48, False), ("tak koyak", 20.62, True)]),
    (23.00, [("memang", 21.56, False), ("air", 21.84, True), ("tak akan", 22.14, False), ("masuk", 22.48, True)]),
]
HOOK = dict(end=2.80, x=40, y=640, kicker="Sarung telefon", title="Waterproof.", title_at=0.30,
            sub=[(G(("Tengok, ", False), ("simple", True), (" sahaja.", False)), 1.80)])
LABELS = [  # (mula, tamat, teks)
    (2.90, 5.06, "rupa dia"),
    (5.14, 15.90, "cara guna"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.90, 5.06, G(("Warna ", False), ("jernih.", True))),
    (5.14, 7.78, G(("Masuk ", False), ("telefon", True), (" ✓", False))),
    (7.82, 9.80, G(("Senang ", False), ("sahaja.", True))),
    (9.90, 14.10, G(("Tekan ", False), ("button", True), (" ✓", False))),
    (14.22, 15.90, G(("Boleh ", False), ("cas", True), (" ✓", False))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=16.00, end=23.10, label="sarung ni", title=("Kalis", "air."),
         items=[(16.58, "01", G(("Sini pun ", False), ("waterproof", True))),
                (17.80, "02", G(("Boleh ", False), ("buka", True), (" · ada lubang", False))),
                (21.84, "03", G(("Air ", False), ("tak masuk", True)))]),
]
CTA = dict(at=23.40, y=1150, kicker="KALIS AIR", name=[G(("Sarung Telefon", False)), G(("Waterproof", True))],
           desc=G(("Jernih. ", False), ("Senang guna", True), (" · air tak masuk.", False)),
           button="Tekan beg kuning", button_at=24.40)
COVERS = [  # at = masa ASAL
    dict(at=53.0, label="kalis air", kicker="Jernih · transparent", name=[G(("Sarung Telefon", False)), G(("Waterproof", True))],
         points=[G(("Senang ", False), ("guna", True)), G(("Air ", False), ("tak masuk", True))]),
    dict(at=12.0, label="cara guna", kicker="Senang sahaja", name=[G(("Sarung Telefon", False)), G(("Waterproof", True))],
         points=[G(("Masuk telefon · ", False), ("tekan button", True))]),
]
