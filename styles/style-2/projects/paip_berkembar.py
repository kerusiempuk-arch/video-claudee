# Paip singki berkembar (Drive 1nninjEHCiG67-1VBav55J_X8SuM2yU_x)
# Produk hampir sama: paip_singki.py (Drive 1-8MzIwqtz2IqNgi-bLRygMId2j5RBzAJ, paip singki fleksibel)
# Cover: make_cover.py raw.mp4 40.7 --style 2 --kicker "dapur · pilih aliran air" --title "Paip *berkembar*" --pills "Pusing 360°,Tekan sahaja,Dinding & tegak" --y 1450
REMOVE = [
    (3.27, 4.06),    # "okey" selepas "pusingan dia"
    (7.42, 8.08),    # "okey" selepas "semua boleh"
    (11.12, 11.86),  # "okey" selepas "berkembar"
    (18.50, 18.73),  # "okey" sebelum "tengok"
    (19.62, 26.39),  # "ini air keluar lubang tengah, aku tekan..." kali pertama (diulang) + "okey"
    (31.24, 32.92),  # "okey" + senyap
    (35.62, 36.34),  # "okey" sebelum "berminat"
]
SRC_END = 41.40
TAIL = 1.0

# --- overlay, masa ikut video SELEPAS dipotong
END = 28.39
CAPTION_Y = 1325      # kepala paip & air di y 600-1200 sepanjang video -> caption di bawah, atas kad (bukan dada)

CAPTIONS = [
    (1.74, [("360 darjah,", 0.12, "box")]),
    (3.32, [("dia", 1.78, ""), ("punya", 1.98, ""), ("pusingan", 2.20, "serif"), ("dia.", 3.00, "")]),
    (4.55, [("Nak", 3.40, ""), ("bengkok", 3.75, "box")]),
    (5.70, [("ke", 4.55, ""), ("sana,", 4.70, ""), ("ke", 5.05, ""), ("sini,", 5.27, "")]),
    (6.58, [("semua", 5.80, ""), ("boleh.", 6.13, "serif")]),
    (7.60, [("Ini", 6.65, ""), ("adalah", 6.90, "")]),
    (9.10, [("paip", 7.68, ""), ("berkembar.", 8.02, "box")]),
    (10.70, [("Pengaliran", 9.20, ""), ("air", 10.05, "box"), ("pun", 10.46, "")]),
    (11.60, [("kita", 10.85, ""), ("boleh", 11.03, ""), ("guna,", 11.30, "")]),
    (12.40, [("kita", 11.66, ""), ("boleh", 11.85, ""), ("set,", 12.36, "")]),
    (13.25, [("nak", 12.58, ""), ("air", 12.76, ""), ("keluar", 12.95, "")]),
    (14.05, [("lubang", 13.30, ""), ("tengah,", 13.62, "box")]),
    (14.36, [("ataupun", 14.07, "")]),
    (15.50, [("keseluruhan", 14.40, "serif"), ("lubang.", 14.96, "")]),
    (16.30, [("Tengok", 15.54, ""), ("aku", 15.88, ""), ("buka.", 16.03, "")]),
    (17.22, [("Ini", 16.36, ""), ("air", 16.60, ""), ("keluar", 16.90, "")]),
    (18.05, [("lubang", 17.26, ""), ("tengah,", 17.60, "box")]),
    (19.24, [("aku", 18.10, ""), ("tekan", 18.42, "box"), ("sahaja,", 18.75, "")]),
    (19.93, [("air", 19.27, ""), ("keluar", 19.46, "")]),
    (21.15, [("keseluruhan", 19.96, "serif"), ("lubang.", 20.68, "")]),
    (22.55, [("Ada", 21.33, ""), ("yang", 21.54, ""), ("dinding,", 21.80, "box")]),
    (23.80, [("ada", 22.58, ""), ("yang", 22.80, ""), ("tegak.", 23.42, "serif")]),
    (24.85, [("Berminat", 23.92, ""), ("dengan", 24.42, "")]),
    (26.32, [("paip", 24.95, ""), ("singki", 25.25, ""), ("berkembar", 25.60, "box"), ("ni,", 26.10, "")]),
    (28.39, [("dapatkan", 26.36, ""), ("di", 26.85, ""), ("beg kuning.", 26.99, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **paip singki berkembar**", x=290, y=1225)

CARDS = [
    dict(kind="check", start=0.2, end=6.58, kicker="01 · PUSINGAN", title="Semua *arah*",
         items=[("Pusing 360°", 1.0), ("Bengkok ke sana ke sini", 4.55), ("Semua boleh", 5.80)]),
    dict(kind="icon", start=6.58, end=9.10, kicker="02 · BERKEMBAR", title="Paip *berkembar*", icon="star"),
    dict(kind="check", start=9.10, end=15.50, kicker="03 · ALIRAN AIR", title="Boleh *pilih*",
         items=[("Lubang tengah", 13.30), ("Keseluruhan lubang", 14.40)]),
    dict(kind="check", start=15.50, end=21.17, kicker="04 · TUKAR ALIRAN", title="Tekan *sahaja*",
         items=[("Air lubang tengah", 17.26), ("Tekan", 18.42), ("Air keseluruhan lubang", 19.96)]),
    dict(kind="check", start=21.17, end=23.87, kicker="05 · PILIHAN", title="Dinding & *tegak*",
         items=[("Jenis dinding", 21.80), ("Jenis tegak", 23.42)]),
]
RAIL = dict(start=0.2, end=23.87, steps=[(0.2, "Pusing 360°"), (6.58, "Berkembar"), (9.10, "Aliran air"), (15.50, "Tekan"), (21.17, "Pilihan")])
CTA = dict(start=23.87, button_at=26.19, button="Tekan *beg kuning*",
           items=["Pusing 360°", "Paip berkembar", "Pilih aliran air", "Jenis dinding & tegak"])
