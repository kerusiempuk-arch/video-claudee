# Headlamp waterproof (Drive 1sykwBCCy_Vd6hapOaVV2tItF5GrvRxTC) — Style 2
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>

REMOVE = [
    (2.75, 3.66),    # "okey, haa" selepas "tak besar sangat"
    (5.00, 5.79),    # "okey" selepas "selesa dipakai"
    (16.25, 16.535), # "okey" melekat depan "sekarang"
    (19.05, 20.45),  # "haa" + kamera bergerak ke baldi
    (22.60, 24.225), # senyap + "haa"
    (30.10, 31.27),  # "okey, haa" sebelum "yang geng-geng"
    (36.45, 37.28),  # "okey, haa" sebelum "tak ada masalah"
]
SRC_END = 42.25
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}  # dinding terang (YAVG 119) tapi muka gelap

END = 33.49
CAPTION_Y = 655
CAPTION_YS = [(0, 655), (23.78, 765), (29.24, 655)]  # label rail "Sesuai" separas caption – turunkan sekejap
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
    (16.00, [("cahaya", 14.98, "box"), ("dalam", 15.40, ""), ("air.", 15.70, "")]),
    (16.80, [("Tengok", 16.02, ""), ("ni,", 16.33, "")]),
    (18.20, [("aku", 16.82, ""), ("rendam", 16.98, "box"), ("dalam", 17.38, ""), ("air.", 17.73, "")]),
    (19.40, [("Tengok,", 18.22, ""), ("terang.", 18.72, "serif")]),
    (20.53, [("Ni", 19.42, ""), ("mod", 19.63, ""), ("pertama,", 19.88, "box")]),
    (21.96, [("mod kedua", 20.55, "box"), ("dia", 20.96, ""), ("malap", 21.14, ""), ("sikit,", 21.44, "")]),
    (23.78, [("mod ketiga", 21.98, "box"), ("dia", 22.88, ""), ("berkelip-kelip.", 23.06, "serif")]),
    (24.63, [("Yang", 23.80, ""), ("geng-geng", 24.05, "")]),
    (25.59, [("kaki pancing,", 24.65, "box")]),
    (27.01, [("yang", 25.61, ""), ("jungle trekking,", 25.85, "box")]),
    (28.53, [("naik gunung,", 27.03, ""), ("panjat gunung", 27.50, "box"), ("tu,", 28.20, "")]),
    (29.23, [("tak ada", 28.56, ""), ("masalah.", 28.85, "")]),
    (30.65, [("Sangat sesuai", 29.25, "serif"), ("lampu", 30.05, ""), ("ni.", 30.35, "")]),
    (31.67, [("Dia", 30.67, ""), ("sangat", 30.83, ""), ("lasak.", 31.10, "box")]),
    (33.49, [("Berminat,", 31.69, ""), ("dapatkan", 32.13, ""), ("di", 32.35, ""), ("beg kuning.", 32.47, "serif")]),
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
    dict(kind="check", start=13.78, end=19.42, kicker="05 · UJIAN", title="Cahaya *dalam air*",
         items=[("Rendam dalam air", 16.98), ("Tetap terang", 18.72)]),
    dict(kind="check", start=19.42, end=23.78, kicker="06 · MOD", title="Ada *3 mod*",
         items=[("Mod 1 – terang", 19.88), ("Mod 2 – malap sikit", 21.14), ("Mod 3 – berkelip-kelip", 23.06)]),
    dict(kind="check", start=23.78, end=29.25, kicker="07 · SESUAI", title="Sangat *sesuai*",
         items=[("Kaki pancing", 24.65), ("Jungle trekking", 25.85), ("Naik & panjat gunung", 27.15)]),
]
RAIL = dict(start=1.45, end=29.25,
            steps=[(1.45, "Selesa"), (4.04, "Laras"), (6.50, "Warna"), (8.71, "Kalis air"),
                   (13.78, "Dalam air"), (19.42, "3 mod"), (23.78, "Sesuai")])
# CTA mula pada "Sangat sesuai lampu ni" – klip habis terus selepas "beg kuning"
CTA = dict(start=29.25, button_at=31.29, button="Tekan *beg kuning*",
           items=["Waterproof, kalis air", "Boleh dongak & tunduk", "Ada 3 mod cahaya", "Sangat lasak"])
# Cover: python3 -I tools/cover/make_cover.py <raw.mp4> 13.0 <cover.png> --style 2 --kicker "kalis air · 3 mod cahaya" \
#   --title "Headlamp *waterproof*" --pills "Tahan dalam air,Dongak & tunduk" --y 640
