# Penyapu pelbagai guna + penyodok (Drive 18POqwuftCtnqGAnudQ8SlHlTmUe4H1_w)
REMOVE = [
    (12.20, 12.80),  # "sangat" pertama (ulangan "sangat, sangat sesuai")
    (16.45, 19.45),  # "okey" + "lepas guna" pertama (ulangan) – simpan take kedua
    (21.30, 21.63),  # "okay" sebelum "macam ni saja"
    (30.34, 31.21),  # "okey" selepas "gantung"
]
SRC_END = 35.9
AUDIO_END = 35.05    # bisukan "ni" selepas "beg kuning" (kuning tamat ~34.93, dip 34.96–35.17)
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 28.79
CAPTION_Y = 655
CAPTIONS = [
    (1.81, [("Penyapu", 0.03, ""), ("pelbagai guna,", 0.66, "box")]),
    (3.26, [("untuk", 1.81, ""), ("penyodok,", 2.29, "serif")]),
    (4.24, [("untuk", 3.26, ""), ("sapu,", 3.78, "box")]),
    (5.11, [("dah", 4.24, ""), ("satu", 4.38, ""), ("lagi,", 4.68, "")]),
    (6.44, [("kita", 5.11, ""), ("boleh", 5.33, ""), ("lipat", 5.61, "box"), ("macam ni.", 5.96, "")]),
    (7.67, [("Kita", 6.55, ""), ("nak", 7.10, ""), ("untuk", 7.33, "")]),
    (8.80, [("sapu", 7.67, "box"), ("bagi", 8.09, ""), ("atas,", 8.45, "serif")]),
    (9.72, [("bagi", 8.80, ""), ("siling,", 9.09, "box")]),
    (10.98, [("sawang", 9.72, ""), ("labah-labah", 10.22, "box"), ("ke,", 10.78, "")]),
    (12.08, [("sangat", 10.98, ""), ("sesuai.", 11.34, "serif")]),
    (13.23, [("Pemegang", 12.08, ""), ("dia,", 12.46, ""), ("stainless", 12.74, "box")]),
    (13.77, [("steel,", 13.23, "box")]),
    (14.37, [("tak", 13.61, ""), ("berkarat.", 13.77, "serif")]),
    (15.98, [("Lepas", 14.37, ""), ("guna", 14.76, ""), ("nak", 15.08, ""), ("simpan,", 15.34, "box")]),
    (17.00, [("macam", 15.98, ""), ("ni", 16.40, ""), ("saja.", 16.57, "")]),
    (18.44, [("Kita", 17.00, ""), ("lekatkan", 17.32, "box"), ("sekali", 17.72, "")]),
    (19.52, [("dengan", 18.08, ""), ("penyodok,", 18.44, "serif"), ("jadinya", 18.98, "")]),
    (20.92, [("lebih", 19.52, ""), ("menjimatkan", 19.90, "box"), ("ruang.", 20.42, "")]),
    (22.01, [("Penyodok", 20.92, "box"), ("ni", 21.43, ""), ("pun,", 21.58, ""), ("kita", 21.81, "")]),
    (22.93, [("boleh", 22.01, ""), ("lipat,", 22.34, "serif")]),
    (24.24, [("dan", 22.93, ""), ("kita", 23.07, ""), ("boleh", 23.28, ""), ("gantung.", 23.59, "box")]),
    (25.14, [("Berminat", 24.24, ""), ("dengan", 24.90, "")]),
    (26.53, [("penyapu", 25.14, "box"), ("pelbagai guna", 25.56, ""), ("ni,", 26.28, "")]),
    (27.13, [("dapatkan", 26.53, ""), ("di", 27.00, "")]),
    (28.79, [("beg kuning.", 27.13, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **penyapu pelbagai guna**", x=350, y=860)
CARDS = [
    dict(kind="check", start=0.66, end=6.44, kicker="DAPAT SET", title="Sapu & *penyodok*",
         items=[("Penyodok", 2.29), ("Penyapu", 3.78), ("Satu lagi boleh lipat", 5.61)]),
    dict(kind="check", start=6.44, end=12.08, kicker="01 · SILING", title="Sapu *atas*",
         items=[("Bagi atas", 8.45), ("Siling", 9.09), ("Sawang labah-labah", 10.22)]),
    dict(kind="icon", start=12.08, end=14.37, kicker="02 · PEMEGANG", title="Tak *berkarat*", icon="shield"),
    dict(kind="check", start=14.37, end=24.24, kicker="03 · SIMPAN", title="Jimat *ruang*",
         items=[("Lekat dengan penyodok", 17.32), ("Jimat ruang", 19.90), ("Penyodok boleh lipat", 22.34), ("Boleh gantung", 23.59)]),
]
RAIL = dict(start=6.44, end=24.24, steps=[(6.44, "Siling"), (12.08, "Pemegang"), (14.37, "Simpan")])
CTA = dict(start=24.24, button_at=26.53, button="Tekan *beg kuning*",
           items=["Sapu siling & sawang", "Pemegang stainless steel", "Lekat sekali, jimat ruang", "Penyodok lipat & gantung"])
