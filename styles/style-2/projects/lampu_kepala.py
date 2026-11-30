# Lampu kepala / headlamp lens besar (Drive 1Mu1PhsW0cKaMxXn4o8Yk3bFY6F-BdQ54)
REMOVE = [
    (0.0, 6.75),     # take pertama "Tengok dia punya lens sangat besar. Dekat, tak nampak." – diulang
    (13.24, 14.05),  # "okay"
    (16.93, 17.17),  # "Okay,"
    (33.45, 34.38),  # "Jungle trek" – diulang ("jungle trekking")
    (19.20, 20.25),  # bunyi latar semasa berjalan (bukan suara)
    (28.70, 32.00),  # bunyi latar semasa berjalan balik (bukan suara)
]
SRC_END = 40.34
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 21.19
CAPTION_Y = 655

CAPTIONS = [
    (1.07, [("Tengok", 0.05, ""), ("dia", 0.36, ""), ("punya", 0.50, ""), ("lens", 0.79, "box")]),
    (1.82, [("sangat", 1.07, ""), ("besar,", 1.37, "serif")]),
    (2.92, [("boleh", 1.82, ""), ("tunduk", 2.09, "box"), ("ke", 2.40, ""), ("bawah,", 2.50, "")]),
    (4.00, [("boleh", 2.92, ""), ("dongak", 3.22, "box"), ("ke", 3.70, ""), ("atas.", 3.71, "serif")]),
    (5.45, [("Getah", 4.00, "box"), ("dia,", 4.36, ""), ("memang", 4.60, ""), ("lembut.", 5.07, "serif")]),
    (6.89, [("Cahaya", 5.45, ""), ("warna", 6.00, ""), ("kuning,", 6.32, "box")]),
    (7.70, [("ikut", 6.89, ""), ("lens", 7.22, "serif"), ("dia.", 7.50, "")]),
    (8.84, [("Sekarang", 7.70, ""), ("kita", 8.13, ""), ("tengokkan", 8.35, "")]),
    (10.00, [("tempat", 8.84, ""), ("gelap,", 9.15, "box"), ("aku", 9.54, ""), ("suluh.", 9.70, "")]),
    (11.25, [("Tengok,", 10.00, ""), ("memang", 10.37, ""), ("terang,", 10.75, "serif")]),
    (12.00, [("warna", 11.25, ""), ("kuning.", 11.56, "box")]),
    (13.50, [("Mod ke-2,", 12.00, "box"), ("dia", 12.54, ""), ("malap", 12.72, ""), ("sikit,", 13.07, "")]),
    (15.00, [("mod ke-3,", 13.50, "box"), ("dia", 14.07, ""), ("berkelip-kelip.", 14.25, "serif")]),
    (16.19, [("Untuk", 15.00, ""), ("kaki pancing,", 15.32, "box")]),
    (17.25, [("jungle trekking,", 16.19, "serif")]),
    (17.90, [("camping,", 17.25, "box")]),
    (18.70, [("sangat", 17.90, ""), ("sesuai.", 18.21, "serif")]),
    (19.49, [("Berminat,", 18.70, ""), ("dapatkan", 19.11, "")]),
    (21.19, [("di", 19.49, ""), ("beg kuning.", 19.58, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **lampu kepala**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=0.50, end=1.82, kicker="01 · LENS", title="Lens *besar*", icon="star"),
    dict(kind="check", start=1.82, end=4.00, kicker="02 · LARAS", title="Boleh *laras*",
         items=[("Tunduk ke bawah", 2.09), ("Dongak ke atas", 3.22)]),
    dict(kind="icon", start=4.00, end=5.45, kicker="03 · GETAH", title="Getah *lembut*", icon="heart"),
    dict(kind="icon", start=5.45, end=7.70, kicker="04 · CAHAYA", title="Cahaya *kuning*", icon="bolt"),
    dict(kind="check", start=10.00, end=15.00, kicker="05 · MOD", title="Pilihan *mod*",
         items=[("Terang", 10.75), ("Malap sikit", 12.72), ("Berkelip-kelip", 14.25)]),
    dict(kind="check", start=15.00, end=18.40, kicker="06 · SESUAI", title="Sangat *sesuai*",
         items=[("Kaki pancing", 15.32), ("Jungle trekking", 16.19), ("Camping", 17.25)]),
]
RAIL = dict(start=0.50, end=18.40, steps=[(0.50, "Lens"), (1.82, "Laras"), (4.00, "Getah"),
                                          (5.45, "Cahaya"), (10.00, "Mod"), (15.00, "Sesuai")])
CTA = dict(start=18.40, button_at=19.11, button="Tekan *beg kuning*",
           items=["Lens besar, boleh laras", "Getah lembut", "Cahaya kuning terang", "Mod malap & berkelip"])
