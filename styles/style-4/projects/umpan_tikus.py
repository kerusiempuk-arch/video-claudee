# Umpan Tikus (Drive 1A5Bn9ASwaCaF7YT_prPU1GeEGWkcIHWm)
REMOVE = [
    (1.78, 2.42),    # bunyi pendek selepas "Umpan tikus."
    (9.85, 10.54),   # klik + "okey, dan" sebelum "kita letak"
    (14.10, 14.32),  # bunyi pendek ("okay")
    (14.70, 14.98),  # "aa" sebelum "Dia makan"
    (15.85, 16.18),  # "aa" sebelum "selamatlah"
    (25.20, 25.52),  # "aa" sebelum "Kita tabur saja"
    (17.92, 23.40),  # bunyi pendek + "Dia macam biji beras macam itu. Dekatlah." – ulang, simpan ambilan kedua
]
SRC_END = 32.90
TAIL = 1.0
PUNCH_Y = 0.25
END = 22.14
HEAD_Y = 1450         # baju lime → hijau tenggelam di dada: tajuk bawah produk (atas jeans)
CAPTION_Y = 1640
LABEL_Y = 46
PHOTO = dict(at=31.0, crop=(480, 770, 340, 255))   # paket umpan tikus dipegang (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.30, [("Umpan", 0.00, False), ("tikus.", 0.52, True)]),
    (2.20, [("Nak", 1.44, False), ("rumah,", 1.54, False)]),
    (3.20, [("bebas", 2.28, False), ("tikus,", 2.46, True)]),
    (4.50, [("tanpa", 3.28, False), ("gangguan", 3.56, True), ("tikus.", 3.96, False)]),
    (5.68, [("Ini", 4.72, False), ("dia", 4.94, False), ("cara", 5.10, True), ("dia.", 5.36, False)]),
    (6.70, [("Umpan", 5.78, False), ("tikus.", 6.10, True)]),
    (8.00, [("Bagi", 6.80, False), ("dia", 6.94, False), ("makan", 7.12, True), ("benda", 7.48, False), ("ni.", 7.70, False)]),
    (8.70, [("Kita", 8.18, False), ("letak,", 8.32, True)]),
    (9.86, [("kita", 8.72, False), ("tabur", 8.98, True), ("di", 9.34, False), ("tempat", 9.50, False)]),
    (11.20, [("yang", 9.86, False), ("dijangka", 10.02, False), ("laluan", 10.50, True), ("dia.", 10.98, False)]),
    (12.10, [("Dia", 11.28, False), ("makan,", 11.40, True)]),
    (13.10, [("selamatlah", 12.22, True), ("kawasan", 12.74, False)]),
    (13.76, [("rumah", 13.10, False), ("kita.", 13.36, False)]),
    (14.78, [("Dia", 13.84, False), ("macam", 14.00, False), ("biji", 14.28, True), ("beras", 14.56, True)]),
    (15.30, [("macam", 14.78, False), ("tu.", 15.02, False)]),
    (16.40, [("Kita", 15.36, False), ("tabur", 15.54, True), ("saja.", 16.02, False)]),
    (17.70, [("Tikus", 16.92, False), ("akan", 17.20, False), ("makan", 17.36, True)]),
    (19.30, [("dan", 17.68, False), ("berpindah", 18.10, True), ("alamlah", 18.62, True), ("dia.", 19.02, False)]),
]
HOOK = dict(end=4.50, x=40, y=620, kicker="Untuk rumah", title="Umpan.", title_at=0.0,
            sub=[(G(("Bebas ", False), ("tikus", True)), 2.28),
                 (G((" · tanpa ", False), ("gangguan", True)), 3.28)])
LABELS = [  # (mula, tamat, teks)
    (4.72, 6.70, "ini dia"),
    (6.80, 11.20, "cara guna"),
    (11.28, 13.78, "lepas makan"),
]
HEADLINES = [
    (4.72, 5.70, G(("Ini dia ", False), ("cara.", True))),
    (5.78, 6.70, G(("Umpan ", False), ("tikus.", True))),
    (6.80, 8.04, G(("Bagi dia ", False), ("makan.", True))),
    (8.08, 9.46, G(("Letak & ", False), ("tabur", True))),
    (9.50, 11.20, G(("Di ", False), ("laluan", True), (" dia.", False))),
    (11.28, 12.16, G(("Dia ", False), ("makan.", True))),
    (12.22, 13.78, G(("Rumah ", False), ("selamat.", True))),
]
PANELS = [
    dict(start=13.84, end=19.30, label="cara dia", title=("Umpan", "tikus."),
         items=[(14.28, "01", G(("Macam ", False), ("biji beras", True))),
                (15.54, "02", G(("Tabur ", True), ("saja", False))),
                (17.36, "03", G(("Tikus ", False), ("makan", True)))]),
]
CTA = dict(at=19.42, y=1150, kicker="TABUR SAJA", name=[G(("Umpan", False)), G(("Tikus", True))],
           desc=G(("Macam biji beras. ", False), ("Rumah selamat", True), (".", False)),
           button="Tekan beg kuning", button_at=19.80)
COVERS = [
    dict(at=31.5, label="umpan tikus", kicker="Rumah bebas tikus", name=[G(("Umpan", False)), G(("Tikus", True))],
         points=[G(("Tabur ", True), ("saja", False)), G(("Macam ", False), ("biji beras", True))]),
    dict(at=23.8, label="cara guna", kicker="Macam biji beras", name=[G(("Umpan", False)), G(("Tikus", True))],
         points=[G(("Tabur di ", False), ("laluan tikus", True))]),
]
