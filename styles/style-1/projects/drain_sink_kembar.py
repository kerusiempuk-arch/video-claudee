# Drain sink bowl berkembar – tukar yang lama dah bocor (Drive 1h4noWZIz1eNr-d_xr4NghScfoiQqDII5)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.42, 2.80),     # "ha" sebelum "dah bocor"
    (9.80, 10.72),    # "okay"
    (25.20, 26.62),   # "okay" + "ha" sebelum "tersumbat ke"
]
SRC_END = 38.30
TAIL = 0.45
PUNCH_Y = 0.35

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 31.40
CAPTION_Y = 940       # mencangkung, muka kanan (dagu sampai y ~890 di CTA)
# Selepas build.py: kapsyen close-up penapis jernih (cp22–cp26) diturunkan ke y 1290 supaya penapis tak tertutup:
#   sed -i -E 's/(<div id="cp2[2-6]" class="clip cap")/\1 style="top:1240px"/' <work_dir>/compositions/captions.html
CARD_Y = 1450
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk dapur / sinki
CAPTION_ACCENT = (255, 212, 59, 255)   # baju merah + produk kelabu

W = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (1.36, W(("Ini", 0.00, False), ("drain sink", 0.42, True))),
    (2.20, W(("yang lama", 1.10, False), ("rumah aku.", 1.68, False))),
    (3.10, W(("Dah", 2.22, False), ("bocor", 2.38, True), ("dah.", 2.82, False))),
    (3.86, W(("Isteri", 3.12, False), ("aku", 3.42, False), ("siap", 3.64, False))),
    (4.98, W(("tadah", 3.88, False), ("baldi", 4.18, True), ("lagi.", 4.60, False))),
    (5.86, W(("Jadinya,", 5.02, False), ("aku nak", 5.60, False))),
    (7.05, W(("tukar", 5.88, False), ("yang baru,", 6.22, True))),
    (7.72, W(("pakai", 7.12, False), ("yang ini.", 7.40, False))),
    (8.86, W(("Tak payah", 7.76, False), ("nak gam.", 8.20, True))),
    (9.70, W(("Dia", 8.88, False), ("fleksibel,", 9.06, True))),
    (10.52, W(("boleh", 9.72, False), ("panjang,", 9.90, True))),
    (11.16, W(("boleh", 10.54, False), ("pendek", 10.76, True))),
    (11.94, W(("jarak", 11.18, False), ("dia ni.", 11.60, False))),
    (12.64, W(("Lepas tu,", 11.96, False), ("dia punya", 12.22, False))),
    (14.30, W(("bowl", 12.66, False), ("berkembar", 12.98, True), ("macam ni.", 13.72, False))),
    (15.08, W(("Anti", 14.34, False), ("odour,", 14.50, True))),
    (16.08, W(("anti", 15.10, False), ("serangga.", 15.32, True))),
    (16.92, W(("Bau", 16.12, True), ("daripada luar,", 16.30, False))),
    (18.12, W(("serangga", 16.94, True), ("daripada luar,", 17.34, False))),
    (18.90, W(("tak dapat", 18.16, False), ("masuk.", 18.42, True))),
    (19.72, W(("Dia punya", 18.94, False), ("filter", 19.28, True))),
    (20.66, W(("dia", 19.74, False), ("bawah ni,", 19.94, False))),
    (21.48, W(("warna", 20.68, False), ("jernih.", 20.88, True))),
    (22.44, W(("Tersumbat", 21.50, True), ("ke?", 22.02, False))),
    (23.66, W(("Kelodak", 22.48, True), ("dah banyak", 22.86, False), ("ke?", 23.34, False))),
    (24.42, W(("Kita", 23.70, False), ("boleh", 23.94, False), ("buka", 24.14, True))),
    (25.36, W(("dan kita", 24.44, False), ("cuci.", 24.82, True))),
    (26.42, W(("Salur", 25.40, False), ("utama", 25.72, False))),
    (27.14, W(("air", 26.44, False), ("buang.", 26.70, False))),
    (28.56, W(("Tengok,", 27.18, False), ("dia", 27.44, False), ("fleksibel.", 27.68, True))),
    (29.60, W(("Senang", 28.60, False), ("nak", 28.96, False), ("pasang.", 29.14, True))),
    (30.32, W(("Berminat,", 29.62, False),)),
    (31.40, W(("klik", 30.32, False), ("beg", 30.56, True), ("kuning", 30.72, True))),
]
HOOK = dict(end=7.72, y=60,   # masalah -> penyelesaian (gaya gris_pintu)
            kicker="drain sink dah", title="bocor",
            options=[("Drain lama", "01"), ("Tadah baldi", "02"), ("Tukar baru", "03")],
            select_at=[1.10, 3.88, 5.88])
SECTIONS = [  # (mula, tamat, label, "n / 4", subtajuk)
    (7.76, 14.30, "kelebihan", "1 / 4", "fleksibel, tak payah gam"),
    (14.30, 18.92, "kelebihan", "2 / 4", "bau & serangga tak masuk"),
    (18.92, 25.38, "kelebihan", "3 / 4", "filter jernih, boleh cuci"),
    (25.38, 29.60, "kelebihan", "4 / 4", "senang pasang"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.20, 11.95, "tak payah gam ✓", 50, 260, 2),
    (9.90, 11.95, "boleh panjang ✓", 80, 340, -1.5),
    (10.76, 11.95, "boleh pendek ✓", 50, 420, 1.5),
    (12.98, 14.25, "bowl berkembar ✓", 50, 260, 2),
    (14.50, 18.85, "anti odour ✓", 50, 260, 2),
    (15.32, 18.85, "anti serangga ✓", 80, 340, -1.5),
    (20.88, 25.30, "filter jernih ✓", 50, 260, 2),
    (24.14, 25.30, "boleh buka ✓", 80, 340, -1.5),
    (24.82, 25.30, "boleh cuci ✓", 50, 420, 1.5),
    (27.68, 29.55, "fleksibel ✓", 50, 260, 2),
    (28.60, 29.55, "senang pasang ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
CTA = dict(title="baru",
           title_at=29.62, title_y=200, card_at=29.75, card_y=1460,
           card_label="Drain sink", name="Drain Sink Berkembar", tags="anti odour · anti serangga",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
COVERS = [
    dict(at=15.4, text_up=-240, name="Drain Sink Berkembar", points=["Tak payah gam", "Anti odour", "Anti serangga"]),
    dict(at=24.8, text_up=-540, name="Drain Sink Berkembar", points=["Filter jernih", "Boleh buka", "Boleh cuci"]),
]
