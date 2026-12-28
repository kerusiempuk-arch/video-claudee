# T-shirt biru (Drive 1QjgVFPwA4SelwNBfDZKOtWve3B56rync)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
# Cover: t=0.0, --style 2 --y 1300, 3 pil (muka + baju penuh nampak)
REMOVE = [
    (0.00, 6.88),    # "t-shirt murah" x3 + "ini t-shirt daripada microfibre" x2 + "haa" (owner: buang, mula dengan "Pakai")
    (11.35, 12.22),  # "haa" sebelum "colour"
]
SRC_END = 25.0
TAIL = 1.2
BRIGHTEN = {"exposure": 0.28, "shadows": 0.25, "blacks": 0.08}  # bahagian yang tinggal YAVG 103 (< 105); lembut supaya dinding & warna baju tak pudar

# --- overlay, masa ikut video SELEPAS dipotong
END = 16.57
CAPTION_Y = 545      # baju dibentang dari paras dada ke bawah – caption di dada, bawah dagu
CAPTIONS = [
    (1.20, [("Pakai", 0.06, ""), ("kat", 0.65, ""), ("rumah,", 0.78, "box")]),
    (2.12, [("santai-santai,", 1.20, "serif")]),
    (3.44, [("jalan-jalan,", 2.12, "box"), ("untuk", 2.91, ""), ("riadah,", 3.10, "")]),
    (4.43, [("sangat", 3.44, ""), ("sesuai.", 3.88, "serif")]),
    (5.51, [("Colour", 4.43, "box"), ("memang", 4.95, "")]),
    (6.50, [("sangat", 5.51, ""), ("banyak,", 5.85, "serif")]),
    (8.16, [("ada", 6.50, ""), ("pelbagai", 6.75, ""), ("saiz.", 7.53, "box")]),
    (9.58, [("Pakai", 8.16, ""), ("sangat", 8.50, ""), ("selesa,", 8.85, "serif")]),
    (10.52, [("menyerap", 9.58, ""), ("peluh.", 9.95, "box")]),
    (11.87, [("Design pun", 10.52, ""), ("sangat", 11.05, ""), ("menarik,", 11.35, "serif")]),
    (13.02, [("sempoi", 11.87, "box"), ("saja.", 12.24, "")]),
    (14.10, [("Berminat", 13.02, "box"), ("dengan", 13.50, "")]),
    (15.17, [("t-shirt", 14.10, ""), ("murah", 14.40, ""), ("ini,", 14.70, "")]),
    (16.57, [("klik", 15.17, ""), ("beg kuning.", 15.35, "serif")]),
]
HOOK = dict(start=0.10, end=2.60, text="review **t-shirt biru**", x=350, y=1250)
CARDS = [
    dict(kind="check", start=0.10, end=4.43, kicker="01 · SESUAI", title="Sangat *sesuai*",
         items=[("Santai kat rumah", 0.78), ("Jalan-jalan", 2.12), ("Riadah", 3.10)]),
    dict(kind="check", start=4.43, end=8.16, kicker="02 · PILIHAN", title="Colour & *saiz*",
         items=[("Colour sangat banyak", 5.51), ("Pelbagai saiz", 6.75)]),
    dict(kind="check", start=8.16, end=10.52, kicker="03 · SELESA", title="Sangat *selesa*",
         items=[("Selesa dipakai", 8.50), ("Menyerap peluh", 9.58)]),
    dict(kind="check", start=10.52, end=12.90, kicker="04 · DESIGN", title="Sangat *menarik*",
         items=[("Design menarik", 11.05), ("Sempoi saja", 11.87)]),
]
RAIL = dict(start=0.10, end=12.90, side="right",
            steps=[(0.10, "Sesuai"), (4.43, "Pilihan"), (8.16, "Selesa"), (10.52, "Design")])
CTA = dict(start=12.90, button_at=14.30, button="Tekan *beg kuning*",
           items=["Selesa, serap peluh", "Design menarik", "Banyak colour & saiz"])
