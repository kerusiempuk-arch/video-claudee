# Sandal berlubang / clog kelabu (Drive 1q-IQfspALVvLMt0iXjZvB00A3Lqntqww)
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
# Cover: make_cover.py t=11.3 --y 1370 --bright 0.06 (bawah dua sandal), kicker "Tebal · Grip", title "Sandal *berlubang*", pil "Udara lancar,Tak licin,Selesa"
REMOVE = [
    (0.80, 1.97),     # "okey, aa"
    (3.76, 4.16),     # "aa" melekat depan "ramai"
    (5.46, 6.84),     # "okey, aa, tengok" – "aa" melekat pada "tengok"
    (8.20, 8.755),    # "aa" melekat depan "dia"
    (16.20, 18.59),   # "anti-grip, okey, ya" – diulang betul: "dia grip, tak licin"
    (24.12, 24.66),   # "okey"
    (25.78, 27.03),   # "aa, tengok" + bunyi ketuk kasut
]
SRC_END = 32.44       # video asal habis di sini
TAIL = 1.2
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}  # muka gelap (cermin mata hitam), baju & sandal dah terang

# --- overlay, masa ikut video SELEPAS dipotong
END = 23.86
# sandal paras dada masa mula → kapsyen atas seluar (1380); tapak ditunjuk di paha → dada (655); close-up dalam sandal → 440
CAPTION_Y = 1380
CAPTION_YS = [(0, 1380), (10.84, 655), (18.60, 440)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (0.84, [("Sandal", 0.18, "box")]),
    (1.86, [("barang", 0.84, ""), ("tengah", 1.22, ""), ("trending", 1.48, "serif")]),
    (2.58, [("sekarang ni,", 1.88, "")]),
    (3.90, [("ramai orang", 2.62, ""), ("beli", 3.12, "box"), ("sekarang", 3.34, "")]),
    (5.23, [("Design", 3.94, "box"), ("lain", 4.36, ""), ("pada", 4.66, ""), ("lain.", 4.90, "")]),
    (6.94, [("Dia", 5.25, ""), ("lubang-lubang", 5.66, "box"), ("macam ni,", 6.38, "")]),
    (8.56, [("jadinya", 6.96, ""), ("pengaliran", 7.48, ""), ("udara", 8.16, "box")]),
    (9.58, [("lebih", 8.60, ""), ("lancar,", 9.06, "serif")]),
    (10.82, [("pakai", 9.60, ""), ("lebih", 9.98, ""), ("selesa.", 10.44, "serif")]),
    (12.08, [("Tapak", 10.84, ""), ("dia", 11.20, ""), ("tebal,", 11.50, "box")]),
    (12.96, [("dia", 12.10, ""), ("grip,", 12.38, "box")]),
    (13.96, [("tak", 13.00, ""), ("licin.", 13.28, "serif")]),
    (15.48, [("Jalan", 14.02, ""), ("permukaan", 14.36, ""), ("basah,", 15.00, "box")]),
    (16.30, [("lebih", 15.50, ""), ("yakin,", 15.84, "serif")]),
    (17.44, [("lebih", 16.32, ""), ("selamat.", 16.68, "serif")]),
    (18.58, [("Bahagian", 17.47, ""), ("tapak", 17.95, ""), ("kaki,", 18.22, "")]),
    (19.24, [("selesa,", 18.66, "serif")]),
    (20.50, [("dia", 19.26, ""), ("spiral", 19.52, "box"), ("macam ni,", 19.96, "")]),
    (21.80, [("pakai", 20.56, ""), ("tak", 20.97, ""), ("licin.", 21.20, "serif")]),
    (22.66, [("Berminat,", 21.84, ""), ("dapatkan", 22.24, "")]),
    (23.86, [("di", 22.68, ""), ("beg kuning", 22.85, "serif")]),
]

HOOK = dict(start=0.15, end=3.7, text="review **sandal berlubang**", x=305, y=1510)

CARDS = [
    dict(kind="check", start=3.92, end=6.94, kicker="01 · DESIGN", title="Lain pada *lain*",
         items=[("Design lain", 4.36), ("Ada lubang-lubang", 5.66)]),
    dict(kind="check", start=6.96, end=10.82, kicker="02 · UDARA", title="Lebih *lancar*",
         items=[("Pengaliran udara", 7.48), ("Pakai lebih selesa", 10.20)]),
    dict(kind="check", start=10.84, end=13.98, kicker="03 · TAPAK", title="Tebal & *grip*", top=790,
         items=[("Tapak tebal", 11.50), ("Tak licin", 13.00)]),
    dict(kind="check", start=14.00, end=17.44, kicker="04 · JALAN BASAH", title="Lebih *selamat*", top=790,
         items=[("Permukaan basah", 14.36), ("Lebih yakin", 15.50)]),
    dict(kind="icon", start=17.47, end=20.50, kicker="05 · TAPAK DALAM", title="Selesa, ada *spiral*", icon="heart"),
]
RAIL = dict(start=3.92, end=20.50, hide=[(17.45, 18.60)],  # label kena muka
            steps=[(3.92, "Design"), (6.96, "Udara"), (10.84, "Tapak"), (14.00, "Selamat"), (17.47, "Selesa")])
CTA = dict(start=20.54, button_at=22.24, button="Tekan *beg kuning*",
           items=["Udara lebih lancar", "Tapak tebal & grip", "Tak licin, pakai selesa"])
