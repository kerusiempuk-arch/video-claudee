# Boxer corak (Drive 1Ls_kGvObPUtwX9-_A4_70BWuZpBoD4s-)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 0.50),    # "Ui" (owner: buang "ui", kekal "geng")
    (0.86, 1.25),    # "aa" sebelum "tengok"
    (5.40, 5.745),    # "aa" sebelum "memang"
    (8.20, 8.475),   # "aa" sebelum "dia"
    (10.95, 12.05),  # "aa" bersendirian
    (13.20, 13.60),  # "aa" sebelum "biasa"
    (14.90, 15.20),  # bunyi klik dalam jeda
    (16.45, 16.655), # gagap "ke-" sebelum "kain"
]
SRC_END = 22.35
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 17.65
CAPTION_Y = 735
CAPTION_Y_CTA = "below"
CAPTION_YS = [(0.02, 785), (1.53, 735), (3.17, 720), (4.25, 660), (5.23, 620), (6.24, 655), (7.52, 735), (8.66, 740), (9.65, 830), (10.95, 770), (12.08, 785)]   # bawah dagu, kepala turun naik

CAPTIONS = [
    (1.55, [("Geng,", 0.04, ""), ("tengok", 0.39, ""), ("boxer", 0.67, "box"), ("ni,", 1.11, "")]),
    (3.19, [("corak", 1.55, "serif"), ("lain", 1.99, ""), ("pada", 2.31, ""), ("lain.", 2.55, "")]),
    (4.27, [("Getah", 3.19, "box"), ("pinggang", 3.53, ""), ("pun", 3.95, "")]),
    (5.25, [("memang", 4.27, ""), ("steady.", 4.55, "serif")]),
    (6.26, [("Sangat", 5.25, ""), ("selesa,", 5.51, "box")]),
    (7.54, [("dia", 6.26, ""), ("tak", 6.48, ""), ("ketat", 6.6, "serif"), ("sangat,", 6.9, "")]),
    (8.68, [("tak", 7.54, ""), ("longgar", 7.68, "serif"), ("sangat.", 8.04, "")]),
    (9.67, [("Tengok", 8.68, ""), ("kaler", 8.96, "box"), ("dia.", 9.32, "")]),
    (10.97, [("Biasa", 9.67, ""), ("boxer", 10.25, "")]),
    (12.1, [("corak", 10.97, ""), ("bukan", 11.31, ""), ("macam", 11.57, ""), ("ni.", 11.83, "")]),
    (13.46, [("Kain", 12.1, ""), ("pun", 12.42, ""), ("sangat", 12.7, ""), ("lembut,", 13.02, "box")]),
    (14.98, [("pakai", 13.46, ""), ("selesa.", 14.06, "serif")]),
    (16.42, [("Berminat", 14.98, "box"), ("dengan", 15.36, ""), ("boxer", 15.64, ""), ("ni,", 16.0, "")]),
    (17.65, [("klik", 16.42, ""), ("beg kuning.", 16.56, "serif")]),
]

HOOK = dict(start=0.15, end=3.11, text="review **boxer lelaki**", x=350, y=1500)   # bawah boxer, atas lantai

CARDS = [
    dict(kind="icon", start=3.11, end=5.18, kicker="01 · GETAH PINGGANG", title="Memang *steady*", icon="shield"),
    dict(kind="check", start=5.18, end=8.6, kicker="02 · SELESA", title="Sangat *selesa*",
         items=[("Tak ketat sangat", 6.6), ("Tak longgar sangat", 7.68)]),
    dict(kind="vs", start=8.6, end=12.09, kicker="03 · CORAK", old="Boxer biasa", new="Corak lain", new_at=10.97),
    dict(kind="check", start=12.09, end=14.9, kicker="04 · KAIN", title="Sangat *lembut*",
         items=[("Kain lembut", 13.02), ("Pakai selesa", 14.06)]),
]
RAIL = dict(start=3.11, end=14.9, side="right", steps=[(3.11, "Getah"), (5.18, "Selesa"), (8.6, "Corak"), (12.09, "Kain")])
CTA = dict(start=14.9, button_at=15.30, button="Tekan *beg kuning*",
           items=["Getah pinggang steady", "Selesa, tak ketat", "Corak lain pada lain", "Kain sangat lembut"])
# Cover: make_cover.py <raw> 3.24 --style 2 --kicker "getah steady · selesa" --title "Boxer *lelaki*" --pills "Tak ketat sangat,Kain lembut,Corak lain" --y 1450
