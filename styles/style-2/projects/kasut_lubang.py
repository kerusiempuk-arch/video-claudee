# Kasut berlubang (Drive 1hauU3UUDSNrQqZtG2TUkWxQabqi9ugL3). Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>
# Produk sama pernah diedit: style-3 kasut_lubang.py, kasut_lubang2.py (video lain).

# --- potongan, masa ikut video ASAL
REMOVE = [
    (0.00, 0.31),    # "aa" sebelum "kasut"
    (7.50, 8.46),    # "okey" + "aa"
    (10.41, 13.74),  # "tapak dia tengok, aa, anti-… , eh" (tersasul) → guna ulangan kedua "tapak dia tengok, anti-slip"
    (19.84, 21.49),  # "okey" + "aa"
    (22.96, 23.42),  # "okey" (bersambung terus) selepas "kain"
]
SRC_END = 27.45
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 20.26
# duduk, kasut di dua tangan paras pinggang, kamera naik turun (dagu ~230-917); close-up tapak 9.0-11.0 (muka luar bingkai)
CAPTION_Y = 655
CAPTION_YS = [(0, 890), (1.24, 810), (2.45, 655), (3.37, 780), (4.17, 870), (5.24, 900), (7.11, 950), (8.06, 990),
              (9.03, 535), (10.97, 560), (11.95, 655), (15.48, 690)]
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.20, [("Kasut", 0.06, ""), ("berlubang.", 0.34, "box")]),
    (2.44, [("Kasut", 1.28, ""), ("ni", 1.68, ""), ("pakai", 1.90, "")]),
    (3.36, [("lebih", 2.46, ""), ("selesa", 2.78, "serif")]),
    (4.15, [("sebabnya", 3.38, "")]),
    (5.22, [("ada", 4.20, ""), ("lubang-lubang", 4.38, "box"), ("ni,", 5.02, "")]),
    (5.98, [("dia", 5.26, ""), ("membantu", 5.44, "")]),
    (7.08, [("pengaliran", 6.00, "box"), ("udara.", 6.62, "box")]),
    (8.05, [("Kaki", 7.14, ""), ("kita", 7.42, ""), ("pakai", 7.70, "")]),
    (9.01, [("lebih", 8.08, ""), ("selesa.", 8.46, "serif")]),
    (10.04, [("Tapak", 9.06, "box"), ("dia", 9.50, ""), ("tengok,", 9.66, "")]),
    (10.94, [("anti-slip.", 10.08, "box")]),
    (11.93, [("Permukaan", 10.98, ""), ("basah,", 11.46, "box")]),
    (13.16, [("permukaan", 11.98, ""), ("licin,", 12.50, "box")]),
    (14.74, [("kita pakai", 13.22, ""), ("lebih", 13.68, ""), ("yakin.", 14.08, "serif")]),
    (15.47, [("Tengok,", 14.80, "")]),
    (16.24, [("dia", 15.50, ""), ("jenis", 15.64, ""), ("kain.", 16.00, "box")]),
    (17.04, [("Harga", 16.28, ""), ("pun", 16.68, "")]),
    (18.12, [("sangat", 17.08, ""), ("berbaloi.", 17.44, "serif")]),
    (19.04, [("Nak tahu", 18.16, ""), ("berapa?", 18.46, "")]),
    (20.00, [("Klik", 19.08, ""), ("beg", 19.24, "box"), ("kuning.", 19.42, "box")]),
]
HOOK = dict(start=0.15, end=1.95, text="review **kasut berlubang**", x=270, y=1060)   # dada, antara caption & kasut
CARDS = [
    dict(kind="check", start=1.95, end=5.22, kicker="01 · LUBANG", title="Kasut *berlubang*",
         items=[("Pakai lebih selesa", 2.60), ("Ada lubang-lubang", 4.38)]),
    dict(kind="check", start=5.22, end=9.03, kicker="02 · UDARA", title="Pengaliran *udara*",
         items=[("Bantu pengaliran udara", 6.00), ("Kaki lebih selesa", 8.08)]),
    dict(kind="check", start=9.03, end=14.76, kicker="03 · TAPAK", title="Tapak *anti-slip*",
         items=[("Permukaan basah", 11.46), ("Permukaan licin", 12.50), ("Pakai lebih yakin", 14.08)]),
    dict(kind="icon", start=14.76, end=16.26, kicker="04 · JENIS", title="Jenis *kain*", icon="star"),
]
RAIL = dict(start=1.95, end=16.26, side="right",
            steps=[(1.95, "Lubang"), (5.22, "Udara"), (9.03, "Anti-slip"), (14.76, "Kain")])
CTA = dict(start=16.26, button_at=18.06, button="Tekan *beg kuning*",
           items=["Pakai lebih selesa", "Tapak anti-slip", "Harga sangat berbaloi"])
# Cover: t=18.4, --y 1490, 3 pil (kad bawah kasut, muka + dua kasut nampak): make_cover.py --style 2 --kicker "anti-slip · lebih selesa" --title "Kasut *berlubang*" --pills "Lebih selesa,Anti-slip,Harga berbaloi"
