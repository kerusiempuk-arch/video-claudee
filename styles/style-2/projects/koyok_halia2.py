# Koyok / pelekat halia – video ke-2, tangan sahaja + muka masa CTA (Drive 1F3x4JO6o7RPlkxpdivp3-m2TKXolnmmb)
# --- potongan (build.py), masa ikut video ASAL
REMOVE = [
    (5.74, 6.57),    # "okey, aa" antara "halia" dan "tampal"
    (9.84, 10.29),   # "aa" sebelum "lenguh betis"
    (15.60, 16.36),  # "okey, aa" sebelum "tapak kaki"
    (18.60, 18.94),  # "aa" sebelum "rasa kebas"
    (22.03, 22.50),  # "okey" sebelum "harga"
]
SRC_END = 26.05
AUDIO_END = 25.70    # bunyi plastik selepas "kuning"
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}   # muka gelap masa CTA
END = 22.81
# --- overlay (build.py), masa ikut video SELEPAS dipotong
CAPTION_Y = 1325     # bawah pek, atas kad (tangan sahaja)
CAPTION_YS = [(0, 1325), (5.74, 470), (7.19, 1325), (12.88, 470), (14.60, 1325)]   # pek turun rendah → caption di baju, atas pek
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.28, [("Aku", 0.21, ""), ("dah", 0.42, ""), ("repeat", 0.52, "box"), ("banyak kali", 0.81, "")]),
    (2.16, [("dah", 1.31, ""), ("benda ni.", 1.50, "")]),
    (3.18, [("Sangat", 2.22, ""), ("selesa,", 2.65, "box")]),
    (4.34, [("sangat", 3.21, ""), ("membantu.", 3.54, "serif")]),
    (5.74, [("Ini", 4.40, ""), ("koyok", 4.89, ""), ("halia,", 5.28, "box")]),
    (7.18, [("tampal", 5.78, "box"), ("pada", 6.08, ""), ("bahagian", 6.45, "")]),
    (8.05, [("yang", 7.23, ""), ("kita", 7.35, ""), ("rasa", 7.60, "")]),
    (8.86, [("tak", 8.06, ""), ("selesa.", 8.25, "serif")]),
    (10.18, [("Lenguh", 8.88, ""), ("betis", 9.38, "box"), ("ke,", 9.74, "")]),
    (11.30, [("drive", 10.22, ""), ("jauh-jauh,", 10.55, "serif")]),
    (12.88, [("lenguh", 11.33, ""), ("pada", 11.84, ""), ("bahu", 12.08, "box"), ("ke,", 12.48, "")]),
    (13.98, [("sangat", 12.92, ""), ("membantu.", 13.26, "serif")]),
    (14.95, [("Tapak", 14.10, "box"), ("kaki", 14.45, "box")]),
    (15.70, [("kurang", 15.18, ""), ("selesa,", 15.48, "")]),
    (17.34, [("rasa", 15.72, ""), ("kebas-kebas", 16.20, "serif"), ("tu,", 17.14, "")]),
    (18.30, [("cuba", 17.42, ""), ("amalkan", 17.76, "")]),
    (19.24, [("tampal", 18.33, "box"), ("benda ni.", 18.80, "")]),
    (20.78, [("Harga", 19.34, ""), ("sangat", 19.76, ""), ("berbaloi,", 20.14, "box")]),
    (21.36, [("berminat,", 20.84, "")]),
    (22.81, [("dapatkan", 21.38, ""), ("di", 21.66, ""), ("beg kuning.", 21.78, "serif")]),
]
HOOK = dict(start=0.15, end=3.3, text="review **koyok halia**", x=350, y=330)   # atas pek, tak tutup nama pada pek
CARDS = [
    dict(kind="check", start=0.40, end=4.34, kicker="DAH REPEAT", title="Banyak *kali*",
         items=[("Repeat banyak kali", 0.52), ("Sangat selesa", 2.60), ("Sangat membantu", 3.50)]),
    dict(kind="check", start=4.34, end=8.84, kicker="01 · TAMPAL", title="Koyok *halia*",
         items=[("Koyok halia", 5.28), ("Tampal pada bahagian", 5.78), ("Yang rasa tak selesa", 8.06)]),
    dict(kind="check", start=8.84, end=13.98, kicker="02 · LENGUH", title="Badan *lenguh*?",
         items=[("Lenguh betis", 9.00), ("Drive jauh-jauh", 10.30), ("Lenguh pada bahu", 11.84)]),
    dict(kind="check", start=13.98, end=19.10, kicker="03 · KAKI", title="Tapak *kaki*",
         items=[("Tapak kaki", 14.20), ("Kurang selesa", 15.30), ("Cuba tampal benda ni", 18.33)]),
]
RAIL = dict(start=4.34, end=19.10, steps=[(4.34, "Tampal"), (8.84, "Lenguh"), (13.98, "Kaki")])
CTA = dict(start=19.10, button_at=20.60, button="Tekan *beg kuning*",
           items=["Koyok halia", "Sangat selesa", "Harga sangat berbaloi"])
