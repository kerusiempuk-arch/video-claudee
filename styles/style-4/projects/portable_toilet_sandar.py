# Portable Toilet – tempat sandar + letak tangan + tisu + anti-slip (Drive 1Hh6SkIm4RHIM-UqoedBfTPXpjlsvW07U)
# RAW = raw_blur.mp4 – plat kereta putih (0–5.4 s) + kereta biru (5.4 s–hujung) dikaburkan (jejak latar berantai),
#       audio disenyapkan selepas "beg kuning" (gte(t,38.52))
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.30, 1.61),    # "okey"
    (10.46, 10.90),  # "okey" / bunyi garau selepas "guna"
    (17.28, 17.99),  # bunyi barang berlaga selepas "jamban"
    (19.36, 20.20),  # "ok" + "okey"
    (24.98, 27.25),  # bunyi kuat di latar
    (35.40, 36.66),  # "okey"
]
PAD = 0.12
MIN_SILENCE = 0.36
SRC_END = 39.36
TAIL = 0.84
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 31.13
HEAD_Y = 600           # berdiri: tajuk di dada (atas produk)
LABEL_Y = 46
CAPTION_Y = 1640
CAPTION_PILL = True    # tandas putih di belakang kapsyen
CTA_DARK = True
# membongkok (kepala rendah, langit kosong di atas) → tajuk 0–3 di langit; HEAD_Y sama untuk semua, jadi ubah ikut id
TXT_SHADOW = ("0 0 5px rgba(0,0,0,.95), 0 2px 16px rgba(0,0,0,.9); } "
              "#hl0 .hl, #hl1 .hl, #hl2 .hl { top: 90px; } #hl4 .hl { top: 40px")
PHOTO = dict(at=15.0, crop=(0, 760, 1080, 830))   # tandas penuh + baldi
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])  – "… boleh guna": perkataan pertama tak jelas → tiada kapsyen
    (1.30, [("Ini", 0.48, False), ("baldi", 0.76, True)]),
    (2.59, [("untuk", 1.33, False), ("buang", 1.69, False), ("kotoran", 1.95, True)]),
    (3.71, [("Kalau", 2.71, False), ("nak", 2.88, False), ("guna", 3.07, False), ("ni", 3.49, False)]),
    (4.99, [("sarung", 3.81, False), ("plastik", 4.13, True), ("dulu", 4.49, False)]),
    (6.63, [("boleh", 5.34, False), ("guna", 5.51, False), ("supaya", 6.07, False)]),
    (8.23, [("senang", 6.71, True), ("nak", 7.09, False), ("cuci", 7.27, True), ("kotoran", 7.55, False)]),
    (9.35, [("Kalau", 8.33, False), ("tak", 8.57, False), ("nak", 8.77, False), ("guna", 8.91, False)]),
    (10.69, [("baldi", 9.70, True), ("ni", 10.05, False), ("tak", 10.19, False), ("di", 10.35, False), ("sini", 10.45, False)]),
    (11.77, [("Kalau", 10.79, False), ("tak", 10.97, False), ("nak", 11.17, False), ("guna", 11.31, False)]),
    (12.63, [("kita", 11.81, False), ("boleh", 11.97, False), ("buka", 12.17, True)]),
    (13.47, [("dan", 12.65, False), ("kita", 13.07, False)]),
    (14.21, [("letak", 13.47, False), ("ni", 13.77, False), ("ke", 14.03, False)]),
    (15.13, [("atas", 14.21, False), ("lubang", 14.35, False), ("jamban", 14.61, True)]),
    (16.50, [("terus", 15.52, True), ("boleh", 15.78, False), ("guna", 16.02, True)]),
    (17.75, [("Sesuai", 16.58, True), ("untuk", 17.18, False), ("orang", 17.44, False)]),
    (19.05, [("sakit", 17.84, False), ("lutut", 18.48, True)]),
    (19.98, [("orang", 19.20, False), ("tua", 19.46, True)]),
    (21.28, [("orang", 20.08, False), ("susah", 20.28, False), ("nak", 20.64, False), ("bergerak", 20.80, True)]),
    (22.03, [("Dia", 21.35, False), ("kuat", 21.61, True)]),
    (23.25, [("Ada", 22.17, False), ("tempat", 22.41, False), ("sandar", 22.63, True)]),
    (24.19, [("tempat", 23.37, False), ("letak", 23.47, False), ("tangan", 23.71, True)]),
    (25.03, [("tempat", 24.19, False), ("tisu", 24.43, True)]),
    (26.05, [("Bahagian", 25.15, False), ("bawah", 25.37, False), ("ni", 25.67, False)]),
    (27.20, [("dia", 26.09, False), ("anti-slip", 26.39, True)]),
    (28.59, [("jadinya", 27.27, False), ("dia", 27.59, False), ("tak", 27.83, False), ("licin", 28.03, True)]),
]
HOOK = dict(end=2.59, x=40, y=40, kicker="Tandas mudah alih", title="Portable.", title_at=0.30,
            sub=[(G(("Siap ", False), ("baldi", True), (".", False)), 0.76)])
LABELS = [  # (mula, tamat, teks)
    (2.71, 4.27, "cara guna"),
    (16.58, 21.28, "sesuai untuk"),
    (26.09, 28.59, "bahagian bawah"),
]
HEADLINES = [  # baju biru muda → putih, ✓/hijau hanya di langit
    (4.74, 6.19, G(("Sarung ", False), ("plastik", True), (" ✓", False))),
    (6.71, 8.23, G(("Senang ", False), ("cuci.", True))),
    (8.33, 10.71, G(("Tak nak ", False), ("guna?", True))),
    (13.55, 15.13, G(("Atas ", False), ("jamban", False), (" ✓", True))),
    (15.18, 16.09, G(("Terus ", False), ("guna.", True))),
    (17.84, 19.20, G(("Sakit ", False), ("lutut", False), (" ✓", True))),
    (19.20, 20.08, G(("Orang ", False), ("tua", False), (" ✓", True))),
    (20.08, 21.28, G(("Susah ", False), ("bergerak", False), (" ✓", True))),
    (26.39, 27.55, G(("Anti-", False), ("slip", False), (" ✓", True))),
    (27.55, 28.59, G(("Tak ", False), ("licin", False), (" ✓", True))),
]
PANELS = [
    dict(start=21.28, end=25.11, label="kelebihan", title=("Dia", "kuat."),
         items=[(22.45, "01", G(("Tempat ", False), ("sandar", True))), (23.39, "02", G(("Letak ", False), ("tangan", True))),
                (24.19, "03", G(("Tempat ", False), ("tisu", True)))]),
]
CTA = dict(at=28.59, y=1150, kicker="TANDAS MUDAH ALIH", name=[G(("Portable", False)), G(("Toilet", True))],
           desc=G(("Ada ", False), ("tempat sandar", True), (" · anti-slip · senang cuci.", False)),
           button="Tekan beg kuning", button_at=29.03)
COVERS = [  # at = masa video ASAL
    dict(at=20.9, y=1180, label="tandas mudah alih", kicker="Sesuai untuk orang tua", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Ada ", False), ("tempat sandar", True)), G(("Anti-", False), ("slip", True))]),
    dict(at=1.0, label="siap baldi", kicker="Tandas mudah alih", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Senang ", False), ("cuci", True))]),
]
