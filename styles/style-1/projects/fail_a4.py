# Fail A4 plastik (Drive 1chFMPtIMK7qj87ZHW_PTVIwaEWCb7zuv)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (10.30, 10.48),  # bunyi pendek selepas "pink"
    (11.34, 11.50),  # bunyi pendek selepas "orange"
    (15.55, 17.85),  # "Okay."
    (35.50, 43.55),  # CTA cubaan awal "berminat dengan fail yang bersaiz A4 ni / berminat dengan" – kekal take akhir
]
SRC_END = 47.60
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 33.28
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

C_ = lambda end, *ws: (end, [(w, t, h) for w, t, h in ws])
CAPTIONS = [
    C_(0.60, ("Fail", 0.00, True)),
    C_(1.30, ("A4", 0.70, True)),
    C_(2.50, ("Fail", 1.32, False), ("ni", 1.84, False), ("dia", 2.20, False)),
    C_(3.06, ("plastik", 2.52, True)),
    C_(4.20, ("Hujan", 3.08, False), ("ke", 3.46, False), ("apa", 3.68, False)),
    C_(5.16, ("dia", 4.22, False), ("tak", 4.44, False), ("basah", 4.56, True)),
    C_(6.10, ("Dia", 5.18, False), ("waterproof", 5.40, True)),
    C_(7.60, ("Ada", 6.14, False), ("pelbagai", 6.32, False), ("warna", 6.74, True)),
    C_(9.34, ("Warna", 8.66, False), ("pink", 8.90, True)),
    C_(10.32, ("warna", 9.38, False), ("oren", 9.70, True)),
    C_(11.10, ("warna", 10.36, False), ("ungu", 10.62, True)),
    C_(12.00, ("warna", 11.14, False), ("hitam", 11.36, True)),
    C_(12.86, ("warna", 12.04, False), ("biru", 12.28, True)),
    C_(14.26, ("Dah", 12.90, False), ("ada", 13.06, False), ("banyak", 13.46, True)),
    C_(15.46, ("Nak", 14.30, False), ("letak", 14.46, False), ("nota", 14.98, True)),
    C_(16.44, ("nota", 15.48, False)),
    C_(17.14, ("ataupun", 16.02, False), ("kertas", 16.46, True)),
    C_(18.90, ("sangat", 17.16, False), ("sesuai", 17.52, True)),
    C_(19.92, ("Bagi", 18.96, False), ("ke", 19.20, False), ("anak-anak", 19.36, True)),
    C_(21.16, ("untuk", 19.94, False), ("kelas", 20.12, False), ("tambahan", 20.34, True)),
    C_(22.70, ("untuk", 21.20, False), ("tuition", 21.36, True)),
    C_(23.88, ("ataupun", 22.74, False), ("buku", 23.52, True)),
    C_(25.18, ("bawa", 24.04, False), ("ke", 24.32, False), ("sekolah", 24.54, True)),
    C_(26.20, ("Sangat", 25.20, False), ("sesuai", 25.50, True)),
    C_(27.16, ("Dia", 26.22, False), ("ringan", 26.44, True), ("saja", 26.78, False)),
    C_(27.88, ("simple", 27.18, True), ("saja", 27.58, False)),
    C_(28.84, ("Harga", 27.90, False), ("pun", 28.56, False)),
    C_(29.90, ("sangat", 28.86, False), ("murah", 29.18, True)),
    C_(30.88, ("Berminat", 29.92, False), ("dengan", 30.42, False)),
    C_(31.94, ("fail", 30.90, True), ("saiz", 31.24, False), ("A4", 31.54, True)),
    C_(32.66, ("ni", 31.96, False), ("dapatkan", 32.28, False)),
    C_(33.28, ("di", 32.58, False), ("beg", 32.68, True), ("kuning", 32.76, True)),
]
HOOK = dict(end=6.10, y=100, kicker="fail plastik", title="waterproof",
            options=[("Fail", "01"), ("Fail A4", "02")], select_at=[0.00, 0.70])
SECTIONS = [
    (6.14, 14.26, "kelebihan", "1 / 3", "pelbagai warna"),
    (14.30, 25.18, "kelebihan", "2 / 3", "nota · kertas · buku"),
    (25.20, 29.90, "kelebihan", "3 / 3", "ringan & murah"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.66, 12.86, "pink · oren", 50, 260, 2.0),
    (10.36, 12.86, "ungu · hitam", 80, 340, -1.5),
    (12.04, 12.86, "biru", 110, 420, 1.5),
    (14.98, 18.90, "letak nota", 50, 260, 2.0),
    (16.46, 18.90, "kertas", 80, 340, -1.5),
    (20.34, 25.10, "kelas tambahan", 50, 260, 2.0),
    (21.36, 25.10, "tuition", 80, 340, -1.5),
    (24.04, 25.10, "bawa ke sekolah", 110, 420, 1.5),
    (26.44, 29.85, "ringan", 50, 260, 2.0),
    (27.18, 29.85, "simple", 80, 340, -1.5),
]
CIRCLES = []
BIG_WORDS = [  # perkataan besar sekejap – tiada sticker masa ni
    (12.90, 14.26, "banyak lagi", True),
]
COVERS = [  # at = masa video ASAL
    dict(at=46.3, name="Fail A4", points=["waterproof", "banyak warna", "sesuai ke sekolah"]),
    dict(at=10.6, name="Fail A4", points=["waterproof", "banyak warna", "sesuai ke sekolah"]),
]
YELLOW = (255, 200, 40, 255)
CTA = dict(title="murah", title_at=29.92, title_y=230, card_at=30.20, card_y=1180,
           card_label="Fail A4", name="Fail A4 plastik",
           tags="waterproof · banyak warna · murah",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
