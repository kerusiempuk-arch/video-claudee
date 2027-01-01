# Paip singki fleksibel hitam + krom (Drive 1fiO6cEvAfZDBshHSYK6S2yHmkd34Cb8T)
# Produk hampir sama: style-3 paip_singki.py / paip_singki2.py, style-4 paip_singki_bengkuk.py, style-2 paip_berkembar.py
REMOVE = [
    (0.00, 0.20),    # senyap awal
    (1.16, 1.70),    # "aa" sebelum "nak pusing"
    (4.16, 5.27),    # "okey, aa" sebelum "tengok dia"
    (7.20, 7.62),    # "aa" sebelum "tengok memang solid"
    (8.66, 9.42),    # "okey" sebelum "ini kita pusing"
    (14.22, 15.92),  # "okey, aa" sebelum "bahagian pemegang"
    (17.24, 17.57),  # "aa" bersambung dengan "warna"
    (19.58, 19.715), # "(o)key" melekat di depan "berminat" (spektrogram)
]
SRC_END = 21.64
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}  # YAVG 106 (auto tak buat apa-apa) tapi muka gelap

# --- overlay, masa ikut video SELEPAS dipotong
END = 16.42
CAPTION_Y = 760
CAPTION_YS = [(0, 760), (4.60, 1325), (10.00, 760), (11.18, 1000)]  # kamera naik turun: dada → bawah kepala paip → dada → antara kepala paip & pemegang
CAPTION_Y_CTA = "below"

CAPTIONS = [
    (1.00, [("Paip", 0.13, ""), ("singki,", 0.42, "box")]),
    (1.48, [("nak", 1.02, ""), ("pusing", 1.27, "")]),
    (2.60, [("macam", 1.50, "serif"), ("mana", 1.82, "serif"), ("pun,", 2.23, "")]),
    (3.35, [("semua", 2.65, ""), ("boleh.", 3.00, "serif")]),
    (4.64, [("Tengok", 3.46, ""), ("dia", 3.72, ""), ("bahagian", 3.95, "")]),
    (5.34, [("batang", 4.68, "box"), ("dia", 4.95, ""), ("ni,", 5.15, "")]),
    (6.38, [("tengok", 5.37, ""), ("memang", 5.67, ""), ("solid.", 6.00, "serif")]),
    (7.50, [("Ini", 6.44, ""), ("kita", 6.82, ""), ("pusing", 7.06, "box"), ("saja,", 7.28, "")]),
    (8.15, [("nak", 7.55, ""), ("air", 7.70, ""), ("keluar", 7.95, "")]),
    (9.04, [("lubang", 8.20, ""), ("tengah,", 8.64, "box")]),
    (9.98, [("nak", 9.09, ""), ("air", 9.27, ""), ("keluar", 9.50, "")]),
    (11.16, [("keseluruhan", 10.05, "serif"), ("lubang.", 10.68, "")]),
    (12.42, [("Bahagian", 11.25, ""), ("pemegang", 11.64, "box"), ("dia,", 12.00, "")]),
    (13.62, [("warna", 12.49, ""), ("krom", 12.84, "box"), ("macam", 13.02, ""), ("ni,", 13.28, "")]),
    (14.42, [("bersinar.", 13.72, "serif")]),
    (14.92, [("Berminat?", 14.50, "")]),
    (16.42, [("Dapatkan", 14.97, ""), ("di", 15.35, ""), ("beg kuning.", 15.44, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **paip singki**", x=560, y=960)
CARDS = [
    dict(kind="check", start=0.2, end=3.42, kicker="01 · PUSING", title="Semua *boleh*",
         items=[("Nak pusing", 1.02), ("Macam mana pun", 1.50), ("Semua boleh", 2.65)]),
    dict(kind="check", start=3.42, end=6.40, kicker="02 · BATANG", title="Memang *solid*",
         items=[("Bahagian batang", 4.68), ("Memang solid", 5.67)]),
    dict(kind="check", start=6.40, end=11.18, kicker="03 · ALIRAN AIR", title="Pusing *saja*",
         items=[("Pusing saja", 7.06), ("Lubang tengah", 8.20), ("Keseluruhan lubang", 10.05)]),
    dict(kind="icon", start=11.18, end=13.65, kicker="04 · PEMEGANG", title="Warna *krom*", icon="star"),
]
RAIL = dict(start=0.2, end=13.65, steps=[(0.2, "Pusing"), (3.42, "Solid"), (6.40, "Aliran air"), (11.18, "Krom")])
CTA = dict(start=13.65, button_at=14.22, button="Tekan *beg kuning*",
           items=["Pusing macam mana pun", "Batang memang solid", "Dua cara air keluar", "Pemegang krom bersinar"])
# Cover: make_cover.py raw.mp4 20.88 --style 2 --kicker "dapur · pusing macam mana pun" --title "Paip *singki*" --pills "Batang solid,Warna krom" --y 585 --bright 0.12
