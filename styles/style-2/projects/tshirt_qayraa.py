# T-shirt microfiber QAYRAA biru muda (Drive 1yiGe1a5VLhxnRcXTjHACBc8G68iH1U-G)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
# Cover: t=3.0, --style 2 --y 1450, 2 pil (muka, seluruh baju + tag QAYRAA nampak)
REMOVE = [
    (0.00, 0.625),   # "haa" sebelum "tengok" (0.33-0.60)
    (4.90, 5.745),   # "okey, aa" selepas "Qayraa"
    (11.20, 11.52),  # "okey" sebelum "berminat"
]
SRC_END = 13.40      # orang mula pusing keluar frame ~13.4
TAIL = 1.2
AUDIO_END = 13.36

# --- overlay, masa ikut video SELEPAS dipotong
END = 11.08
CAPTION_Y = 655
CAPTION_YS = [(0, 745), (0.78, 745), (1.60, 760), (3.35, 655), (4.05, 745), (5.60, 800), (7.08, 745), (8.28, 655)]
CAPTION_Y_CTA = "below"
CAPTIONS = [
    (0.78, [("Tengok", 0.06, ""), ("ni,", 0.33, "")]),
    (1.60, [("baju", 0.80, ""), ("t-shirt", 1.17, "box")]),
    (2.68, [("microfiber", 1.68, "serif")]),
    (4.05, [("daripada", 2.70, ""), ("Qayraa,", 3.45, "box")]),
    (5.60, [("pelbagai", 4.11, ""), ("pilihan", 4.62, ""), ("warna.", 5.19, "serif")]),
    (7.08, [("Pakai", 5.67, ""), ("sangat", 6.09, ""), ("selesa,", 6.36, "box")]),
    (8.28, [("kain", 7.14, ""), ("lembut", 7.35, "serif"), ("saja,", 7.74, "")]),
    (9.30, [("dia", 8.31, ""), ("menyerap", 8.50, ""), ("peluh.", 8.85, "box")]),
    (10.25, [("Berminat,", 9.39, "box")]),
    (11.08, [("klik", 10.32, ""), ("beg kuning.", 10.53, "serif")]),
]
HOOK = dict(start=0.10, end=1.60, text="review **t-shirt Qayraa**", x=300, y=1290)
CARDS = [
    dict(kind="check", start=1.60, end=4.05, kicker="01 · KAIN", title="T-shirt *microfiber*",
         items=[("Kain microfiber", 1.68), ("Jenama Qayraa", 3.45)]),
    dict(kind="icon", start=4.05, end=5.60, kicker="02 · WARNA", title="Pelbagai *warna*", icon="star"),
    dict(kind="check", start=5.60, end=8.28, kicker="03 · SELESA", title="Sangat *selesa*",
         items=[("Selesa dipakai", 6.36), ("Kain lembut", 7.35)]),
]
RAIL = dict(start=1.60, end=8.28, steps=[(1.60, "Microfiber"), (4.05, "Warna"), (5.60, "Selesa")])
CTA = dict(start=8.28, button_at=8.88, button="Tekan *beg kuning*",
           items=["Menyerap peluh", "Kain lembut & selesa", "Pelbagai pilihan warna"])
