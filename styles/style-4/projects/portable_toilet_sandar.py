# Portable Toilet – tempat sandar + letak tangan + tisu + anti-slip (Drive 1Hh6SkIm4RHIM-UqoedBfTPXpjlsvW07U)
# RAW = raw_blur.mp4 – plat kereta putih (0–5.4 s) + kereta biru (5.4 s–hujung) dikaburkan (jejak latar berantai),
#       audio disenyapkan selepas "beg kuning" (gte(t,38.52))
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.30, 1.61),    # "okey"
    (9.12, 12.44),   # "Kalau tak nak guna, baldi ni tak di sini" – ulangan, owner minta buang yang pertama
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
END = 28.65
HEAD_Y = 600           # berdiri: tajuk di dada (atas produk)
LABEL_Y = 46
CAPTION_Y = 1640
CAPTION_PILL = True    # tandas putih di belakang kapsyen
CTA_DARK = True
# membongkok (kepala rendah, langit kosong di atas) → tajuk 0–3 di langit; HEAD_Y sama untuk semua, jadi ubah ikut id
TXT_SHADOW = ("0 0 5px rgba(0,0,0,.95), 0 2px 16px rgba(0,0,0,.9); } "
              "#hl0 .hl, #hl1 .hl { top: 90px; } #hl2 .hl, #hl4 .hl { top: 30px")
PHOTO = dict(at=15.0, crop=(0, 760, 1080, 830))   # tandas penuh + baldi
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])  – "… boleh guna": perkataan pertama tak jelas → tiada kapsyen
    (1.30, [("Ini", 0.48, False), ("baldi", 0.76, True)]),
    (2.59, [("untuk", 1.33, False), ("buang", 1.69, False), ("kotoran", 1.95, True)]),
    (3.71, [("Kalau", 2.71, False), ("nak", 2.88, False), ("guna", 3.07, False), ("ni", 3.49, False)]),
    (4.99, [("sarung", 3.81, False), ("plastik", 4.13, True), ("dulu", 4.49, False)]),
    (6.63, [("boleh", 5.34, False), ("guna", 5.51, False), ("supaya", 6.07, False)]),
    (8.23, [("senang", 6.71, True), ("nak", 7.09, False), ("cuci", 7.27, True), ("kotoran", 7.55, False)]),
    (9.29, [("Kalau", 8.31, False), ("tak", 8.49, False), ("nak", 8.69, False), ("guna", 8.83, False)]),
    (10.15, [("kita", 9.33, False), ("boleh", 9.49, False), ("buka", 9.69, True)]),
    (10.99, [("dan", 10.17, False), ("kita", 10.59, False)]),
    (11.73, [("letak", 10.99, False), ("ni", 11.29, False), ("ke", 11.55, False)]),
    (12.65, [("atas", 11.73, False), ("lubang", 11.87, False), ("jamban", 12.13, True)]),
    (14.02, [("terus", 13.04, True), ("boleh", 13.30, False), ("guna", 13.54, True)]),
    (15.27, [("Sesuai", 14.10, True), ("untuk", 14.70, False), ("orang", 14.96, False)]),
    (16.57, [("sakit", 15.36, False), ("lutut", 16.00, True)]),
    (17.50, [("orang", 16.72, False), ("tua", 16.98, True)]),
    (18.80, [("orang", 17.60, False), ("susah", 17.80, False), ("nak", 18.16, False), ("bergerak", 18.32, True)]),
    (19.55, [("Dia", 18.87, False), ("kuat", 19.13, True)]),
    (20.77, [("Ada", 19.69, False), ("tempat", 19.93, False), ("sandar", 20.15, True)]),
    (21.71, [("tempat", 20.89, False), ("letak", 20.99, False), ("tangan", 21.23, True)]),
    (22.55, [("tempat", 21.71, False), ("tisu", 21.95, True)]),
    (23.57, [("Bahagian", 22.67, False), ("bawah", 22.89, False), ("ni", 23.19, False)]),
    (24.72, [("dia", 23.61, False), ("anti-slip", 23.91, True)]),
    (26.11, [("jadinya", 24.79, False), ("dia", 25.11, False), ("tak", 25.35, False), ("licin", 25.55, True)]),
]
HOOK = dict(end=2.59, x=40, y=40, kicker="Tandas mudah alih", title="Portable.", title_at=0.30,
            sub=[(G(("Siap ", False), ("baldi", True), (".", False)), 0.76)])
LABELS = [  # (mula, tamat, teks)
    (2.71, 4.27, "cara guna"),
    (14.10, 18.80, "sesuai untuk"),
    (23.61, 26.11, "bahagian bawah"),
]
HEADLINES = [  # baju biru muda → putih, ✓/hijau hanya di langit
    (4.74, 6.19, G(("Sarung ", False), ("plastik", True), (" ✓", False))),
    (6.71, 8.23, G(("Senang ", False), ("cuci.", True))),
    (8.31, 9.39, G(("Tak nak ", False), ("guna?", True))),
    (11.07, 12.65, G(("Atas ", False), ("jamban", False), (" ✓", True))),
    (12.70, 13.61, G(("Terus ", False), ("guna.", True))),
    (15.36, 16.72, G(("Sakit ", False), ("lutut", False), (" ✓", True))),
    (16.72, 17.60, G(("Orang ", False), ("tua", False), (" ✓", True))),
    (17.60, 18.80, G(("Susah ", False), ("bergerak", False), (" ✓", True))),
    (23.91, 25.07, G(("Anti-", False), ("slip", False), (" ✓", True))),
    (25.07, 26.11, G(("Tak ", False), ("licin", False), (" ✓", True))),
]
PANELS = [
    dict(start=18.80, end=22.63, label="kelebihan", title=("Dia", "kuat."),
         items=[(19.97, "01", G(("Tempat ", False), ("sandar", True))), (20.91, "02", G(("Letak ", False), ("tangan", True))),
                (21.71, "03", G(("Tempat ", False), ("tisu", True)))]),
]
CTA = dict(at=26.11, y=1150, kicker="TANDAS MUDAH ALIH", name=[G(("Portable", False)), G(("Toilet", True))],
           desc=G(("Ada ", False), ("tempat sandar", True), (" · anti-slip · senang cuci.", False)),
           button="Tekan beg kuning", button_at=26.55)
COVERS = [  # at = masa video ASAL
    dict(at=20.9, y=1180, label="tandas mudah alih", kicker="Sesuai untuk orang tua", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Ada ", False), ("tempat sandar", True)), G(("Anti-", False), ("slip", True))]),
    dict(at=1.0, label="siap baldi", kicker="Tandas mudah alih", name=[G(("Portable", False)), G(("Toilet", True))],
         points=[G(("Senang ", False), ("cuci", True))]),
]
