# Stand roda boleh laras – peti sejuk / mesin basuh (Drive 15QJB35_6HWLD7u23mNDG8DpEhZNoUHvs)
# RAW = raw_blur.mp4 (logo pada kain merah di latar dikaburkan):
#   blur_label.py raw.mp4 raw_blur.mp4 chk.jpg --scene 0.45,1.6,0.75:700,560,200,240:0,-300,720,940
REMOVE = [
    (0.0, 0.52),     # "haa" + bunyi seret sebelum "boleh gerak"
    (1.32, 2.68),    # bunyi roda diseret + "haa" sebelum "sebabnya"
    (6.50, 6.92),    # bunyi laras, tiada suara
    (12.00, 12.10),  # jeda sebelum "senang"
]
SRC_END = 24.0       # bunyi kuat pada 24.05
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.4
PUNCH_Y = 0.25

END = 21.14
HEAD_Y = 500         # mencangkung, kepala di bucu atas; produk mula ~y 800
LABEL_Y = 46
CAPTION_Y = 1680     # lantai kosong bawah produk
CAPTION_PILL = True  # lantai cerah → kapsyen dalam pil gelap (SHADE nampak keras)
SFX_QUIET = [(9.5, 10.3)]   # "senang"
PHOTO = dict(at=9.1, crop=(0, 720, 960, 720))
G = lambda *p: list(p)
CAPTIONS = [
    (0.90, [("Boleh", 0.05, False), ("gerak,", 0.34, True)]),
    (1.98, [("sebabnya", 1.00, False), ("bawah", 1.32, False), ("ni", 1.72, False)]),
    (3.05, [("dia", 1.98, False), ("ada", 2.12, False), ("roda.", 2.30, True)]),
    (5.05, [("Ini", 3.24, False), ("boleh", 3.54, False), ("laras.", 3.88, True)]),
    (6.86, [("Stand", 5.16, False), ("ni", 5.36, False), ("nak", 5.62, False), ("letak", 5.84, False), ("peti", 6.18, True), ("sejuk,", 6.44, True)]),
    (8.20, [("nak", 6.88, False), ("letak", 6.96, False), ("mesin", 7.30, True), ("basuh.", 7.48, True)]),
    (9.62, [("Jadinya,", 8.26, False), ("bila", 8.56, False), ("letak", 8.72, False), ("atas", 9.12, False), ("ni,", 9.40, False)]),
    (11.72, [("senang", 9.72, True), ("kita", 10.22, False), ("nak", 10.40, False), ("gerakkan", 10.58, False), ("peti", 11.04, True), ("sejuk,", 11.26, True)]),
    (13.16, [("nak", 11.76, False), ("gerakkan", 11.82, False), ("mesin", 12.32, True), ("basuh,", 12.58, True)]),
    (14.54, [("nak", 13.24, False), ("cuci", 13.34, True), ("bahagian", 13.66, False), ("bawah", 14.00, True)]),
    (16.00, [("ataupun", 14.56, False), ("bahagian", 14.92, False), ("belakang.", 15.24, True)]),
    (17.36, [("Harga", 16.14, False), ("pun", 16.30, False), ("sangat", 16.50, False), ("murah.", 16.68, True)]),
]
HOOK = dict(end=3.12, x=40, y=60, kicker="Stand peti sejuk", title="Beroda.", title_at=0.20,
            sub=[(G(("Boleh ", False), ("gerak", True)), 0.40), (G((" · ada ", False), ("roda", True)), 2.12)])
LABELS = [
]
HEADLINES = [
    (3.54, 5.06, G(("Boleh ", False), ("laras.", True))),
    (6.18, 6.84, G(("Peti ", False), ("sejuk", True), (" ✓", False))),
    (7.30, 8.24, G(("Mesin ", False), ("basuh", True), (" ✓", False))),
    (9.72, 13.10, G(("Senang ", False), ("gerak.", True))),
]
PANELS = [
    dict(start=13.20, end=17.38, label="stand ni", title=("Senang", "cuci."),
         items=[(13.70, "01", "Bahagian bawah"), (14.95, "02", "Bahagian belakang"), (16.14, "03", G(("Harga ", False), ("murah", True)))]),
]
CTA = dict(at=17.46, y=1230, kicker="SENANG GERAK", name=[G(("Stand", False)), G(("Beroda", True))],
           desc=G(("Peti sejuk · mesin basuh. ", False), ("Boleh laras", True), (".", False)),
           button="Tekan beg kuning", button_at=18.2, photo_y=600)
COVERS = [
    dict(at=18.9, y=1180, label="boleh laras", kicker="Senang gerak", name=[G(("Stand", False)), G(("Beroda", True))],
         points=[G(("Peti sejuk · ", False), ("mesin basuh", True))]),
    dict(at=3.1, y=1180, label="ada roda", kicker="Senang gerak", name=[G(("Stand", False)), G(("Beroda", True))],
         points=[G(("Peti sejuk · ", False), ("mesin basuh", True)), G(("Boleh ", False), ("laras", True))]),
]
