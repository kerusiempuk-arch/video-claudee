# Drain Sinki stainless + filter (Drive 1IQH7p8qd5tIjdufPWrnrDX7Ew26KMmeR)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (9.94, 11.10),   # "okey" + "haa"
    (12.98, 13.86),  # bunyi ragu "dan … harga"
]
SRC_END = 19.25      # bunyi selepas "kuning"
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 14.99
HEAD_Y = 80           # mencangkung, kepala dekat atas tapi ada sedikit ruang → tiada pil label semasa tajuk
LABEL_Y = 46
PHOTO = dict(at=0.5, crop=(0, 760, 1080, 810))   # paip penuh melengkung (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)]) – "Drink Sink" disebut → ejaan "Drain Sinki"
    (1.02, [("Drain", 0.00, True), ("Sinki.", 0.60, True)]),
    (2.20, [("Tengok", 1.10, False), ("material", 1.76, False)]),
    (2.84, [("dia", 2.20, False), ("stainless", 2.48, True)]),
    (3.40, [("steel.", 2.84, True)]),
    (4.22, [("Tak", 3.48, False), ("berkarat.", 3.58, True)]),
    (5.12, [("Boleh", 4.40, False), ("nak", 4.60, False), ("laras,", 4.80, True)]),
    (5.74, [("nak", 5.22, False), ("bengkok,", 5.36, True)]),
    (6.44, [("nak", 5.94, False), ("lurus.", 6.08, True)]),
    (7.60, [("Ikut", 6.46, False), ("kesesuaian", 6.84, True)]),
    (8.34, [("kita.", 7.60, False)]),
    (9.72, [("ada", 9.12, False), ("filter", 9.30, True)]),      # "Dia asyik…" tak jelas → tiada kapsyen
    (10.14, [("lagi.", 9.72, False)]),
    (10.98, [("Harga", 10.54, False), ("sangat", 10.70, False)]),
    (11.40, [("murah.", 10.98, True)]),
]
HOOK = dict(end=4.30, x=40, y=110, kicker="Paip sinki", title="Drain Sinki.", title_at=0.0,
            sub=[(G(("Stainless steel", True), (" · ", False)), 2.48),
                 (G(("Tak berkarat", True)), 3.48)])
LABELS = []
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.40, 5.20, G(("Boleh ", False), ("laras", True), (" ✓", False))),
    (5.22, 5.92, G(("Bengkok", True), (" ✓", False))),
    (5.94, 6.44, G(("Lurus", True), (" ✓", False))),
    (6.46, 8.40, G(("Ikut ", False), ("kesesuaian.", True))),
]
PANELS = [
    dict(start=8.60, end=11.42, label="kelebihan", title=("Ada", "filter."),
         items=[(9.12, "01", G(("Ada ", False), ("filter", True))),
                (9.80, "02", G(("Tak ", False), ("berkarat", True))),
                (10.54, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=11.46, y=1150, kicker="STAINLESS STEEL", name=[G(("Drain", False)), G(("Sinki", True))],
           desc=G(("Ada filter. ", False), ("Harga murah", True), (".", False)),
           button="Tekan beg kuning", button_at=11.90)
COVERS = [  # at = masa ASAL
    dict(at=0.5, label="paip sinki", kicker="Stainless steel", name=[G(("Drain", False)), G(("Sinki", True))],
         points=[G(("Ada ", False), ("filter", True)), G(("Tak ", False), ("berkarat", True))]),
    dict(at=12.5, label="ada filter", kicker="Boleh laras", name=[G(("Drain", False)), G(("Sinki", True))],
         points=[G(("Harga ", False), ("murah", True))]),
]
