# T-shirt hitam (Drive 1AE4iK59D4eEdnW3rE8DyVzivScviB6jj)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (0.00, 0.50),   # "Aa"
    (2.45, 3.56),   # "okey, selesa" selepas "hitam" (ulangan – kekal "sangat selesa")
    (5.95, 6.32),   # "okey" selepas "tak panas"
    (7.20, 8.06),   # "okey, aa" selepas "sejuk sahaja"
]
SRC_END = 16.1
TAIL = 1.2
AUDIO_END = 15.48    # "kuning" habis 15.46 ("ni" melekat rapat, tiada jeda) – owner: kuning mesti habis disebut

# --- overlay, masa ikut video SELEPAS dipotong
END = 12.62
CAPTION_Y = 655

CAPTIONS = [
    (1.15, [("Baju", 0.06, ""), ("t-shirt", 0.50, "box")]),
    (2.00, [("warna", 1.15, ""), ("hitam,", 1.66, "serif")]),
    (3.62, [("sangat", 2.00, ""), ("selesa", 2.45, "box"), ("dipakai,", 2.98, "")]),
    (4.43, [("tak", 3.62, ""), ("panas,", 3.85, "box")]),
    (5.27, [("sejuk", 4.43, "serif"), ("sahaja.", 4.79, "")]),
    (6.71, [("Pakai", 5.27, ""), ("santai-santai,", 5.50, "box")]),
    (7.46, [("healing-healing,", 6.71, "serif")]),
    (8.98, [("lepak", 7.46, ""), ("sama", 7.80, ""), ("kawan-kawan,", 8.00, "box")]),
    (10.11, [("sangat", 8.98, ""), ("sesuai.", 9.45, "serif")]),
    (10.72, [("Apa", 10.11, ""), ("lagi,", 10.24, "")]),
    (11.39, [("berminat,", 10.72, "box")]),
    (12.62, [("klik", 11.39, ""), ("beg kuning.", 11.56, "serif")]),
]

HOOK = dict(start=0.15, end=2.0, text="review **t-shirt hitam**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.00, end=5.27, kicker="01 · SELESA", title="Sangat *selesa*",
         items=[("Selesa dipakai", 2.45), ("Tak panas", 3.85), ("Sejuk sahaja", 4.43)]),
    dict(kind="check", start=5.27, end=10.11, kicker="02 · SESUAI", title="Pakai *santai*",
         items=[("Santai-santai", 5.50), ("Healing", 6.71), ("Lepak sama kawan", 8.00)]),
]
RAIL = dict(start=2.00, end=10.11, steps=[(2.00, "Selesa"), (5.27, "Santai")])
CTA = dict(start=10.11, button_at=10.42, button="Tekan *beg kuning*",
           items=["Selesa dipakai", "Tak panas, sejuk", "Sesuai untuk santai"])
