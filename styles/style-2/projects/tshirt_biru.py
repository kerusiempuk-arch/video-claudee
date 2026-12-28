# T-shirt biru (Drive 1QjgVFPwA4SelwNBfDZKOtWve3B56rync)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 1.34),    # "t-shirt murah, t-shirt murah" (ulangan – kekal yang ketiga)
    (2.10, 6.88),    # "haa, ini t-shirt daripada microfibre, t-shirt microfibre, haa" (owner: buang)
    (11.35, 12.22),  # "haa" sebelum "colour"
]
SRC_END = 25.0
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 17.32
CAPTION_Y = 545      # baju dibentang dari paras dada ke bawah – caption di dada, bawah dagu
CAPTIONS = [
    (0.80, [("T-shirt", 0.05, "box"), ("murah.", 0.40, "")]),
    (1.95, [("Pakai", 0.81, ""), ("kat", 1.40, ""), ("rumah,", 1.53, "box")]),
    (2.87, [("santai-santai,", 1.95, "serif")]),
    (4.19, [("jalan-jalan,", 2.87, "box"), ("untuk", 3.66, ""), ("riadah,", 3.85, "")]),
    (5.18, [("sangat", 4.19, ""), ("sesuai.", 4.63, "serif")]),
    (6.26, [("Colour", 5.18, "box"), ("memang", 5.70, "")]),
    (7.25, [("sangat", 6.26, ""), ("banyak,", 6.60, "serif")]),
    (8.91, [("ada", 7.25, ""), ("pelbagai", 7.50, ""), ("saiz.", 8.28, "box")]),
    (10.33, [("Pakai", 8.91, ""), ("sangat", 9.25, ""), ("selesa,", 9.60, "serif")]),
    (11.27, [("menyerap", 10.33, ""), ("peluh.", 10.70, "box")]),
    (12.62, [("Design pun", 11.27, ""), ("sangat", 11.80, ""), ("menarik,", 12.10, "serif")]),
    (13.77, [("sempoi", 12.62, "box"), ("saja.", 12.99, "")]),
    (14.85, [("Berminat", 13.77, "box"), ("dengan", 14.25, "")]),
    (15.92, [("t-shirt", 14.85, ""), ("murah", 15.15, ""), ("ini,", 15.45, "")]),
    (17.32, [("klik", 15.92, ""), ("beg kuning.", 16.10, "serif")]),
]
HOOK = dict(start=0.10, end=2.60, text="review **t-shirt biru**", x=350, y=1250)
CARDS = [
    dict(kind="check", start=0.81, end=5.18, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Santai kat rumah", 1.53), ("Jalan-jalan", 2.87), ("Riadah", 3.85)]),
    dict(kind="check", start=5.18, end=8.91, kicker="02 · PILIHAN", title="Colour & *saiz*",
         items=[("Colour sangat banyak", 6.26), ("Pelbagai saiz", 7.50)]),
    dict(kind="check", start=8.91, end=11.27, kicker="03 · SELESA", title="Sangat *selesa*",
         items=[("Selesa dipakai", 9.25), ("Menyerap peluh", 10.33)]),
    dict(kind="check", start=11.27, end=13.65, kicker="04 · DESIGN", title="Sangat *menarik*",
         items=[("Design menarik", 11.80), ("Sempoi saja", 12.62)]),
]
RAIL = dict(start=0.81, end=13.65, side="right",
            steps=[(0.81, "Sesuai"), (5.18, "Pilihan"), (8.91, "Selesa"), (11.27, "Design")])
CTA = dict(start=13.65, button_at=15.05, button="Tekan *beg kuning*",
           items=["Selesa, serap peluh", "Design menarik", "Banyak colour & saiz"])
