# Headlamp waterproof (Drive 1sykwBCCy_Vd6hapOaVV2tItF5GrvRxTC) — Style 2
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>

REMOVE = [
    (2.75, 3.66),    # "okey, haa" selepas "tak besar sangat"
    (5.00, 5.79),    # "okey" selepas "selesa dipakai"
    (16.25, 16.535), # "okey" melekat depan "sekarang"
    (19.05, 20.23),  # "haa" + kamera bergerak ke baldi
    (22.60, 24.225), # senyap + "haa"
    (30.10, 31.04),  # "okey" sebelum "yang geng-geng"
    (36.45, 37.28),  # "okey, haa" sebelum "tak ada masalah"
]
SRC_END = 42.25
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}  # dinding terang (YAVG 119) tapi muka gelap

END = 33.94
CAPTION_Y = 655
CAPTION_YS = [(0, 655), (24.06, 765), (29.69, 655)]  # label rail "Sesuai" separas caption – turunkan sekejap
CAPTIONS = [
    (1.42, [("Headlamp", 0.15, ""), ("waterproof.", 0.75, "box")]),
    (2.56, [("Saiz", 1.45, ""), ("tak besar", 1.70, "box"), ("sangat,", 2.20, "")]),
    (4.02, [("selesa", 2.58, "serif"), ("dipakai.", 3.10, "")]),
    (5.05, [("Boleh", 4.04, ""), ("nak", 4.32, ""), ("dongak,", 4.50, "box")]),
    (6.48, [("boleh", 5.09, ""), ("nak", 5.35, ""), ("tunduk", 5.50, "box"), ("ke bawah.", 5.85, "")]),
    (7.55, [("Warna", 6.50, ""), ("dia", 6.80, ""), ("berceloreng,", 6.95, "serif")]),
    (8.69, [("biru", 7.57, "box"), ("macam", 7.90, ""), ("ni.", 8.25, "")]),
    (9.61, [("Yang", 8.71, ""), ("penting,", 8.95, "")]),
    (11.16, [("waterproof,", 9.63, "box"), ("kalis air.", 10.41, "serif")]),
    (11.97, [("Hujan", 11.18, ""), ("ribut,", 11.52, "")]),
    (13.04, [("terjatuh", 11.99, ""), ("dalam", 12.40, ""), ("sungai,", 12.62, "box")]),
    (13.76, [("tak ada", 13.06, ""), ("masalah.", 13.35, "")]),
    (14.97, [("Sekarang", 13.78, ""), ("kita", 14.48, ""), ("tengok", 14.66, "")]),
    (16.14, [("cahaya", 14.98, "box"), ("dalam", 15.40, ""), ("air.", 15.70, "")]),
    (17.02, [("Tengok", 16.16, ""), ("ni,", 16.55, "")]),
    (18.42, [("aku", 17.04, ""), ("rendam", 17.20, "box"), ("dalam", 17.60, ""), ("air.", 17.95, "")]),
    (19.62, [("Tengok,", 18.44, ""), ("terang.", 18.94, "serif")]),
    (20.75, [("Ni", 19.64, ""), ("mod", 19.85, ""), ("pertama,", 20.10, "box")]),
    (22.18, [("mod kedua", 20.77, "box"), ("dia", 21.18, ""), ("malap", 21.36, ""), ("sikit,", 21.66, "")]),
    (24.06, [("mod ketiga", 22.20, "box"), ("dia", 23.10, ""), ("berkelip-kelip.", 23.28, "serif")]),
    (25.08, [("Yang", 24.08, ""), ("geng-geng", 24.50, "")]),
    (26.04, [("kaki pancing,", 25.10, "box")]),
    (27.46, [("yang", 26.06, ""), ("jungle trekking,", 26.30, "box")]),
    (28.98, [("naik gunung,", 27.48, ""), ("panjat gunung", 27.95, "box"), ("tu,", 28.65, "")]),
    (29.68, [("tak ada", 29.01, ""), ("masalah.", 29.30, "")]),
    (31.10, [("Sangat sesuai", 29.70, "serif"), ("lampu", 30.50, ""), ("ni.", 30.80, "")]),
    (32.12, [("Dia", 31.12, ""), ("sangat", 31.28, ""), ("lasak.", 31.55, "box")]),
    (33.94, [("Berminat,", 32.14, ""), ("dapatkan", 32.58, ""), ("di", 32.80, ""), ("beg kuning.", 32.92, "serif")]),
]
HOOK = dict(start=0.15, end=2.5, text="review **headlamp waterproof**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.45, end=4.04, kicker="01 · SAIZ", title="Selesa *dipakai*",
         items=[("Tak besar sangat", 1.90), ("Selesa dipakai", 3.10)]),
    dict(kind="check", start=4.04, end=6.50, kicker="02 · LARAS", title="Dongak & *tunduk*",
         items=[("Boleh dongak", 4.50), ("Boleh tunduk ke bawah", 5.50)]),
    dict(kind="icon", start=6.50, end=8.71, kicker="03 · WARNA", title="Biru *berceloreng*", icon="star"),
    dict(kind="check", start=8.71, end=13.78, kicker="04 · KALIS AIR", title="Tak ada *masalah*",
         items=[("Waterproof, kalis air", 9.63), ("Hujan ribut", 11.20), ("Terjatuh dalam sungai", 12.00)]),
    dict(kind="check", start=13.78, end=19.64, kicker="05 · UJIAN", title="Cahaya *dalam air*",
         items=[("Rendam dalam air", 17.20), ("Tetap terang", 18.94)]),
    dict(kind="check", start=19.64, end=24.08, kicker="06 · MOD", title="Ada *3 mod*",
         items=[("Mod 1 – terang", 20.10), ("Mod 2 – malap sikit", 21.36), ("Mod 3 – berkelip-kelip", 23.28)]),
    dict(kind="check", start=24.08, end=29.70, kicker="07 · SESUAI", title="Sangat *sesuai*",
         items=[("Kaki pancing", 25.10), ("Jungle trekking", 26.30), ("Naik & panjat gunung", 27.60)]),
]
RAIL = dict(start=1.45, end=29.70,
            steps=[(1.45, "Selesa"), (4.04, "Laras"), (6.50, "Warna"), (8.71, "Kalis air"),
                   (13.78, "Dalam air"), (19.64, "3 mod"), (24.08, "Sesuai")])
# CTA mula pada "Sangat sesuai lampu ni" – klip habis terus selepas "beg kuning"
CTA = dict(start=29.70, button_at=31.74, button="Tekan *beg kuning*",
           items=["Waterproof, kalis air", "Boleh dongak & tunduk", "Ada 3 mod cahaya", "Sangat lasak"])
