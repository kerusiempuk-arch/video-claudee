# Koyok / pelekat halia – video ke-2, tangan sahaja + muka masa CTA (Drive 1F3x4JO6o7RPlkxpdivp3-m2TKXolnmmb)
# --- potongan (build.py), masa ikut video ASAL
REMOVE = [
    (5.74, 6.57),    # "okey, aa" antara "halia" dan "tampal"
    (9.84, 10.29),   # "aa" sebelum "lenguh betis"
    (15.60, 16.36),  # "okey, aa" sebelum "tapak kaki"
    (18.60, 20.10),  # "aa, rasa kebas-kebas tu" (dakwaan kesihatan, owner: buang)
    (22.03, 22.50),  # "okey" sebelum "harga"
]
SRC_END = 26.05
AUDIO_END = 25.70    # bunyi plastik selepas "kuning"
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}   # muka gelap masa CTA
END = 21.65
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
    (7.18, [("tampal", 5.78, "box"), ("pada", 6.28, ""), ("bahagian", 6.52, "")]),
    (8.05, [("yang", 7.23, ""), ("kita", 7.35, ""), ("rasa", 7.60, "")]),
    (8.86, [("tak", 8.06, ""), ("selesa.", 8.25, "serif")]),
    (10.18, [("Lenguh", 8.88, ""), ("betis", 9.38, "box"), ("ke,", 9.74, "")]),
    (11.30, [("drive", 10.22, ""), ("jauh-jauh,", 10.55, "serif")]),
    (12.88, [("lenguh", 11.33, ""), ("pada", 11.84, ""), ("bahu", 12.08, "box"), ("ke,", 12.48, "")]),
    (13.98, [("sangat", 12.92, ""), ("membantu.", 13.26, "serif")]),
    (14.95, [("Tapak", 14.10, "box"), ("kaki", 14.45, "box")]),
    (16.20, [("kurang", 15.18, ""), ("selesa,", 15.48, "")]),
    (17.00, [("cuba", 16.29, ""), ("amalkan", 16.60, "")]),
    (18.08, [("tampal", 17.00, "box"), ("benda ni.", 17.44, "")]),
    (19.64, [("Harga", 18.20, ""), ("sangat", 18.62, ""), ("berbaloi,", 18.96, "box")]),
    (20.20, [("berminat,", 19.68, "")]),
    (21.65, [("dapatkan", 20.22, ""), ("di", 20.50, ""), ("beg kuning.", 20.62, "serif")]),
]
HOOK = dict(start=0.15, end=3.3, text="review **koyok halia**", x=350, y=330)   # atas pek, tak tutup nama pada pek
CARDS = [
    dict(kind="check", start=0.40, end=4.34, kicker="DAH REPEAT", title="Banyak *kali*",
         items=[("Repeat banyak kali", 0.52), ("Sangat selesa", 2.60), ("Sangat membantu", 3.50)]),
    dict(kind="check", start=4.34, end=8.84, kicker="01 · TAMPAL", title="Koyok *halia*",
         items=[("Koyok halia", 5.28), ("Tampal pada bahagian", 5.78), ("Yang rasa tak selesa", 8.06)]),
    dict(kind="check", start=8.84, end=13.98, kicker="02 · LENGUH", title="Badan *lenguh*?",
         items=[("Lenguh betis", 9.00), ("Drive jauh-jauh", 10.30), ("Lenguh pada bahu", 11.84)]),
    dict(kind="check", start=13.98, end=17.94, kicker="03 · KAKI", title="Tapak *kaki*",
         items=[("Tapak kaki", 14.20), ("Kurang selesa", 15.30), ("Cuba tampal benda ni", 17.00)]),
]
RAIL = dict(start=4.34, end=17.94, steps=[(4.34, "Tampal"), (8.84, "Lenguh"), (13.98, "Kaki")])
CTA = dict(start=17.94, button_at=19.44, button="Tekan *beg kuning*",
           items=["Koyok halia", "Sangat selesa", "Harga sangat berbaloi"])
# Cover: python3 -I tools/cover/make_cover.py work/koyok_halia2/raw.mp4 25.2 work/koyok_halia2/cover.png --style 2 \
#   --kicker "sangat selesa" --title "Koyok *halia*" --pills "Lenguh betis,Lenguh bahu" --y 540 --bright 0.12
