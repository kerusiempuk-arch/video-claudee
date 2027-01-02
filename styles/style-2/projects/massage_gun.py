# Massage gun (Drive 1sFrT0Ca8zk1VAhmE3fbZS7m1a0tE8vp1)
# Bina: python3 -I styles/style-2/build.py work/massage_gun/raw.mp4 styles/style-2/projects/massage_gun.py work/massage_gun/hf

REMOVE = [
    (0.0, 0.41),      # "haa"
    (3.47, 3.62),     # jeda
    (5.08, 5.36),     # jeda
    (6.25, 6.35),     # jeda
    (8.24, 9.47),     # "untuk," pertama (diulang)
    (12.83, 13.02),   # jeda
    (16.62, 16.73),   # jeda
    (19.88, 20.16),   # "okay"
    (22.80, 23.58),   # "okay" + gumam
    (27.40, 29.06),   # "agak, okay"
    (32.78, 33.08),   # jeda
    (36.98, 37.14),   # jeda
]
SRC_END = 39.04
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # muka gelap (backlit), baju cerah YAVG ~132
END = 32.82

# --- overlay (masa SELEPAS potong)
CAPTION_Y = 720
CAPTION_Y_CTA = "below"
CAPTION_YS = [(0, 745), (1.55, 870), (2.85, 860), (4.20, 1000), (5.10, 690), (9.0, 620),
              (10.90, 1320), (16.90, 740), (17.70, 1320), (19.55, 400), (23.35, 740), (25.90, 780),
              (27.10, 730), (28.20, 680)]
CAPTIONS = [
    (1.42, [("Lenguh-lenguh", 0.05, ""), ("bahu,", 0.85, "box")]),
    (2.74, [("lenguh", 1.59, ""), ("lengan,", 2.05, "box")]),
    (4.15, [("lenguh", 2.88, ""), ("betis,", 3.42, "box")]),
    (5.08, [("semua", 4.29, ""), ("boleh.", 4.65, "serif")]),
    (6.72, [("Ini", 5.17, ""), ("massage gun", 5.85, "serif")]),
    (9.00, [("untuk", 6.86, ""), ("kegunaan", 7.24, ""), ("persendirian.", 7.85, "box")]),
    (10.10, [("Balik", 9.12, ""), ("kerja", 9.46, "")]),
    (10.88, [("penat-penat,", 10.19, "box")]),
    (11.72, [("sambil", 10.93, ""), ("santai-santai", 11.25, "")]),
    (12.72, [("melayan anak,", 11.77, "")]),
    (13.68, [("tengok", 12.79, ""), ("TV,", 13.13, "")]),
    (15.40, [("sambil", 13.80, ""), ("rehat,", 14.16, ""), ("sambil", 14.56, ""), ("baring,", 14.91, "")]),
    (16.84, [("boleh", 15.50, ""), ("buat", 15.86, ""), ("sendiri.", 16.10, "serif")]),
    (17.70, [("Lagi", 16.96, ""), ("tekan,", 17.44, "")]),
    (18.28, [("lagi kuat", 17.76, "box")]),
    (19.45, [("dia punya", 18.30, ""), ("vibrate", 18.70, ""), ("dia.", 19.12, "")]),
    (20.38, [("Ada", 19.64, ""), ("indicator", 19.90, "")]),
    (21.42, [("untuk", 20.40, ""), ("level", 20.68, "box"), ("dia,", 21.10, "")]),
    (22.32, [("ada", 21.50, ""), ("indicator", 21.75, "")]),
    (23.28, [("untuk", 22.35, ""), ("bateri", 22.60, "box"), ("dia.", 23.00, "")]),
    (25.38, [("Kepala dia", 23.44, ""), ("ada", 24.28, ""), ("4 jenis:", 24.50, "box")]),
    (27.05, [("ini kepala", 25.44, ""), ("yang", 26.10, ""), ("bulat besar,", 26.30, "")]),
    (28.15, [("ini yang", 27.16, ""), ("tombol,", 27.52, "")]),
    (29.50, [("ini yang", 28.24, ""), ("bulat", 28.58, ""), ("banyak-banyak,", 28.92, "")]),
    (30.04, [("ini yang", 29.58, "")]),
    (30.95, [("bercabang.", 30.10, "")]),
    (31.72, [("Berminat,", 31.04, "")]),
    (32.82, [("dapatkan di", 31.74, ""), ("beg kuning.", 32.20, "serif")]),
]

HOOK = dict(start=0.12, end=1.62, text="review **massage gun**", x=330, y=890)

CARDS = [
    dict(kind="check", start=1.50, end=3.20, kicker="01 · LENGUH", title="Badan *lenguh*?",
         items=[("Lenguh bahu", 1.95), ("Lenguh lengan", 2.15)]),
    dict(kind="icon", start=5.10, end=9.00, kicker="02 · KEGUNAAN", title="Untuk *persendirian*", icon="star"),
    dict(kind="check", start=9.05, end=16.84, kicker="03 · SANTAI", title="Boleh *buat sendiri*",
         items=[("Balik kerja, penat-penat", 10.19), ("Melayan anak, tengok TV", 12.00), ("Rehat, baring", 14.20)]),
    dict(kind="icon", start=16.90, end=19.45, kicker="04 · KUASA", title="Lagi tekan, *lagi kuat*", icon="bolt"),
    dict(kind="check", start=19.55, end=23.28, kicker="05 · INDICATOR", title="Level & *bateri*",
         items=[("Indicator level", 20.68), ("Indicator bateri", 22.60)]),
    dict(kind="check", start=23.35, end=30.05, kicker="06 · KEPALA", title="Ada *4 jenis*",
         items=[("Bulat besar & tombol", 26.35), ("Bulat banyak-banyak", 28.92), ("Bercabang", 29.60)]),
]
RAIL = dict(start=1.65, end=30.05, hide=[(4.25, 5.10)], label_x=[96, 96, 740, 690, 124, 96],
            steps=[(1.65, "Lenguh"), (5.10, "Sendiri"), (9.05, "Santai"), (16.90, "Kuasa"), (19.55, "Indicator"), (23.35, "4 kepala")])
CTA = dict(start=30.08, button_at=30.60, button="Tekan *beg kuning*",
           items=["Bahu, lengan & betis", "Lagi tekan, lagi kuat", "Ada 4 jenis kepala"])
