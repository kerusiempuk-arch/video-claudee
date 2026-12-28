# Boxer corak (Drive 1Ls_kGvObPUtwX9-_A4_70BWuZpBoD4s-)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 0.20),    # senyap permulaan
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
END = 17.95
CAPTION_Y = 735
CAPTION_Y_CTA = "below"
CAPTION_YS = [(0.06, 735), (0.67, 785), (1.83, 735), (3.47, 720), (4.55, 660), (5.53, 620), (6.54, 655), (7.82, 735), (8.96, 740), (9.95, 830), (11.25, 770), (12.38, 785)]   # bawah dagu, kepala turun naik

CAPTIONS = [
    (0.69, [("Ui", 0.08, ""), ("geng,", 0.34, "")]),
    (1.85, [("tengok", 0.69, ""), ("boxer", 0.97, "box"), ("ni,", 1.41, "")]),
    (3.49, [("corak", 1.85, "serif"), ("lain", 2.29, ""), ("pada", 2.61, ""), ("lain.", 2.85, "")]),
    (4.57, [("Getah", 3.49, "box"), ("pinggang", 3.83, ""), ("pun", 4.25, "")]),
    (5.55, [("memang", 4.57, ""), ("steady.", 4.85, "serif")]),
    (6.56, [("Sangat", 5.55, ""), ("selesa,", 5.81, "box")]),
    (7.84, [("dia", 6.56, ""), ("tak", 6.78, ""), ("ketat", 6.9, "serif"), ("sangat,", 7.2, "")]),
    (8.98, [("tak", 7.84, ""), ("longgar", 7.98, "serif"), ("sangat.", 8.34, "")]),
    (9.97, [("Tengok", 8.98, ""), ("kaler", 9.26, "box"), ("dia.", 9.62, "")]),
    (11.27, [("Biasa", 9.97, ""), ("boxer", 10.55, "")]),
    (12.4, [("corak", 11.27, ""), ("bukan", 11.61, ""), ("macam", 11.87, ""), ("ni.", 12.13, "")]),
    (13.76, [("Kain", 12.4, ""), ("pun", 12.72, ""), ("sangat", 13.0, ""), ("lembut,", 13.32, "box")]),
    (15.28, [("pakai", 13.76, ""), ("selesa.", 14.36, "serif")]),
    (16.72, [("Berminat", 15.28, "box"), ("dengan", 15.66, ""), ("boxer", 15.94, ""), ("ni,", 16.3, "")]),
    (17.95, [("klik", 16.72, ""), ("beg kuning.", 16.86, "serif")]),
]

HOOK = dict(start=0.15, end=3.41, text="review **boxer lelaki**", x=350, y=1500)   # bawah boxer, atas lantai

CARDS = [
    dict(kind="icon", start=3.41, end=5.48, kicker="01 · GETAH PINGGANG", title="Memang *steady*", icon="shield"),
    dict(kind="check", start=5.48, end=8.9, kicker="02 · SELESA", title="Sangat *selesa*",
         items=[("Tak ketat sangat", 6.9), ("Tak longgar sangat", 7.98)]),
    dict(kind="vs", start=8.9, end=12.39, kicker="03 · CORAK", old="Boxer biasa", new="Corak lain", new_at=11.27),
    dict(kind="check", start=12.39, end=15.2, kicker="04 · KAIN", title="Sangat *lembut*",
         items=[("Kain lembut", 13.32), ("Pakai selesa", 14.36)]),
]
RAIL = dict(start=3.41, end=15.2, side="right", steps=[(3.41, "Getah"), (5.48, "Selesa"), (8.9, "Corak"), (12.39, "Kain")])
CTA = dict(start=15.2, button_at=15.60, button="Tekan *beg kuning*",
           items=["Getah pinggang steady", "Selesa, tak ketat", "Corak lain pada lain", "Kain sangat lembut"])
