# Scaffolding (Drive 1QcTkZQFJ0bUfG_wHA6ebNxRJnVBR8CZJ)
REMOVE = [
    (0.0, 0.38),     # senyap sebelum "Scaffolding"
    (3.50, 4.92),    # "haa" + "aku baru" kali pertama (simpan ulangan kedua yang lengkap)
    (8.60, 8.98),  # "okey" selepas "alat ni"
    (13.48, 14.02),  # jeda + bunyi nafas selepas "lock"
    (19.94, 20.66),  # jeda + "haa" sebelum "nak kemas"
    (21.42, 21.64),  # jeda sebelum "boleh lipat"
]
SRC_END = 29.10
TAIL = 0.45
PUNCH_Y = 0.15        # kepala dekat tepi atas masa kemas/lipat
END = 23.20
CAPTION_Y = 980       # muka rendah masa hook (dagu ~y 940)
CARD_Y = 1450
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # baju merah + dinding kelabu
CAPTIONS = [
    (0.92, [('Scaffolding', 0.12, True)]),
    (1.32, [('Tengok', 0.84, False)]),
    (1.86, [('aku', 1.14, False), ('angkat', 1.32, True)]),
    (3.17, [('satu', 2.0, True), ('tangan', 2.3, True), ('saja', 2.7, False)]),
    (3.64, [('Aku', 3.16, False), ('baru', 3.42, False)]),
    (4.76, [('lepas', 3.67, False), ('mengecat', 3.98, True)]),
    (5.14, [('rumah', 4.44, True), ('aku', 4.76, False)]),
    (6.58, [('menggunakan', 5.16, False), ('alat', 5.94, True), ('ni', 6.24, False)]),
    (8.04, [('Ini', 6.8, False), ('dia boleh', 7.22, False), ('laras', 7.56, True)]),
    (8.84, [('nak', 8.06, False), ('tinggi', 8.22, True)]),
    (9.64, [('nak', 8.86, False), ('rendah', 8.96, True)]),
    (10.64, [('Ini', 9.56, False), ('dia punya', 9.82, False), ('lock', 10.28, True)]),
    (11.48, [('Lepas', 10.67, False), ('tu', 11.17, False)]),
    (12.57, [('dia', 11.52, False), ('stabil', 11.84, True)]),
    (13.82, [('Ini', 12.6, False), ('dia punya', 12.76, False), ('penyokong', 13.14, True)]),
    (14.98, [('kanan', 13.84, True), ('dan', 14.28, False), ('kiri', 14.44, True)]),
    (16.40, [('dan', 14.98, False), ('tambahan', 15.12, False), ('dawai', 15.84, True)]),
    (17.32, [('Nak', 16.42, False), ('kemas', 16.64, True)]),
    (18.10, [('boleh', 17.34, False), ('lipat', 17.5, True)]),
    (19.17, [('Kaki', 18.16, True), ('dia', 18.54, False), ('pun', 18.82, False)]),
    (20.10, [('dia boleh', 19.18, False), ('lipat', 19.42, True)]),
    (21.00, [('Berminat', 20.1, False), ('dengan', 20.56, False)]),
    (21.98, [('scaffolding', 21.02, True), ('ni', 21.62, False)]),
    (23.20, [('dapatkan', 21.87, False), ('di beg', 22.24, True), ('kuning', 22.5, True)]),
]
HOOK = dict(end=3.12, y=100, kicker="angkat satu", title="tangan",
            options=[("Scaffolding", "01"), ("Satu tangan saja", "02")], select_at=[0.15, 2.00])
SECTIONS = [
    (6.60, 11.00, "kelebihan", "1 / 3", "boleh laras tinggi rendah"),
    (11.00, 16.40, "kelebihan", "2 / 3", "stabil & ada penyokong"),
    (16.40, 20.42, "kelebihan", "3 / 3", "boleh lipat, kemas"),
]
STICKERS = [
    (3.98, 5.60, "baru lepas cat rumah ✓", 600, 260, 2.0),
    (8.22, 10.55, "nak tinggi ✓", 700, 260, 2.0),
    (8.96, 10.55, "nak rendah ✓", 680, 340, -1.5),
    (10.28, 10.98, "ada lock ✓", 710, 420, 1.5),
    (11.84, 13.05, "stabil ✓", 700, 260, 2.0),
    (13.84, 16.35, "penyokong kanan ✓", 670, 260, 2.0),
    (14.44, 16.35, "penyokong kiri ✓", 700, 340, -1.5),
    (15.84, 16.35, "tambahan dawai ✓", 680, 420, 1.5),
    (16.64, 18.05, "nak kemas ✓", 50, 260, 2.0),
    (17.50, 18.05, "boleh lipat ✓", 80, 340, -1.5),
    (19.18, 20.40, "kaki boleh lipat ✓", 580, 260, 2.0),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=28.2, name="Scaffolding", points=["Boleh laras", "Stabil", "Boleh lipat"], text_up=-420),
    dict(at=3.1, name="Scaffolding", points=["Angkat satu tangan", "Ada lock", "Ada penyokong"], text_up=-60),
]
CTA = dict(title="stabil", title_at=21.02, title_y=1250, title_color=(255, 255, 255), card_at=21.15, card_y=1480,
           card_label="Scaffolding", name="Scaffolding", tags="boleh laras · stabil · boleh lipat",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
