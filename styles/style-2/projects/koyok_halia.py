# Koyok / pelekat halia (Drive 1iwBCIesZ5yNNpEFkdZfbARz9eUNLuSwr)
# --- potongan (build.py), masa ikut video ASAL
REMOVE = [
    (0.00, 0.70),    # "aa" sebelum "sakit bahu"
    (7.53, 8.18),    # "okey, aa" sebelum "ini pelekat"
    (10.08, 10.45),  # "okey" antara "halia" dan "herba"
    (11.12, 11.86),  # "okey, aa" sebelum "dia rasa"
    (14.24, 14.54),  # "aa" sebelum "kalau"
    (17.42, 17.54),  # "okey" sebelum "sangat selesa"
]
SRC_END = 21.68
AUDIO_END = 21.00    # bunyi plastik selepas "kuning"
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}   # muka gelap di beberapa saat
END = 18.48
# --- overlay (build.py), masa ikut video SELEPAS dipotong
CAPTION_Y = 655
CAPTION_YS = [(0, 655), (9.10, 880), (10.45, 735), (11.46, 700), (12.58, 800), (13.46, 870), (14.30, 655)]  # muka turun masa kamera bergerak
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.15, [("Sakit", 0.03, ""), ("bahu,", 0.43, "box")]),
    (2.12, [("sakit", 1.19, ""), ("betis,", 1.60, "box")]),
    (4.02, [("lenguh-lenguh", 2.16, "serif"), ("badan,", 3.49, "")]),
    (5.20, [("sakit", 4.06, ""), ("tapak kaki,", 4.42, "box")]),
    (6.60, [("tampal", 5.25, "box"), ("saja", 5.65, ""), ("benda ini.", 5.95, "")]),
    (8.40, [("Ini", 6.64, ""), ("pelekat", 7.23, ""), ("halia,", 7.77, "box")]),
    (9.08, [("herba.", 8.45, "serif")]),
    (10.45, [("Dia", 9.12, ""), ("rasa", 9.40, ""), ("berangin", 9.75, "box")]),
    (11.44, [("macam tu.", 10.50, "")]),
    (12.58, [("Kalau", 11.48, ""), ("badan", 11.88, ""), ("selalu", 12.21, "")]),
    (13.46, [("berangin", 12.62, "serif"), ("ke,", 13.20, "")]),
    (14.30, [("tampal", 13.50, "box"), ("benda ini.", 13.85, "")]),
    (15.10, [("Sangat", 14.36, ""), ("selesa,", 14.75, "box")]),
    (16.12, [("sangat", 15.12, ""), ("membantu.", 15.50, "serif")]),
    (16.58, [("Berminat,", 16.15, "")]),
    (18.48, [("dapatkan", 16.60, ""), ("di", 17.05, ""), ("beg kuning.", 17.17, "serif")]),
]
HOOK = dict(start=0.15, end=3.3, text="review **pelekat halia**", x=350, y=860)
CARDS = [
    dict(kind="check", start=0.30, end=4.04, kicker="01 · SESUAI", title="Badan *lenguh*?",
         items=[("Sakit bahu", 0.50), ("Sakit betis", 1.60), ("Lenguh-lenguh badan", 2.40)]),
    dict(kind="check", start=4.04, end=6.62, kicker="02 · TAMPAL", title="Tampal *saja*",
         items=[("Sakit tapak kaki", 4.42), ("Tampal benda ini", 5.25)]),
    dict(kind="check", start=6.62, end=9.10, kicker="03 · HERBA", title="Pelekat *halia*",
         items=[("Pelekat halia", 7.77), ("Herba", 8.45)]),
    dict(kind="icon", start=9.10, end=11.46, kicker="04 · RASA", title="Rasa *berangin*", icon="wind"),
    dict(kind="check", start=11.46, end=14.34, kicker="05 · ANGIN", title="Selalu *berangin*?",
         items=[("Badan selalu berangin", 12.62), ("Tampal benda ini", 13.50)]),
]
RAIL = dict(start=0.30, end=14.34, label_x=[600, 600, 600, 124, 124],
            steps=[(0.30, "Sesuai"), (4.04, "Tampal"), (6.62, "Herba"), (9.10, "Rasa"), (11.46, "Angin")])
CTA = dict(start=14.34, button_at=16.28, button="Tekan *beg kuning*",
           items=["Pelekat halia herba", "Sangat selesa", "Sangat membantu"])
# Cover: python3 -I tools/cover/make_cover.py work/koyok_halia/raw.mp4 0.6 work/koyok_halia/cover.png --style 2 \
#   --kicker "halia · herba" --title "Pelekat *halia*" --pills "Lenguh badan,Tampal saja" --y 640
