# Shilajit & Tongkat Ali Liquid (Careleaf) – suplemen sachet (Drive 1Gb_k0VuogNNRgRvVCsYUQsj9Lqn2s9Ce)
REMOVE = [
    (3.70, 4.40),   # "okay"
    (8.80, 9.12),   # "eh" sebelum "packaging"
    (10.60, 11.59), # "okay. Satu" – "satu" pertama diulang, ambil "Satu kotak"
    (16.70, 18.60), # "okay"
    (19.62, 20.15), # "dia" kedua ("kelebihan dia, dia dapat")
    (30.78, 31.38), # "okay"
]
SRC_END = 35.85
AUDIO_END = 35.05   # bisukan bunyi kecil selepas "beg kuning"
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 28.90
CAPTION_Y = 545   # produk dipegang paras dada/perut → caption terus bawah dagu

CAPTIONS = [
    (1.29, [("Shilajit", 0.10, "box")]),
    (3.14, [("Tongkat Ali", 1.29, "serif")]),
    (4.17, [("liquid,", 3.14, "box")]),
    (5.45, [("dia", 4.17, ""), ("dalam", 4.31, ""), ("bentuk", 4.63, ""), ("sachet,", 5.00, "box")]),
    (6.56, [("rekaan", 5.45, ""), ("terbaru.", 5.96, "serif")]),
    (8.16, [("Packaging", 6.56, "box"), ("terbaru.", 7.31, "")]),
    (9.27, [("Satu", 8.16, ""), ("kotak", 8.45, ""), ("ni,", 8.82, "")]),
    (10.28, [("sepuluh", 9.27, "box"), ("sachet.", 9.64, "")]),
    (11.57, [("Dan", 10.28, ""), ("setiap", 10.72, ""), ("sachet", 10.93, ""), ("ni,", 11.33, "")]),
    (12.84, [("dia", 11.57, ""), ("100 gram.", 11.79, "serif")]),
    (14.31, [("Kelebihan", 12.84, "box"), ("dia", 13.61, ""), ("dapat", 13.89, "")]),
    (15.70, [("meningkatkan", 14.31, ""), ("imun", 15.36, "serif")]),
    (16.48, [("dan", 15.70, ""), ("tenaga.", 15.92, "box")]),
    (17.53, [("Terutama", 16.48, ""), ("sekali,", 16.99, "")]),
    (18.41, [("kaum", 17.53, ""), ("lelaki,", 17.83, "serif")]),
    (20.27, [("yang", 18.41, ""), ("manalah", 18.75, ""), ("selalu", 19.34, ""), ("rasa", 19.87, "")]),
    (21.64, [("kelesuan,", 20.27, "box"), ("keletihan,", 20.80, "serif")]),
    (23.27, [("kurang", 21.64, ""), ("bersemangat", 22.10, "box"), ("tu,", 22.97, "")]),
    (24.40, [("cuba", 23.27, ""), ("amalkan", 23.64, "serif"), ("benda", 23.94, ""), ("ni.", 24.24, "")]),
    (25.48, [("Harga", 24.40, ""), ("memang", 24.89, ""), ("sangat", 25.07, "")]),
    (26.21, [("berbaloi.", 25.48, "serif")]),
    (27.26, [("Berminat", 26.21, ""), ("klik", 26.81, "")]),
    (28.90, [("beg kuning", 27.26, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **Shilajit**", x=350, y=1500)  # produk paras dada/perut → hook di bawah produk

CARDS = [
    dict(kind="check", start=3.14, end=12.84, kicker="DAPAT · LIQUID", title="10 sachet *satu kotak*",
         items=[("Bentuk sachet", 5.00), ("Packaging terbaru", 6.56), ("10 sachet sekotak", 9.27), ("100 gram setiap sachet", 11.79)]),
    dict(kind="icon", start=12.84, end=16.48, kicker="01 · KELEBIHAN", title="Imun & *tenaga*", icon="bolt"),
    dict(kind="check", start=16.48, end=23.27, kicker="02 · KAUM LELAKI", title="Kurang *bersemangat*",
         items=[("Kelesuan", 20.27), ("Keletihan", 20.80), ("Kurang bersemangat", 22.10)]),
    dict(kind="icon", start=23.27, end=24.40, kicker="03 · AMALKAN", title="Cuba *amalkan*", icon="heart"),
]
RAIL = dict(start=12.84, end=24.40, steps=[(12.84, "Imun"), (16.48, "Lelaki"), (23.27, "Amalkan")])
CTA = dict(start=24.40, button_at=26.70, button="Tekan *beg kuning*",   # video habis terus selepas "beg kuning" → CTA mula pada "Harga…"
           items=["Imun & tenaga meningkat", "Atasi lesu & letih", "Harga sangat berbaloi"])
