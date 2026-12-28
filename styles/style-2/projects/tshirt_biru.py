# T-shirt biru microfibre (Drive 1QjgVFPwA4SelwNBfDZKOtWve3B56rync)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 1.34),    # "t-shirt murah, t-shirt murah" (ulangan – kekal yang ketiga)
    (2.20, 2.78),    # "haa"
    (4.93, 6.40),    # "t-shirt microfibre" (ulangan selepas "daripada microfibre")
    (6.40, 6.88),    # "haa"
    (11.35, 12.22),  # "haa" sebelum "colour"
]
SRC_END = 25.0
TAIL = 1.2
VOICE_BOOST = [(4.74, 4.92, 8)]   # hujung "microfibre" perlahan

# --- overlay, masa ikut video SELEPAS dipotong
END = 19.37
CAPTION_Y = 545      # baju dibentang dari paras dada ke bawah – caption di dada, bawah dagu
CAPTIONS = [
    (0.82, [("T-shirt", 0.05, "box"), ("murah.", 0.40, "")]),
    (1.95, [("Ini", 0.82, ""), ("t-shirt", 1.10, ""), ("daripada", 1.60, "")]),
    (2.86, [("microfibre.", 1.95, "serif")]),
    (4.00, [("Pakai", 2.86, ""), ("kat", 3.45, ""), ("rumah,", 3.58, "box")]),
    (4.92, [("santai-santai,", 4.00, "serif")]),
    (6.24, [("jalan-jalan,", 4.92, "box"), ("untuk", 5.71, ""), ("riadah,", 5.90, "")]),
    (7.23, [("sangat", 6.24, ""), ("sesuai.", 6.68, "serif")]),
    (8.31, [("Colour", 7.23, "box"), ("memang", 7.75, "")]),
    (9.30, [("sangat", 8.31, ""), ("banyak,", 8.65, "serif")]),
    (10.96, [("ada", 9.30, ""), ("pelbagai", 9.55, ""), ("saiz.", 10.33, "box")]),
    (12.38, [("Pakai", 10.96, ""), ("sangat", 11.30, ""), ("selesa,", 11.65, "serif")]),
    (13.32, [("menyerap", 12.38, ""), ("peluh.", 12.75, "box")]),
    (14.67, [("Design pun", 13.32, ""), ("sangat", 13.85, ""), ("menarik,", 14.15, "serif")]),
    (15.82, [("sempoi", 14.67, "box"), ("saja.", 15.04, "")]),
    (16.90, [("Berminat", 15.82, "box"), ("dengan", 16.30, "")]),
    (17.97, [("t-shirt", 16.90, ""), ("murah", 17.20, ""), ("ini,", 17.50, "")]),
    (19.37, [("klik", 17.97, ""), ("beg kuning.", 18.15, "serif")]),
]
HOOK = dict(start=0.15, end=2.75, text="review **t-shirt microfibre**", x=350, y=1250)
CARDS = [
    dict(kind="check", start=2.86, end=7.23, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Santai kat rumah", 3.58), ("Jalan-jalan", 4.92), ("Riadah", 5.90)]),
    dict(kind="check", start=7.23, end=10.96, kicker="02 · PILIHAN", title="Colour & *saiz*",
         items=[("Colour sangat banyak", 8.31), ("Pelbagai saiz", 9.55)]),
    dict(kind="check", start=10.96, end=13.32, kicker="03 · SELESA", title="Sangat *selesa*",
         items=[("Selesa dipakai", 11.30), ("Menyerap peluh", 12.38)]),
    dict(kind="check", start=13.32, end=15.70, kicker="04 · DESIGN", title="Sangat *menarik*",
         items=[("Design menarik", 13.85), ("Sempoi saja", 14.67)]),
]
RAIL = dict(start=2.86, end=15.70, side="right",
            steps=[(2.86, "Sesuai"), (7.23, "Pilihan"), (10.96, "Selesa"), (13.32, "Design")])
CTA = dict(start=15.70, button_at=17.1, button="Tekan *beg kuning*",
           items=["Kain microfibre", "Selesa, serap peluh", "Banyak colour & saiz"])
