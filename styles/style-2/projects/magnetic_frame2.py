# Frame magnetik A3 (video kedua, lakaran + gambar beramai-ramai) (Drive 1s70HOMkiiB0aXhnQMu4F0LWSn7xw1WeP)
# Produk sama: styles/style-2/projects/magnetic_frame.py
# Cover: make_cover.py raw.mp4 24.4 --style 2 --kicker "lukisan · poster · gambar" --title "Frame *magnetic*" --pills "Bermagnet,Warna gold,Senang pasang" --y 1450
REMOVE = [
    (0.0, 0.08),     # bunyi klik mula
    (1.25, 1.88),    # "aa" sebelum "ini warna gold"
    (6.48, 6.775),   # "aa" melekat pada "nak letak"
    (9.40, 10.00),   # nafas + "aa" sebelum "gambar beramai-ramai" ("-ter" poster 9.10-9.26 kekal)
    (10.62, 10.86),  # nafas
    (14.09, 14.985), # "okey, aa" sebelum "sangat menarik"
    (16.60, 17.13),  # "aa" melekat pada "dia"
]
SRC_END = 26.28
TAIL = 1.0
BRIGHTEN = {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05}   # muka gelap, purata ok (116), lukisan putih

# --- overlay, masa ikut video SELEPAS dipotong
END = 22.16
CAPTION_Y = 1325          # frame bergerak di dada-pinggang -> caption di bawah produk, atas kad
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.26, [("Frame", 0.10, ""), ("magnetic", 0.58, "box")]),
    (2.46, [("ini", 1.28, ""), ("warna", 1.82, ""), ("gold", 2.18, "box")]),
    (3.45, [("bingkai", 2.50, ""), ("dia.", 2.92, "")]),
    (4.60, [("Ada", 3.47, ""), ("warna", 3.65, ""), ("hitam,", 4.24, "box")]),
    (5.75, [("pelbagai", 4.64, "serif"), ("warna.", 5.28, "")]),
    (7.38, [("Nak", 5.78, ""), ("letak", 6.03, ""), ("gambar", 6.25, ""), ("lukisan,", 6.69, "box")]),
    (8.37, [("gambar", 7.42, ""), ("poster,", 7.74, "box")]),
    (10.10, [("gambar", 8.40, ""), ("beramai-ramai,", 9.10, "box")]),
    (10.86, [("ataupun", 10.16, "")]),
    (12.24, [("apa-apa", 10.91, "serif"), ("yang", 11.28, ""), ("sesuai.", 11.55, "")]),
    (13.68, [("Sangat", 12.28, ""), ("menarik", 12.72, "box"), ("frame", 13.08, ""), ("ni.", 13.40, "")]),
    (14.90, [("Dia", 13.72, ""), ("bermagnet", 14.25, "box")]),
    (16.05, [("kat", 14.93, ""), ("tepi", 15.23, ""), ("ni.", 15.53, "")]),
    (17.32, [("Nak", 16.09, ""), ("pasang", 16.25, ""), ("pun", 16.60, ""), ("senang.", 16.74, "box")]),
    (18.88, [("Harga", 17.35, ""), ("memang", 17.57, ""), ("sangat", 17.91, ""), ("murah.", 18.25, "box")]),
    (19.83, [("Berminat", 18.92, ""), ("dengan", 19.27, "")]),
    (20.98, [("frame", 19.87, ""), ("magnetic", 20.10, "box"), ("ni,", 20.52, "")]),
    (22.16, [("klik", 21.03, ""), ("beg kuning.", 21.20, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **frame magnetic**", x=290, y=1225)
CARDS = [
    dict(kind="check", start=1.28, end=5.77, kicker="01 · WARNA", title="Pelbagai *warna*",
         items=[("Warna gold", 2.18), ("Warna hitam", 3.65), ("Pelbagai warna", 4.64)]),
    dict(kind="check", start=5.77, end=12.24, kicker="02 · LETAK", title="Boleh *letak*",
         items=[("Gambar lukisan", 6.69), ("Gambar poster", 7.74), ("Gambar beramai-ramai", 9.10)]),
    dict(kind="icon", start=12.24, end=13.72, kicker="03 · MENARIK", title="Sangat *menarik*", icon="star"),
    dict(kind="check", start=13.72, end=17.33, kicker="04 · MAGNET", title="Senang *pasang*",
         items=[("Bermagnet", 14.25), ("Kat tepi", 15.23), ("Nak pasang pun senang", 16.25)]),
]
RAIL = dict(start=1.28, end=17.33, hide=[(5.77, 7.3)], label_x=[640, 124, 600, 124],   # langkah 1 & 3: muka di kiri
            steps=[(1.28, "Warna"), (5.77, "Letak"), (12.24, "Menarik"), (13.72, "Bermagnet")])
CTA = dict(start=17.33, button_at=19.96, button="Tekan *beg kuning*",
           items=["Pelbagai warna", "Bermagnet", "Senang dipasang", "Harga sangat murah"])
