# Fail daun A4 berbutang (Drive 1ugJorpvRMn96ebYEcnXnpuySiFsO3z23) — produk sama pernah diedit di Style 4 (fail_butang.py, video lain)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 2.58),    # ayat pembuka tak jelas ("yang nak … ni juta ni")
    (9.45, 9.92),    # "okey"
    (23.00, 23.42),  # bunyi pendek antara "plastik saja" dan "ada butang"
    (25.98, 26.16),  # bunyi pendek sebelum "Barang"
    (30.90, 34.87),  # cubaan CTA pertama "Berminat dengan fai… daun" (tergantung)
]
SRC_END = 38.95
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 27.68
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None   # YAVG 132 – dah cukup cerah (dicerahkan jadi pudar)
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.30, W_(("Fail", 0.00, False), ("daun", 0.50, True))),
    (2.56, W_(("Siap", 1.40, False), ("ada", 1.62, False), ("butang", 1.74, True))),
    (3.70, W_(("Ada", 2.66, False), ("label", 2.84, True), ("dia", 3.26, False))),
    (4.60, W_(("Senang", 3.90, True), ("kita", 4.16, False), ("nak", 4.40, False))),
    (5.40, W_(("tanda", 4.60, True), ("isi", 5.02, False))),
    (6.30, W_(("dalam", 5.40, False), ("apa", 5.72, False), ("dia", 5.90, False))),
    (7.00, W_(("Bagi", 6.36, False), ("ke", 6.36, False), ("anak-anak", 6.52, False))),
    (8.08, W_(("untuk", 7.00, False), ("sekolah", 7.30, True))),
    (9.50, W_(("Letak", 8.12, False), ("buku", 8.38, True), ("nota", 8.64, True))),
    (11.10, W_(("letak", 9.58, False), ("kertas", 9.88, True), ("nota", 10.14, True))),
    (11.90, W_(("ataupun", 11.18, False), ("bagi", 11.52, False))),
    (12.60, W_(("untuk", 11.90, False), ("nak", 12.10, False), ("pergi", 12.32, False))),
    (13.22, W_(("tuisyen", 12.60, True), ("ke", 13.00, False))),
    (14.40, W_(("kelas", 13.26, False), ("tambahan", 13.40, True), ("ke", 13.98, False))),
    (15.50, W_(("Sangat", 14.48, False), ("sesuai", 14.76, True))),
    (16.36, W_(("Hujan", 15.58, False), ("dia", 16.08, False), ("tak", 16.22, True))),
    (16.90, W_(("basah", 16.36, True))),
    (18.20, W_(("Dia", 16.92, False), ("plastik", 17.10, True), ("saja", 17.58, False))),
    (19.80, W_(("Ada", 18.30, False), ("butang", 18.48, True), ("macam ni", 18.84, False))),
    (20.52, W_(("Barang", 19.86, False))),
    (21.34, W_(("dokumen", 20.52, True), ("yang", 21.04, False))),
    (22.30, W_(("letak", 21.34, False), ("kat", 21.70, False), ("dalam", 21.86, False))),
    (23.14, W_(("Dia", 22.32, False), ("lebih", 22.44, False), ("selamat", 22.68, True))),
    (24.36, W_(("Dia", 23.16, False), ("tak jatuh", 23.34, True))),
    (25.00, W_(("Berminat", 24.42, False), ("dengan", 24.68, False))),
    (26.00, W_(("fail", 25.00, True), ("daun", 25.52, True))),
    (26.80, W_(("waterproof", 26.00, True), ("ni", 26.50, False))),
    (27.68, W_(("dapatkan", 26.84, False), ("di beg", 27.18, True), ("kuning", 27.42, True))),
]
HOOK = dict(end=3.70, y=100, kicker="fail", title="daun",
            options=[("Ada butang", "01"), ("Ada label", "02")], select_at=[1.74, 2.84])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.70, 6.30, "kelebihan", "1 / 3", "senang tanda isi"),
    (6.30, 15.50, "kelebihan", "2 / 3", "sangat sesuai"),
    (15.50, 24.36, "kelebihan", "3 / 3", "tak basah"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.60, 6.25, "tanda isi ✓", 50, 250, 2.0),
    (7.30, 15.45, "sekolah ✓", 720, 260, 2.0),
    (9.88, 15.45, "buku nota ✓", 690, 340, -1.5),
    (12.60, 15.45, "tuisyen ✓", 740, 420, 1.5),
    (16.22, 19.80, "tak basah ✓", 700, 260, 2.0),
    (18.48, 19.80, "ada butang ✓", 680, 340, -1.5),
    (22.68, 24.36, "lebih selamat ✓", 620, 260, 2.0),
    (23.34, 24.36, "tak jatuh ✓", 700, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []   # "selamat." di y≈340 tutup mata (muka tinggi)
COVERS = [  # at = masa video ASAL
    dict(at=37.6, name="Fail Daun A4", points=["Ada butang", "Ada label", "Tak basah"], text_up=-720, lines=["Fail Daun A4"]),
    dict(at=17.0, name="Fail Daun A4", points=["Sekolah", "Buku nota", "Tuisyen"], text_up=-720, lines=["Fail Daun A4"]),
]
CTA = dict(title="selamat", title_at=24.42, title_y=840, card_at=24.70, card_y=1460,
           card_label="Fail Daun", name="Fail Daun A4", tags="ada butang · ada label · kalis air",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
