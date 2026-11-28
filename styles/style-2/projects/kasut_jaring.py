# Kasut kain jaring tapak getah (Drive 12nYVeOH7TsBZ-3rZFqZtsTWmxqDIgoAj)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 0.32),   # "aa"
    (2.00, 3.46),   # "okey. aa"
    (4.92, 5.36),   # gagap "dia,"
    (6.10, 6.48),   # "aa"
    (7.60, 8.70),   # "okey. aa" (8.74 = "ta"-pak)
    (22.30, 23.24), # "okey. aa"
]
SRC_END = 33.1
TAIL = 0.7
# --- overlay, masa ikut video SELEPAS dipotong
END = 22.66
CAPTION_Y = 655

CAPTIONS = [
    (0.84, [("Tengok", 0.00, ""), ("kasut", 0.34, "box")]),
    (1.80, [("lain", 0.84, ""), ("daripada", 1.08, ""), ("lain.", 1.36, "serif")]),
    (2.76, [("Bahagian", 1.80, ""), ("cover", 2.38, "box")]),
    (3.54, [("dia", 2.76, ""), ("berlubang.", 3.04, "serif")]),
    (4.86, [("Tengok,", 3.54, ""), ("ini", 3.94, ""), ("pun", 4.10, ""), ("sama.", 4.26, "")]),
    (6.30, [("Tapak", 4.86, ""), ("dia", 5.22, ""), ("bergetah,", 5.64, "box")]),
    (7.58, [("anti-slip.", 6.30, "serif")]),
    (8.46, [("Jalan", 7.02, ""), ("kat", 7.58, ""), ("tempat", 7.62, ""), ("basah,", 7.94, "box")]),
    (9.44, [("dia", 8.46, ""), ("tak", 8.56, ""), ("licin.", 8.72, "serif")]),
    (10.30, [("Bahagian", 9.44, ""), ("dalam,", 9.60, "")]),
    (11.20, [("dia", 10.04, ""), ("ada", 10.30, ""), ("span.", 10.48, "box")]),
    (12.40, [("Ini", 11.20, ""), ("kita", 11.32, ""), ("boleh", 11.68, ""), ("buka", 11.86, "serif")]),
    (13.06, [("pek", 12.40, ""), ("dia.", 12.62, "")]),
    (13.92, [("Kalau", 13.06, ""), ("kotor,", 13.28, "box")]),
    (14.70, [("boleh", 13.92, ""), ("basuh.", 14.00, "serif")]),
    (15.42, [("Kasut", 14.70, ""), ("ini", 14.96, "")]),
    (16.92, [("ada", 15.42, ""), ("pelbagai", 15.82, ""), ("warna,", 16.20, "box")]),
    (18.28, [("ada", 16.92, ""), ("pelbagai", 17.02, ""), ("saiz.", 17.40, "serif")]),
    (19.52, [("Berminat", 18.28, ""), ("dengan", 18.70, "")]),
    (20.50, [("kasut", 19.52, ""), ("yang", 20.06, ""), ("sangat", 20.24, "")]),
    (21.32, [("selesa", 20.50, "box"), ("ini,", 20.86, "")]),
    (22.66, [("dapatkan", 21.32, ""), ("di", 21.62, ""), ("beg kuning", 21.76, "serif")]),
]

HOOK = dict(start=0.15, end=1.80, text="review **kasut bernafas**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=1.80, end=4.86, kicker="01 · COVER", title="Cover *berlubang*", icon="wind"),
    dict(kind="check", start=4.86, end=9.44, kicker="02 · TAPAK", title="Tapak *bergetah*",
         items=[("Anti-slip", 6.30), ("Tak licin di tempat basah", 8.72)]),
    dict(kind="check", start=9.44, end=14.70, kicker="03 · BAHAGIAN DALAM", title="Ada *span*",
         items=[("Boleh buka", 11.86), ("Boleh basuh", 14.00)]),
    dict(kind="check", start=14.70, end=18.28, kicker="PILIHAN", title="Warna & *saiz*",
         items=[("Pelbagai warna", 16.20), ("Pelbagai saiz", 17.40)]),
]
RAIL = dict(start=1.80, end=18.28, steps=[(1.80, "Cover"), (4.86, "Anti-slip"), (9.44, "Span"), (14.70, "Pilihan")])
CTA = dict(start=18.28, button_at=19.52, button="Tekan *beg kuning*",
           items=["Cover berlubang", "Tapak anti-slip", "Span boleh buka & basuh", "Pelbagai warna & saiz"])
