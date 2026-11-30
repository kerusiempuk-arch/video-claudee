# Kit DIY sabun basuh Cozy (Drive 1l4I6slVE3LAxeLgq312eKHdS1rwDfARO)
REMOVE = [
    (0.0, 0.50),    # senyap awal
    (2.65, 4.12),   # "Aa, okay. Aa,"
    (9.14, 10.33),  # "aa"
    (10.95, 12.03), # "untuk," pertama (diulang)
    (13.36, 14.30), # "okay. Aa,"
    (15.16, 16.52), # "aa, okay. Aa,"
    (18.20, 18.45), # "ya"
    (21.45, 21.84), # "aa"
    (24.22, 25.05), # "okay."
]
SRC_END = 29.88
TAIL = 1.2

END = 21.62
CAPTION_Y = 655

CAPTIONS = [
    (2.03, [("Laundry", 0.09, ""), ("detergent", 0.67, "box"), ("DIY kit,", 1.44, "serif")]),
    (3.53, [("siap", 2.03, ""), ("belakang", 2.30, ""), ("ni,", 3.18, "")]),
    (4.93, [("siap", 3.53, ""), ("bagi", 3.87, ""), ("panduan", 4.28, "box")]),
    (6.20, [("cara", 4.93, ""), ("kita", 5.21, ""), ("nak", 5.54, ""), ("buat.", 5.78, "serif")]),
    (7.40, [("Ini", 6.20, ""), ("adalah", 6.44, ""), ("sabun", 6.92, "box")]),
    (9.00, [("untuk", 7.40, ""), ("basuh", 7.80, ""), ("pakaian", 8.28, "box")]),
    (10.00, [("daripada", 9.00, ""), ("Cozy.", 9.63, "serif")]),
    (11.70, [("Nak", 10.00, ""), ("buat", 10.25, ""), ("sangat", 10.67, ""), ("senang.", 11.10, "box")]),
    (12.97, [("Kita", 11.70, ""), ("ikut", 11.97, ""), ("panduan", 12.37, "box"), ("yang", 12.73, "")]),
    (14.70, [("diberi", 12.97, ""), ("kat", 13.36, ""), ("belakang", 13.73, ""), ("ni sahaja.", 14.09, "")]),
    (16.25, [("Semua", 14.70, ""), ("segala", 15.05, ""), ("bahan-bahan", 15.55, "box")]),
    (17.10, [("sudah", 16.25, ""), ("diberi.", 16.73, "serif")]),
    (18.28, [("Dengan", 17.10, ""), ("adanya", 17.54, ""), ("ni,", 17.77, ""), ("dapat", 17.96, "")]),
    (19.30, [("menjimatkan", 18.28, ""), ("kos.", 19.13, "box")]),
    (20.10, [("Berminat,", 19.30, "")]),
    (21.62, [("dapatkan", 20.10, ""), ("di", 20.66, ""), ("beg kuning.", 20.81, "serif")]),
]

HOOK = dict(start=0.15, end=2.6, text="review **sabun DIY**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=2.03, end=6.20, kicker="01 · PANDUAN", title="Siap *panduan*", icon="tag"),
    dict(kind="icon", start=6.20, end=10.00, kicker="02 · COZY", title="Basuh *pakaian*", icon="heart"),
    dict(kind="check", start=10.00, end=14.70, kicker="03 · SENANG", title="Sangat *senang*",
         items=[("Senang buat", 11.10), ("Ikut panduan", 12.37)]),
    dict(kind="check", start=14.70, end=17.10, kicker="04 · LENGKAP", title="Bahan *lengkap*",
         items=[("Semua bahan diberi", 16.25)]),
    dict(kind="icon", start=17.10, end=18.60, kicker="JIMAT", title="Jimat *kos*", icon="star"),
]
RAIL = dict(start=2.03, end=17.10, steps=[(2.03, "Panduan"), (6.20, "Pakaian"), (10.00, "Senang"), (14.70, "Lengkap")])
CTA = dict(start=18.60, button_at=20.10, button="Tekan *beg kuning*",
           items=["Siap panduan", "Sangat senang", "Bahan lengkap", "Jimat kos"])
