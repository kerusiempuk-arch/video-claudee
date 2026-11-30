# Lampu suluh mini (Drive 1OKDGni06feG6WD24TLBaAEyPfPfImep7)
REMOVE = [
    (1.48, 5.10),    # "tengok, lebih kurang tak sampai satu jengkal aku" – diulang
    (7.70, 11.55),   # "okey, boleh zoom in boleh zoom out" pertama (diulang semasa demo) + "okey, aa"
    (19.25, 20.25),  # "okey"
    (21.28, 24.40),  # "aa, ni, aa"
    (26.90, 28.15),  # "okey, aa"
    (29.30, 30.46),  # "okey"
    (34.10, 34.49),  # "okey"
    (44.00, 45.33),  # "okey, aa"
    (50.60, 52.12),  # "okey, aa"
    (57.10, 63.55),  # "berminat dengan..." pertama – tak habis, diulang
]
SRC_END = 68.90
TAIL = 1.2
PAD = 0.10           # sikit lebih supaya huruf awal ("Tekan") tak terpotong

# --- overlay, masa ikut video SELEPAS dipotong
END = 36.35
CAPTION_Y = 655

CAPTIONS = [
    (1.82, [("Lampu", 0.11, ""), ("suluh", 0.55, ""), ("mini,", 1.10, "serif")]),
    (2.83, [("tak", 1.82, ""), ("sampai", 2.09, "")]),
    (4.21, [("satu", 2.83, ""), ("jengkal", 3.19, "box"), ("aku.", 4.03, "")]),
    (5.28, [("Kita", 4.21, ""), ("tengok", 4.35, ""), ("dia", 4.76, ""), ("punya", 5.00, "")]),
    (6.08, [("mod", 5.28, ""), ("cahaya", 5.48, "box")]),
    (7.00, [("dan", 6.08, ""), ("kecerahan", 6.18, ""), ("cahaya", 6.65, "")]),
    (8.24, [("dia", 7.00, ""), ("dalam", 7.28, ""), ("gelap.", 7.68, "serif")]),
    (9.40, [("Tengok", 8.24, ""), ("cahaya.", 8.72, "")]),
    (10.56, [("Boleh", 9.40, ""), ("zoom", 9.81, "box"), ("in,", 10.14, "")]),
    (11.50, [("boleh", 10.56, ""), ("zoom", 10.86, "box"), ("out.", 11.17, "")]),
    (13.03, [("Aku", 11.50, ""), ("tekan", 11.87, ""), ("lagi,", 12.51, "")]),
    (13.49, [("dia", 13.03, ""), ("malap", 13.18, "box"), ("sikit.", 13.22, "")]),
    (14.43, [("Aku", 13.49, ""), ("tekan", 13.75, ""), ("lagi,", 14.02, "")]),
    (15.45, [("dia", 14.43, ""), ("berkelip-kelip.", 14.58, "serif")]),
    (16.25, [("Aku", 15.45, ""), ("tekan", 15.60, ""), ("lagi,", 15.80, "")]),
    (17.26, [("dia", 16.25, ""), ("nyala", 16.63, "")]),
    (18.41, [("bahagian", 17.26, ""), ("atas,", 17.76, "")]),
    (18.83, [("LED.", 18.41, "box")]),
    (19.38, [("Tekan", 18.83, ""), ("lagi,", 18.90, ""), ("warna", 19.00, "")]),
    (21.06, [("merah-biru,", 19.38, ""), ("merah-biru", 20.35, "")]),
    (21.93, [("berkelip-kelip,", 21.06, "")]),
    (24.01, [("isyarat", 21.93, ""), ("SOS", 22.60, "box"), ("kecemasan.", 23.18, "serif")]),
    (25.15, [("Warna", 24.01, ""), ("putih", 24.46, "box"), ("tak", 25.00, "")]),
    (26.11, [("berkelip.", 25.15, "")]),
    (27.39, [("Warna", 26.11, ""), ("biru.", 26.74, "box")]),
    (28.24, [("Bila", 27.39, ""), ("dia", 27.59, ""), ("mati,", 27.80, "")]),
    (29.16, [("tengok", 28.24, ""), ("dia", 28.61, ""), ("masih", 28.82, "")]),
    (30.14, [("hidup", 29.16, "box"), ("lagi.", 29.50, "")]),
    (31.73, [("Warna", 30.14, ""), ("hijau,", 30.28, "box"), ("fluorescent.", 30.78, "serif")]),
    (32.68, [("Berminat", 31.73, ""), ("dengan", 32.34, "")]),
    (33.99, [("lampu", 32.68, ""), ("suluh", 33.13, ""), ("mini", 33.40, "box"), ("ini,", 33.68, "")]),
    (34.76, [("dapatkan", 33.99, ""), ("di", 34.50, "")]),
    (36.35, [("beg kuning", 34.76, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **lampu suluh mini**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.10, end=4.21, kicker="SAIZ", title="Tak sampai *sejengkal*",
         items=[("Lampu suluh mini", 1.10), ("Tak sampai satu jengkal", 3.19)]),
    dict(kind="check", start=8.24, end=11.50, kicker="01 · ZOOM", title="Zoom *in & out*",
         items=[("Zoom in", 10.14), ("Zoom out", 11.17)]),
    dict(kind="check", start=11.50, end=18.83, kicker="02 · MOD", title="Banyak *mod*",
         items=[("Malap sikit", 13.18), ("Berkelip-kelip", 14.58), ("LED bahagian atas", 18.41)]),   # "bagi atas P ni" – SAHKAN
    dict(kind="check", start=18.83, end=24.01, kicker="03 · KECEMASAN", title="Isyarat *SOS*",
         items=[("Merah-biru berkelip", 21.06), ("Isyarat SOS kecemasan", 23.18)]),
    dict(kind="check", start=24.01, end=27.39, kicker="04 · WARNA", title="Putih & *biru*",
         items=[("Putih – tak berkelip", 25.15), ("Biru", 26.74)]),
    dict(kind="check", start=27.39, end=31.73, kicker="05 · GLOW", title="Nyala *dalam gelap*",
         items=[("Masih hidup bila mati", 29.50), ("Hijau fluorescent", 30.78)]),
]
RAIL = dict(start=8.24, end=31.73, steps=[(8.24, "Zoom"), (11.50, "Mod"), (18.83, "SOS"), (24.01, "Warna"), (27.39, "Glow")])
CTA = dict(start=31.73, button_at=33.99, button="Tekan *beg kuning*",
           items=["Tak sampai sejengkal", "Zoom in & out", "SOS merah-biru", "Glow hijau bila mati"])
