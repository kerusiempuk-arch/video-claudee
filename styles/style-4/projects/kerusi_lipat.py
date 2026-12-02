# Kerusi lipat serba guna (Drive 1b-uDHYuqG727P2f0F3GP9e3irjQ1j2kg)
REMOVE = [
    (6.16, 7.22),    # "dia ada stack dia" (permulaan palsu; simpan "Dia ada 4 stack…")
    (10.40, 11.30),  # "okay"
    (18.38, 18.86),  # "okay"
    (19.80, 20.42),  # "okay"
    (22.90, 23.40),  # "dia pun," gagap sebelum "dia pun ringan"
    (25.10, 34.50),  # "okay" + CTA ambil pertama / "fokuslah…" / "tapi apa-apa pun" (simpan ambil akhir)
]
SRC_END = 39.4
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 25.06
HEAD_Y = 165
LABEL_Y = 46
PHOTO = dict(at=36.0, crop=(100, 640, 980, 740))   # kerusi penuh (kad panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.80, [("Nak", 0.00, False), ("buka", 0.22, True)]),
    (2.15, [("tarik", 0.92, True), ("macam", 1.26, False), ("ni", 1.54, False), ("sahaja", 1.66, False)]),
    (2.85, [("Nak", 2.24, False), ("tutup", 2.30, True)]),
    (4.55, [("kita", 3.04, False), ("lipat", 3.28, True), ("macam", 3.60, False), ("ni", 3.86, False), ("sahaja", 4.02, False)]),
    (5.95, [("Bahagian", 5.04, False), ("kaki", 5.22, True), ("ni", 5.58, False)]),
    (6.80, [("dia", 5.92, False), ("ada", 6.10, False), ("empat", 6.28, True)]),
    (7.66, [("stack", 6.64, True), ("untuk", 6.80, False), ("level", 7.16, False)]),
    (8.80, [("ketinggian", 7.66, True), ("dia", 8.40, False)]),
    (10.10, [("Kerusi", 8.96, False), ("ni", 9.20, False), ("ada", 9.44, False), ("span", 9.80, True)]),
    (11.05, [("Semua", 10.44, False), ("span", 10.66, True)]),
    (11.80, [("Bahagian", 11.10, False), ("kepala", 11.30, True)]),
    (13.00, [("bahagian", 11.90, False), ("belakang", 12.10, True)]),
    (14.30, [("bahagian", 13.26, False), ("tempat", 13.42, True), ("duduk", 13.64, True)]),
    (15.25, [("bahagian", 14.48, False), ("tepi", 14.68, True)]),
    (16.20, [("Sangat", 15.36, False), ("selesa", 15.66, True)]),
    (17.00, [("Nah", 16.30, False), ("untuk", 16.52, False), ("nak", 16.62, False), ("pergi", 16.84, False)]),
    (18.60, [("mancing", 17.02, True), ("pun", 17.56, False), ("senang", 17.82, True)]),
    (20.40, [("Dia", 18.74, False), ("pun", 18.92, False), ("ringan", 19.20, True), ("sahaja", 19.70, False)]),
]
HOOK = dict(end=4.60, x=40, y=110, kicker="Kerusi lipat serba guna", title="Lipat.", title_at=0.30,
            sub=[(G(("Buka: ", False), ("tarik", True), (",", False)), 0.92),
                 (G(("tutup: ", False), ("lipat", True), (".", False)), 3.28)])
LABELS = [  # (mula, tamat, teks)
    (4.92, 8.80, "bahagian kaki"),
    (8.96, 10.40, "kerusi ni"),
    (15.36, 20.40, "kerusi ni"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (6.28, 8.80, G(("4 level ", True), ("tinggi", False))),
    (9.44, 10.40, G(("Ada ", False), ("span.", True))),
    (15.36, 16.25, G(("Sangat ", False), ("selesa.", True))),
    (16.84, 18.65, G(("Pergi ", False), ("mancing", True), (" ✓", False))),
    (19.20, 20.45, G(("Ringan", True), (" ✓", False))),
]
PANELS = [
    dict(start=10.44, end=15.30, label="semua ada span", title=("Semua", "span"),
         items=[(11.30, "01", "Bahagian kepala"), (12.10, "02", "Bahagian belakang"),
                (13.42, "03", G(("Tempat duduk ", False), ("& tepi", True)))]),
]
CTA = dict(at=20.52, y=1150, kicker="SERBA GUNA", name=[G(("Kerusi", False)), G(("Lipat", True))],
           desc=G(("4 level tinggi. ", False), ("Ada span", True), (" · ringan.", False)),
           button="Tekan beg kuning", button_at=21.20)
COVERS = [  # at = masa video ASAL
    dict(at=36.0, label="serba guna", kicker="Ada span · ringan", name=[G(("Kerusi", False)), G(("Lipat", True))],
         points=[G(("4 level ", True), ("ketinggian", False))]),
    dict(at=15.0, label="kerusi ni", kicker="Sangat selesa", name=[G(("Kerusi", False)), G(("Lipat", True))],
         points=[G(("Span di ", False), ("semua bahagian", True)), G(("Pergi ", False), ("mancing", True), (" pun senang", False))]),
]
