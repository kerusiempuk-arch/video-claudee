# Display pad motor / alas motor (Drive 1qGXQ_Dna4uV7K3UBhTfWhKIAPs_TBK3c)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.18, 6.36),    # "okay" sebelum "sangat cantik"
    (9.10, 9.60),    # "okay"
    (15.15, 16.30),  # "nah / okay" sebelum "dia span"
    (26.05, 27.85),  # cubaan pertama "berminat dengan," (tak habis)
]
SRC_END = 31.38
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.32
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}   # bilik dinding kuning (sama macam magnetic_frame)
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.90, W_(("Pad", 0.00, False), ("display", 0.54, True))),
    (1.78, W_(("untuk", 0.90, False), ("motor", 1.24, True))),
    (2.54, W_(("ataupun", 1.78, False))),
    (3.22, W_(("alas", 2.54, True), ("motor", 2.86, True))),
    (4.62, W_(("Kita", 3.22, False), ("letak", 3.46, False), ("ke bawah", 3.84, True))),
    (5.34, W_(("kita", 4.70, False), ("letak", 4.74, False), ("motor", 5.02, False))),
    (6.22, W_(("ke", 5.34, False), ("atas", 5.66, True), ("ni", 5.90, False))),
    (7.40, W_(("Sangat", 6.26, False), ("cantik", 6.52, True))),
    (8.08, W_(("Yang", 7.44, False), ("mana", 7.60, False), ("yang", 7.88, False))),
    (9.00, W_(("sayang", 8.08, False), ("motor", 8.34, True))),
    (9.82, W_(("yang", 9.08, False), ("bawa", 9.26, False), ("keluar", 9.42, False))),
    (11.30, W_(("jarang-jarang", 9.82, True), ("tu", 10.62, False))),
    (12.26, W_(("letak", 11.40, False), ("benda", 11.62, False), ("ni", 11.76, False))),
    (12.80, W_(("sangat", 11.96, False), ("cantik", 12.26, True))),
    (13.56, W_(("sangat", 12.80, False), ("menarik", 12.96, True))),
    (14.60, W_(("Dia", 13.60, False), ("span", 13.92, True))),
    (15.30, W_(("dia", 14.64, False), ("tebal", 14.80, True))),
    (16.06, W_(("Bawah", 15.32, False), ("dia", 15.70, False))),
    (16.86, W_(("tak", 16.06, True), ("licin", 16.26, True))),
    (17.50, W_(("dia", 16.88, False), ("bergerigi", 17.00, True))),
    (18.26, W_(("Jadinya", 17.50, False), ("letak", 17.88, False))),
    (19.00, W_(("atas", 18.26, False), ("simen", 18.48, True), ("ke", 18.92, False))),
    (19.68, W_(("apa", 19.00, False), ("semua", 19.10, False))),
    (20.14, W_(("dia", 19.70, False), ("macam", 19.86, False))),
    (21.20, W_(("melekat", 20.14, True), ("macam", 20.64, False), ("tu", 20.90, False))),
    (21.88, W_(("Berminat", 21.26, False), ("dengan", 21.54, False))),
    (22.94, W_(("display", 21.88, True), ("pad", 22.40, True), ("untuk", 22.64, False))),
    (23.56, W_(("motor", 22.94, True), ("ni", 23.30, False))),
    (24.32, W_(("dapatkan", 23.58, False), ("di beg", 23.86, True), ("kuning", 24.00, True))),
]
HOOK = dict(end=6.22, y=100, kicker="pad display", title="motor",
            options=[("Pad display", "01"), ("Alas motor", "02")], select_at=[0.54, 2.54])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.22, 13.56, "kelebihan", "1 / 3", "sangat cantik"),
    (13.56, 17.50, "kelebihan", "2 / 3", "tebal & tak licin"),
    (17.50, 21.20, "kelebihan", "3 / 3", "melekat"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.52, 13.50, "sangat cantik ✓", 50, 250, 2.0),
    (12.96, 13.50, "sangat menarik ✓", 80, 330, -1.5),
    (13.92, 17.45, "span tebal ✓", 50, 260, 2.0),
    (16.26, 17.45, "tak licin ✓", 80, 340, -1.5),
    (17.00, 17.45, "bergerigi ✓", 110, 420, 1.5),
    (18.48, 21.15, "atas simen ✓", 720, 260, 2.0),   # muka di kiri -> sticker di kanan
    (20.14, 21.15, "melekat ✓", 700, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []   # "melekat." besar tutup mata (muka tinggi) -> jadi sticker
COVERS = [  # at = masa video ASAL
    dict(at=30.0, name="Display Pad Motor", points=["Span tebal", "Tak licin", "Sangat cantik"], text_up=-600),  # produk di perut, muka di atas -> teks bawah
    dict(at=1.5, name="Display Pad Motor", points=["Alas motor", "Melekat", "Sangat menarik"]),
]
CTA = dict(title="motor", title_at=21.26, title_y=200, card_at=21.54, card_y=1460,
           card_label="Display Pad", name="Display Pad Motor", tags="span tebal · tak licin · cantik",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
