# Tali ampai berlubang windproof (Drive 1urGhdndZk6LoVy2ep-QGbE7VH0bw0APb)
REMOVE = [
    (2.78, 3.30),    # "aa" sebelum "windproof"
    (10.55, 11.32),  # "ha"
    (13.45, 13.90),  # "aa" perlahan sebelum "contoh"
    (15.33, 16.62),  # "aa" / bunyi perlahan
    (16.98, 18.31),  # "aaa" selepas "bila"
    (21.38, 21.78),  # "aa" selepas "merapat" (21.23 blob = hujung "-pat", kekal)
    (25.06, 26.12),  # "okay"
]
SRC_END = 32.88
AUDIO_END = 32.45    # bisukan "yaaa" di hujung
TAIL = 1.2
END = 24.68
CAPTION_Y = 655

CAPTIONS = [
    (1.77, [("Ini", 0.30, ""), ("tali", 0.75, ""), ("ampai", 1.02, "box"), ("yang", 1.23, "")]),
    (2.69, [("dia", 1.77, ""), ("berlubang,", 2.00, "serif")]),
    (3.56, [("windproof.", 2.69, "box")]),
    (4.97, [("Kalau", 3.56, ""), ("angin", 3.80, "box"), ("pun", 4.22, ""), ("semua,", 4.40, "")]),
    (6.38, [("pakaian", 4.97, ""), ("dia", 5.15, ""), ("tetap", 5.81, "serif")]),
    (7.43, [("tergantung,", 6.38, "box")]),
    (8.27, [("tepat", 7.43, ""), ("sama,", 7.73, "")]),
    (9.24, [("dia", 8.27, ""), ("tak", 8.48, ""), ("merapat.", 8.57, "serif")]),
    (10.57, [("Kalau", 9.24, ""), ("tali", 9.50, ""), ("biasa,", 9.81, "box")]),
    (11.26, [("macam", 10.57, ""), ("ini,", 10.79, "")]),
    (12.70, [("contoh", 11.26, ""), ("kalau", 11.71, ""), ("macam", 11.95, ""), ("ini,", 12.29, "")]),
    (13.92, [("bila", 12.70, ""), ("dah", 13.05, ""), ("banyak,", 13.22, "box")]),
    (15.24, [("dia", 13.92, ""), ("akan", 14.19, ""), ("melenduk", 14.31, "serif")]),
    (15.98, [("dan", 15.24, ""), ("merapat.", 15.43, "box")]),
    (17.23, [("Bila", 15.98, ""), ("macam", 16.18, ""), ("ini,", 16.63, "")]),
    (17.89, [("pakaian", 17.23, "box")]),
    (19.02, [("susah", 17.89, ""), ("nak", 18.16, ""), ("kering.", 18.37, "serif")]),
    (20.52, [("Bahkan", 19.02, ""), ("sangat", 19.74, ""), ("murah.", 20.00, "box")]),   # "Bahkan"/"Bagan" – SAHKAN
    (21.64, [("Berminat", 20.52, ""), ("dengan", 20.98, "")]),
    (22.77, [("tali", 21.64, ""), ("berlubang", 21.90, "serif"), ("ni,", 22.33, "")]),
    (24.68, [("dapatkan", 22.77, ""), ("di", 23.10, ""), ("beg kuning", 23.20, "box"), ("ni.", 23.50, "")]),
]

HOOK = dict(start=0.15, end=2.69, text="review **tali ampai**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=2.69, end=4.97, kicker="01 · WINDPROOF", title="Tahan *angin*", icon="wind"),
    dict(kind="check", start=4.97, end=9.24, kicker="02 · TETAP", title="Tak *merapat*",
         items=[("Tetap tergantung", 6.38), ("Tepat sama", 7.43), ("Tak merapat", 8.57)]),
    dict(kind="vs", start=9.24, end=19.02, kicker="03 · TALI BIASA", old="Tali biasa", new="Berlubang", new_at=17.23),
    dict(kind="icon", start=19.02, end=20.52, kicker="04 · MURAH", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=2.69, end=20.52, steps=[(2.69, "Windproof"), (4.97, "Tetap"), (9.24, "Banding"), (19.02, "Murah")])
CTA = dict(start=20.52, button_at=22.48, button="Tekan *beg kuning*",
           items=["Tali ampai berlubang", "Windproof, tak merapat", "Sangat murah"])
