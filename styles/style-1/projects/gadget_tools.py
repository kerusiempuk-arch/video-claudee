# Gadget Tools set (Drive 1MDPPUoEQjBK1NcR1a-N6KKftueq9VzV8)
REMOVE = [
    (1.40, 7.60),   # take pertama "sangat banyak dia punya alatan dia" + ayat tak jelas + "okay"
    (24.80, 25.36), # "okay"
]
SRC_END = 38.3
TAIL = 1.2
PUNCH_Y = 0.25
END = 25.16
CAPTION_Y = 800
CARD_Y = 1420
ZOOM = 0.04
CAPTIONS = [  # (group_end, [(word, start, highlight)])
    (1.30, [("Gadget", 0.00, False), ("Tools.", 0.82, True)]),
    (2.20, [("Sangat", 1.44, False), ("banyak", 1.74, True)]),
    (3.66, [("dia", 2.06, False), ("punya", 2.22, False), ("tools.", 2.74, True)]),
    (4.90, [("Screwdriver", 3.70, True), ("bunga.", 4.20, False)]),
    (6.10, [("Ini", 5.02, False), ("untuk", 5.10, False), ("L-key.", 5.44, True)]),
    (7.00, [("Ini", 6.24, False), ("spanar", 6.50, True)]),
    (8.10, [("boleh", 6.72, False), ("laras", 6.96, True)]),
    (9.20, [("spanar", 7.78, False), ("hidup", 8.12, True), ("kecil.", 8.50, False)]),
    (10.10, [("Ini", 9.36, False), ("socket", 9.70, True)]),
    (11.40, [("untuk", 10.08, False), ("buka", 10.70, False), ("nat.", 11.06, True)]),
    (12.80, [("Ini", 11.50, False), ("spanar", 11.74, False), ("bunga,", 12.14, True)]),
    (13.95, [("L-key.", 12.84, True)]),
    (15.48, [("Dengan", 14.14, False), ("set", 14.60, False), ("macam ni,", 14.80, False)]),
    (16.40, [("lebih", 15.56, False), ("kemas.", 15.72, True)]),
    (17.60, [("Letak", 16.58, False), ("dalam", 16.86, False), ("motor,", 17.06, True)]),
    (18.85, [("letak", 17.76, False), ("dalam", 17.92, False), ("kereta.", 18.18, True)]),
    (19.50, [("Mana", 18.92, False), ("tahu,", 19.08, False)]),
    (20.50, [("ada", 19.54, False), ("kecemasan", 19.72, True)]),
    (21.22, [("boleh", 20.42, False), ("guna.", 20.68, True)]),
]
HOOK = dict(end=9.1, y=100, kicker="gadget tools paling", title="lengkap",
            options=[("Screwdriver", "01"), ("L-key", "02"), ("Spanar", "03")], select_at=[3.70, 5.44, 6.50])
SECTIONS = [
    (9.1, 14.1, "kelebihan", "1 / 3", "banyak alatan"),
    (14.1, 18.9, "kelebihan", "2 / 3", "lebih kemas"),
    (18.9, 21.2, "kelebihan", "3 / 3", "masa kecemasan"),
]
STICKERS = [
    (9.7, 14.0, "socket ✓", 50, 260, 2.0),
    (11.74, 14.0, "spanar bunga ✓", 80, 340, -1.5),
    (12.84, 14.0, "L-key ✓", 110, 420, 1.5),
    (16.86, 18.8, "motor ✓", 760, 260, 2.0),
    (17.92, 18.8, "kereta ✓", 740, 340, -1.5),
    (19.72, 21.1, "kecemasan ✓", 680, 300, 2.0),
]
CIRCLES = []
COVERS = [
    dict(at=36.6, name="Gadget Tools", points=["Banyak alatan", "Lebih kemas", "Masa kecemasan"]),
    dict(at=9.0, name="Gadget Tools", points=["Screwdriver", "Spanar", "Socket"]),
]
BIG_WORDS = [(15.6, 16.5, "kemas", True)]
CTA = dict(title="kemas", title_at=21.28, title_y=230, card_at=22.0, card_y=1180,
           card_label="Gadget Tools", name="Set Gadget Tools", tags="banyak alatan · kemas · mudah bawa",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
