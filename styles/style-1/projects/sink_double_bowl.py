# Drain sink double bowl (Drive 1JTMsqfFhWGKsy3m76CgTkcKp2hN3FIDp)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.50, 3.08),     # "okey"
    (5.88, 6.52),     # "okey"
    (20.50, 24.70),   # "berbanding yang lama, dekatlah… lelah …" (ayat tak habis, diulang selepas ni)
    (30.36, 30.60),   # "haa"
    (32.38, 33.16),   # "haa" sebelum "boleh nak panjang"
]
SRC_END = 40.30
TAIL = 0.0
PUNCH_Y = 0.3

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 29.14
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
SFX_WHOOSH = "drop"   # produk dapur / sinki

W = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [
    (0.98, W(("Drain", 0.00, False), ("sink", 0.50, True))),
    (2.02, W(("double", 0.98, False), ("bowl.", 1.52, True))),
    (3.66, W(("Dia", 2.34, False), ("anti", 2.90, False), ("bau,", 3.30, True))),
    (4.58, W(("anti", 3.84, False), ("serangga.", 4.02, True))),
    (5.24, W(("Lagi", 4.78, False), ("satu,", 4.88, False))),
    (6.54, W(("dia", 5.46, False), ("ada", 6.04, False), ("valve", 6.26, True))),
    (7.46, W(("dia", 6.54, False), ("kat bawah", 6.72, False), ("ni.", 7.24, False))),
    (8.30, W(("Dia", 7.54, False), ("one way.", 7.74, True))),
    (9.78, W(("Serangga,", 8.68, True), ("bau", 9.44, True))),
    (10.48, W(("dari", 9.88, False), ("luar,", 10.04, False))),
    (11.94, W(("dia", 11.04, False), ("tak dapat", 11.24, True), ("masuk", 11.60, True))),
    (13.28, W(("ke", 11.94, False), ("ruangan", 12.18, False), ("dapur kita.", 12.48, False))),
    (14.98, W(("Jadinya", 13.58, False), ("dengan", 13.98, False), ("pakai ni,", 14.34, False))),
    (16.08, W(("ruangan", 15.18, False), ("dapur kita", 15.34, False))),
    (16.94, W(("lebih", 16.08, False), ("selesa.", 16.42, True))),
    (18.06, W(("Berbanding", 17.08, False), ("yang lama,", 17.52, False))),
    (19.28, W(("aku", 18.44, False), ("buat", 18.68, False), ("sendiri.", 18.90, False))),
    (20.52, W(("Aku", 19.52, False), ("custom", 19.74, True), ("saja", 20.18, False))),
    (21.54, W(("menggunakan", 20.52, False), ("batang paip,", 21.02, False))),
    (22.20, W(("aku", 21.60, False), ("gam.", 21.88, True))),
    (23.08, W(("Dengan", 22.44, False), ("ni,", 22.66, False))),
    (24.26, W(("boleh", 23.40, False), ("nak", 23.52, False), ("panjang,", 23.72, True))),
    (25.34, W(("boleh", 24.46, False), ("nak", 24.64, False), ("pendek.", 24.90, True))),
    (26.30, W(("Ikut", 25.46, False), ("jarak,", 25.68, True))),
    (27.60, W(("lubang", 26.54, False), ("sink", 26.92, False), ("rumah aku.", 27.04, False))),
    (28.18, W(("Berminat", 27.74, False),)),
    (28.68, W(("dapatkan", 28.18, False), ("di beg", 28.58, True))),
    (29.14, W(("kuning", 28.68, True),)),
]
HOOK = dict(end=8.40, y=100,
            kicker="drain sink, double", title="bowl",
            options=[("Anti bau", "01"), ("Anti serangga", "02"), ("Valve one way", "03")],
            select_at=[2.90, 3.84, 6.26])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (8.50, 13.40, "kelebihan", "1 / 3", "bau & serangga tak masuk"),
    (13.40, 17.00, "kelebihan", "2 / 3", "dapur lebih selesa"),
    (17.00, 27.70, "kelebihan", "3 / 3", "berbanding paip lama"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.68, 13.30, "serangga ✗", 80, 260, 2),
    (9.44, 13.30, "bau ✗", 110, 340, -1.5),
    (11.24, 13.30, "tak dapat masuk ✓", 50, 420, 1.5),
    (16.08, 16.95, "lebih selesa ✓", 80, 260, 2),
    (19.74, 22.30, "custom sendiri ✗", 80, 260, 2),
    (21.88, 22.30, "kena gam ✗", 110, 340, -1.5),
    (23.72, 27.60, "boleh panjang ✓", 80, 260, 2),
    (24.90, 27.60, "boleh pendek ✓", 110, 340, -1.5),
    (25.68, 27.60, "ikut jarak sink ✓", 50, 420, 1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing dari owner – (mula, tamat, fail, x, y, lebar, sudut)
    (6.26, 8.40, "sink_double_bowl_assets/injap.jpg", 540, 770, 500, 2.5),     # "ada valve … one way"
    (13.58, 16.94, "sink_double_bowl_assets/selepas.jpg", 560, 770, 470, -2.5), # "ruangan dapur kita lebih selesa"
    (23.40, 27.60, "sink_double_bowl_assets/laras.jpg", 620, 770, 420, 3.0),    # "boleh panjang, boleh pendek, ikut jarak"
]
BIG_WORDS = []
CTA = dict(title="bowl",
           title_at=27.74, title_y=200, card_at=27.90, card_y=1460,
           card_label="Drain sink", name="Drain Sink Double Bowl", tags="anti bau · anti serangga · one way",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
COVERS = [
    dict(at=1.0, text_up=-380, name="Drain Sink Double Bowl", points=["Anti bau", "Anti serangga", "Valve one way"]),
    dict(at=26.6, text_up=-540, name="Drain Sink Double Bowl", points=["Boleh panjang", "Boleh pendek", "Ikut jarak sink"]),
]
