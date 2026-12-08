# Shilajit & Tongkat Ali Liquid (Careleaf) – suplemen sachet (Drive 1Gb_k0VuogNNRgRvVCsYUQsj9Lqn2s9Ce)
REMOVE = [
    (3.70, 4.40),   # "okay"
    (8.80, 9.12),   # "eh" sebelum "packaging"
    (10.60, 11.59), # "okay. Satu" – "satu" pertama diulang, ambil "Satu kotak"
    (13.95, 18.60), # "Dan setiap sachet ni, dia 100 gram, okay" – owner minta buang ayat 100 gram
    (19.62, 20.15), # "dia" kedua ("kelebihan dia, dia dapat")
    (30.78, 31.38), # "okay"
]
SRC_END = 35.85
AUDIO_END = 35.05   # bisukan bunyi kecil selepas "beg kuning"
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 26.39
CAPTION_Y = 545   # produk dipegang paras dada/perut → caption terus bawah dagu

CAPTIONS = [
    (1.29, [("Shilajit", 0.10, "box")]),
    (3.14, [("Tongkat Ali", 1.29, "serif")]),
    (4.17, [("liquid,", 3.14, "box")]),
    (5.45, [("dia", 4.17, ""), ("dalam", 4.31, ""), ("bentuk", 4.63, ""), ("sachet,", 5.00, "box")]),
    (6.56, [("rekaan", 5.45, ""), ("terbaru.", 5.96, "serif")]),
    (8.16, [("Packaging", 6.56, "box"), ("terbaru.", 7.31, "")]),
    (9.27, [("Satu", 8.16, ""), ("kotak", 8.45, ""), ("ni,", 8.82, "")]),
    (10.33, [("sepuluh", 9.27, "box"), ("sachet.", 9.64, "")]),
    (11.80, [("Kelebihan", 10.33, "box"), ("dia", 11.10, ""), ("dapat", 11.38, "")]),
    (13.19, [("meningkatkan", 11.80, ""), ("imun", 12.85, "serif")]),
    (13.97, [("dan", 13.19, ""), ("tenaga.", 13.41, "box")]),
    (15.02, [("Terutama", 13.97, ""), ("sekali,", 14.48, "")]),
    (15.90, [("kaum", 15.02, ""), ("lelaki,", 15.32, "serif")]),
    (17.76, [("yang", 15.90, ""), ("manalah", 16.24, ""), ("selalu", 16.83, ""), ("rasa", 17.36, "")]),
    (19.13, [("kelesuan,", 17.76, "box"), ("keletihan,", 18.29, "serif")]),
    (20.76, [("kurang", 19.13, ""), ("bersemangat", 19.59, "box"), ("tu,", 20.46, "")]),
    (21.89, [("cuba", 20.76, ""), ("amalkan", 21.13, "serif"), ("benda", 21.43, ""), ("ni.", 21.73, "")]),
    (22.97, [("Harga", 21.89, ""), ("memang", 22.38, ""), ("sangat", 22.56, "")]),
    (23.70, [("berbaloi.", 22.97, "serif")]),
    (24.75, [("Berminat", 23.70, ""), ("klik", 24.30, "")]),
    (26.39, [("beg kuning", 24.75, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **Shilajit**", x=350, y=1500)  # produk paras dada/perut → hook di bawah produk

CARDS = [
    dict(kind="check", start=3.14, end=10.33, kicker="DAPAT · LIQUID", title="10 sachet *satu kotak*",
         items=[("Bentuk sachet", 5.00), ("Packaging terbaru", 6.56), ("10 sachet sekotak", 9.27)]),
    dict(kind="icon", start=10.33, end=13.97, kicker="01 · KELEBIHAN", title="Imun & *tenaga*", icon="bolt"),
    dict(kind="check", start=13.97, end=20.76, kicker="02 · SESUAI", title="Kaum *lelaki*",
         items=[("Kelesuan", 17.76), ("Keletihan", 18.29), ("Kurang bersemangat", 19.59)]),
    dict(kind="icon", start=20.76, end=21.89, kicker="03 · AMALKAN", title="Cuba *amalkan*", icon="heart"),
]
RAIL = dict(start=10.33, end=21.89, steps=[(10.33, "Imun"), (13.97, "Lelaki"), (20.76, "Amalkan")])
CTA = dict(start=21.89, button_at=24.19, button="Tekan *beg kuning*",   # video habis terus selepas "beg kuning" → CTA mula pada "Harga…"
           items=["Imun & tenaga meningkat", "Atasi lesu & letih", "Harga sangat berbaloi"])
