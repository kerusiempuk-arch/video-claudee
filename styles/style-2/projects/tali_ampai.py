# Tali ampai berlubang windproof (Drive 1urGhdndZk6LoVy2ep-QGbE7VH0bw0APb)
REMOVE = [
    (0.00, 0.59),    # "ok" di awal (owner: buang "k" di awal)
    (2.78, 3.30),    # "aa" sebelum "windproof"
    (10.55, 11.32),  # "ha"
    (12.53, 13.90),  # "macam ini" yang pertama + "aa" (owner: buang)
    (15.33, 16.62),  # "aa" / bunyi perlahan
    (16.98, 18.31),  # "aaa" selepas "bila"
    (21.38, 21.78),  # "aa" selepas "merapat" (21.23 blob = hujung "-pat", kekal)
    (25.06, 26.12),  # "okay"
]
SRC_END = 32.88
AUDIO_END = 31.84    # bisukan "ni/yaaa" di hujung (31.52–31.79 = "-ning", kekal)
TAIL = 1.2
END = 23.39
CAPTION_Y = 655

CAPTIONS = [
    (1.30, [("Ini", 0.00, ""), ("tali", 0.28, ""), ("ampai", 0.55, "box"), ("yang", 0.76, "")]),
    (2.22, [("dia", 1.30, ""), ("berlubang,", 1.53, "serif")]),
    (3.09, [("windproof.", 2.22, "box")]),
    (4.50, [("Kalau", 3.09, ""), ("angin", 3.33, "box"), ("pun", 3.75, ""), ("semua,", 3.93, "")]),
    (5.91, [("pakaian", 4.50, ""), ("dia", 4.68, ""), ("tetap", 5.34, "serif")]),
    (6.96, [("tergantung,", 5.91, "box")]),
    (7.80, [("tepat", 6.96, ""), ("sama,", 7.26, "")]),
    (8.77, [("dia", 7.80, ""), ("tak", 8.01, ""), ("merapat.", 8.10, "serif")]),
    (9.97, [("Kalau", 8.77, ""), ("tali", 9.03, ""), ("biasa,", 9.34, "box")]),
    (11.41, [("contoh", 9.97, ""), ("kalau", 10.42, ""), ("macam", 10.66, ""), ("ini,", 11.00, "")]),
    (12.63, [("bila", 11.41, ""), ("dah", 11.76, ""), ("banyak,", 11.93, "box")]),
    (13.95, [("dia", 12.63, ""), ("akan", 12.90, ""), ("melenduk", 13.02, "serif")]),
    (14.69, [("dan", 13.95, ""), ("merapat.", 14.14, "box")]),
    (15.94, [("Bila", 14.69, ""), ("macam", 14.89, ""), ("ini,", 15.34, "")]),
    (16.60, [("pakaian", 15.94, "box")]),
    (17.73, [("susah", 16.60, ""), ("nak", 16.87, ""), ("kering.", 17.08, "serif")]),
    (19.23, [("Barang", 17.73, ""), ("sangat", 18.45, ""), ("murah.", 18.71, "box")]),   # owner: "barang sangat murah"
    (20.35, [("Berminat", 19.23, ""), ("dengan", 19.69, "")]),
    (21.48, [("tali", 20.35, ""), ("berlubang", 20.61, "serif"), ("ni,", 21.04, "")]),
    (23.39, [("dapatkan", 21.48, ""), ("di", 21.69, ""), ("beg kuning.", 21.81, "box")]),
]

HOOK = dict(start=0.15, end=2.22, text="review **tali ampai**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=2.22, end=4.50, kicker="01 · WINDPROOF", title="Tahan *angin*", icon="wind"),
    dict(kind="check", start=4.50, end=8.77, kicker="02 · TETAP", title="Tak *merapat*",
         items=[("Tetap tergantung", 5.91), ("Tepat sama", 6.96), ("Tak merapat", 8.10)]),
    dict(kind="vs", start=8.77, end=17.73, kicker="03 · TALI BIASA", old="Tali biasa", new="Berlubang", new_at=15.94),
    dict(kind="icon", start=17.73, end=19.23, kicker="04 · MURAH", title="Sangat *murah*", icon="tag"),
]
RAIL = dict(start=2.22, end=19.23, steps=[(2.22, "Windproof"), (4.50, "Tetap"), (8.77, "Banding"), (17.73, "Murah")])
CTA = dict(start=19.23, button_at=21.19, button="Tekan *beg kuning*",
           items=["Tali ampai berlubang", "Windproof, tak merapat", "Sangat murah"])
