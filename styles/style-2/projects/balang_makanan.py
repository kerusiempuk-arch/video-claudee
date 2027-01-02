# Balang makanan kedap udara (Drive 1_CXGI-MaxdhMxSWPS00FWtAAm_M2yWwO)
REMOVE = [
    (1.25, 1.44),    # "aa" melekat depan "kedap udara"
    (11.20, 12.17),  # "okey" selepas "macam diamond macam tu" + "aa" depan "kedap udara"
    (14.28, 14.74),  # "okey" selepas "semut pun tak masuk"
]
SRC_END = 19.0
TAIL = 1.2
AUDIO_END = 18.60    # bunyi balang selepas "beg kuning"
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # muka gelap (cahaya belakang), balang jernih + baju cerah
END = 16.64
CAPTION_Y = 655
CAPTION_YS = [(0, 890), (1.15, 800), (2.40, 700), (4.0, 655)]  # kamera turun: dagu ~810 -> ~500 px

CAPTIONS = [
    (1.17, [("Balang", 0.21, ""), ("makanan", 0.55, "box")]),
    (2.15, [("kedap", 1.25, ""), ("udara,", 1.56, "box")]),
    (3.10, [("sangat", 2.45, ""), ("menarik", 2.75, "serif")]),
    (3.90, [("desain", 3.15, ""), ("dia.", 3.62, "")]),
    (5.18, [("Warna", 4.12, ""), ("jernih", 4.42, "box"), ("macam ni,", 4.78, "")]),
    (5.92, [("daripada", 5.24, ""), ("luar", 5.60, "box")]),
    (6.80, [("kita", 5.94, ""), ("boleh", 6.08, ""), ("nampak.", 6.35, "")]),
    (7.72, [("Tombol", 6.96, ""), ("pemegang", 7.36, "box")]),
    (8.82, [("dia pun", 7.76, ""), ("sangat", 8.10, ""), ("cantik,", 8.40, "serif")]),
    (9.58, [("macam", 8.92, ""), ("diamond", 9.24, "box")]),
    (10.24, [("macam", 9.62, ""), ("tu.", 10.03, "")]),
    (11.20, [("Kedap", 10.34, ""), ("udara,", 10.62, "box")]),
    (12.38, [("semut", 11.26, "box"), ("pun", 11.66, ""), ("tak", 11.81, ""), ("masuk.", 11.93, "")]),
    (13.80, [("Makanan", 12.46, ""), ("lebih", 12.83, ""), ("tahan lama,", 13.10, "box")]),
    (14.64, [("lebih", 13.89, ""), ("selamat.", 14.12, "serif")]),
    (15.16, [("Berminat,", 14.71, "")]),
    (16.64, [("dapatkan", 15.20, ""), ("di", 15.52, ""), ("beg kuning.", 15.64, "serif")]),
]
HOOK = dict(start=0.15, end=2.15, text="review **balang makanan**", x=540, y=330)  # pokok di kanan kepala

CARDS = [
    dict(kind="icon", start=2.40, end=4.05, icon="star", kicker="01 · DESAIN", title="Sangat *menarik*"),
    dict(kind="check", start=4.10, end=6.88, kicker="02 · JERNIH", title="Warna *jernih*",
         items=[("Warna jernih", 4.42), ("Nampak daripada luar", 5.60)]),
    dict(kind="check", start=6.93, end=10.22, kicker="03 · PEMEGANG", title="Sangat *cantik*",
         items=[("Tombol pemegang", 6.96), ("Macam diamond", 9.24)]),
    dict(kind="check", start=10.28, end=12.40, kicker="04 · KEDAP", title="Kedap *udara*",
         items=[("Kedap udara", 10.34), ("Semut pun tak masuk", 11.26)]),
]
RAIL = dict(start=2.40, end=12.40, side="right",
            steps=[(2.40, "Desain"), (4.10, "Jernih"), (6.93, "Pemegang"), (10.28, "Kedap")])
CTA = dict(start=12.43, button_at=14.44, button="Tekan *beg kuning*",
           items=["Kedap udara", "Makanan tahan lama", "Lebih selamat"])
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 18.0 work/v1/cover.png --style 2 --kicker "kedap udara · jernih" --title "Balang *makanan*" --pills "Semut tak masuk,Tahan lama" --y 540 --bright 0.12
