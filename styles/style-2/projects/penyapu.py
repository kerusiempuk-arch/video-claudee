# Penyapu pelbagai guna + penyodok (Drive 18POqwuftCtnqGAnudQ8SlHlTmUe4H1_w)
REMOVE = [
    (16.45, 19.45),  # "okey" + "lepas guna" pertama (ulangan) – simpan take kedua
    (21.30, 21.63),  # "okay" sebelum "macam ni saja"
    (30.34, 31.21),  # "okey" selepas "gantung"
]
SRC_END = 35.9
AUDIO_END = 35.05    # bisukan "ni" selepas "beg kuning" (kuning tamat ~34.93, dip 34.96–35.17)
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 29.31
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
    (11.18, [("sawang", 9.72, ""), ("labah-labah", 10.22, "box"), ("ke,", 10.78, "")]),
    (12.60, [("sangat", 11.18, ""), ("sesuai.", 11.86, "serif")]),
    (13.75, [("Pemegang", 12.60, ""), ("dia,", 12.98, ""), ("stainless", 13.26, "box")]),
    (14.29, [("steel,", 13.75, "box")]),
    (14.89, [("tak", 14.13, ""), ("berkarat.", 14.29, "serif")]),
    (16.50, [("Lepas", 14.89, ""), ("guna", 15.28, ""), ("nak", 15.60, ""), ("simpan,", 15.86, "box")]),
    (17.52, [("macam", 16.50, ""), ("ni", 16.92, ""), ("saja.", 17.09, "")]),
    (18.96, [("Kita", 17.52, ""), ("lekatkan", 17.84, "box"), ("sekali", 18.24, "")]),
    (20.04, [("dengan", 18.60, ""), ("penyodok,", 18.96, "serif"), ("jadinya", 19.50, "")]),
    (21.44, [("lebih", 20.04, ""), ("menjimatkan", 20.42, "box"), ("ruang.", 20.94, "")]),
    (22.53, [("Penyodok", 21.44, "box"), ("ni", 21.95, ""), ("pun,", 22.10, ""), ("kita", 22.33, "")]),
    (23.45, [("boleh", 22.53, ""), ("lipat,", 22.86, "serif")]),
    (24.76, [("dan", 23.45, ""), ("kita", 23.59, ""), ("boleh", 23.80, ""), ("gantung.", 24.11, "box")]),
    (25.66, [("Berminat", 24.76, ""), ("dengan", 25.42, "")]),
    (27.05, [("penyapu", 25.66, "box"), ("pelbagai guna", 26.08, ""), ("ni,", 26.80, "")]),
    (27.65, [("dapatkan", 27.05, ""), ("di", 27.52, "")]),
    (29.31, [("beg kuning.", 27.65, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **penyapu pelbagai guna**", x=350, y=860)
CARDS = [
    dict(kind="check", start=0.66, end=6.44, kicker="DAPAT SET", title="Sapu & *penyodok*",
         items=[("Penyodok", 2.29), ("Penyapu", 3.78), ("Satu lagi boleh lipat", 5.61)]),
    dict(kind="check", start=6.44, end=12.60, kicker="01 · SILING", title="Sapu *atas*",
         items=[("Bagi atas", 8.45), ("Siling", 9.09), ("Sawang labah-labah", 10.22)]),
    dict(kind="icon", start=12.60, end=14.89, kicker="02 · PEMEGANG", title="Tak *berkarat*", icon="shield"),
    dict(kind="check", start=14.89, end=24.76, kicker="03 · SIMPAN", title="Jimat *ruang*",
         items=[("Lekat dengan penyodok", 17.84), ("Jimat ruang", 20.42), ("Penyodok boleh lipat", 22.86), ("Boleh gantung", 24.11)]),
]
RAIL = dict(start=6.44, end=24.76, steps=[(6.44, "Siling"), (12.60, "Pemegang"), (14.89, "Simpan")])
CTA = dict(start=24.76, button_at=27.05, button="Tekan *beg kuning*",
           items=["Sapu siling & sawang", "Pemegang stainless steel", "Lekat sekali, jimat ruang", "Penyodok lipat & gantung"])
