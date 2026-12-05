# Paip tangan robot / paip mekanikal sinki (Drive 1i4MxFFZhLqFYymtVzR6hfTLRKNzSctjr)
# Cover: make_cover.py raw.mp4 1.5 --style 2 --kicker "PAIP SINKI · 2 MOD AIR" --title "Paip *robot*" --pills "Pancut sampai siling,Flexible" --y 1250
REMOVE = [
    (3.25, 4.15),   # "okay"
    (7.95, 8.80),   # "okay"
    (12.70, 13.72), # "okay, aa"
    (18.33, 19.25), # "okay"
    (21.05, 21.84), # "okay"
]
SRC_END = 28.75
TAIL = 1.2
END = 23.49
CAPTION_Y = 655

CAPTIONS = [
    (2.35, [("Buka", 0.02, ""), ("keseluruhan", 0.56, "box"), ("lubang,", 1.61, "")]),
    (3.39, [("air", 2.35, ""), ("keluar.", 2.63, "serif")]),
    (5.10, [("Pusing", 3.39, "box"), ("pula", 4.19, ""), ("sebenarnya,", 4.55, "")]),
    (6.10, [("hanya", 5.10, ""), ("lubang", 5.31, ""), ("tengah", 5.58, "box")]),
    (7.00, [("saja", 6.10, ""), ("air", 6.36, ""), ("keluar.", 6.64, "serif")]),
    (8.72, [("Jangkauan", 7.00, ""), ("dia", 7.74, ""), ("lebih", 7.98, ""), ("jauh", 8.43, "box")]),
    (10.29, [("sebabnya,", 8.72, ""), ("kita", 9.60, ""), ("dongak", 9.86, "")]),
    (11.19, [("ni", 10.29, ""), ("ke", 10.38, ""), ("atas,", 10.58, "serif")]),
    (12.00, [("air", 11.19, ""), ("akan", 11.30, ""), ("terpancut,", 11.55, "box")]),
    (13.25, [("tengok", 12.00, ""), ("sampai", 12.37, ""), ("ke siling", 12.75, "serif")]),
    (13.80, [("macam", 13.25, ""), ("ni.", 13.65, "")]),
    (14.78, [("Walaupun", 13.80, ""), ("nampak", 14.36, "")]),
    (15.76, [("pendek", 14.78, "box"), ("saja,", 15.23, "")]),
    (16.74, [("Paip", 15.76, ""), ("ni", 16.04, ""), ("flexible,", 16.40, "box")]),
    (18.35, [("design", 16.74, ""), ("sangat", 17.16, ""), ("menarik.", 17.58, "serif")]),
    (19.20, [("Berminat", 18.35, ""), ("dengan", 18.91, "")]),
    (20.45, [("paip", 19.20, ""), ("mekanikal", 19.56, "box")]),
    (21.42, [("ataupun", 20.45, ""), ("paip", 20.88, ""), ("tangan", 21.06, "")]),
    (22.06, [("robot", 21.42, "box"), ("ni,", 21.72, "")]),
    (22.44, [("dapatkan", 22.06, ""), ("di", 22.32, "")]),
    (23.49, [("beg kuning.", 22.44, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **paip robot**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.30, end=7.00, kicker="01 · MOD AIR", title="Dua *mod air*",
         items=[("Semua lubang", 1.61), ("Lubang tengah saja", 5.58)]),
    dict(kind="check", start=7.00, end=15.76, kicker="02 · PANCUTAN", title="Pancut *jauh*",
         items=[("Jangkauan lebih jauh", 8.43), ("Sampai ke siling", 12.75)]),
    dict(kind="check", start=15.76, end=18.35, kicker="03 · DESIGN", title="Flexible & *menarik*",
         items=[("Paip flexible", 16.40), ("Design menarik", 17.58)]),
]
RAIL = dict(start=0.30, end=18.35, steps=[(0.30, "Mod air"), (7.00, "Pancutan"), (15.76, "Design")])
CTA = dict(start=18.35, button_at=21.29,  # klip habis terus selepas "beg kuning" – CTA mula pada "Berminat"
           button="Tekan *beg kuning*",
           items=["Dua mod air", "Pancut sampai siling", "Paip flexible", "Design menarik"])
