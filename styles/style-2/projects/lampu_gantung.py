# Lampu gantung rechargeable (Drive 1Lud-evNm1TpyJToF20uT45j-pvQCvikR)
REMOVE = [
    (9.30, 9.82),    # "okay, aa"
    (13.50, 14.00),  # "okay"
    (18.50, 19.27),  # "okay, aa"
    (22.46, 23.05),  # "okay"
]
SRC_END = 32.20
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 26.84
CAPTION_Y = 655

CAPTIONS = [
    (1.20, [("Lampu", 0.05, ""), ("gantung", 0.40, "")]),
    (2.40, [("rechargeable,", 1.20, "serif")]),
    (3.30, [("senang", 2.40, ""), ("dipakai,", 2.80, "box")]),
    (4.30, [("tak", 3.30, ""), ("payah", 3.55, ""), ("nak", 4.06, "")]),
    (5.00, [("tarik", 4.30, ""), ("wire,", 4.62, "")]),
    (5.85, [("nak", 5.02, ""), ("pasang", 5.22, ""), ("kabel.", 5.56, "box")]),
    (6.98, [("Just", 5.85, ""), ("bawa", 6.16, ""), ("sebiji", 6.50, "")]),
    (8.10, [("macam", 6.98, ""), ("ni", 7.38, ""), ("sahaja.", 7.58, "")]),
    (9.40, [("Dia", 8.14, ""), ("plastik", 8.54, "box"), ("sahaja,", 9.00, "")]),
    (10.25, [("jatuh,", 9.42, ""), ("dia", 9.95, "")]),
    (11.05, [("tak", 10.27, ""), ("pecah.", 10.58, "serif")]),
    (12.50, [("Kalau", 11.10, ""), ("yang", 11.50, ""), ("model", 11.70, ""), ("lama,", 12.10, "")]),
    (12.95, [("dia", 12.45, ""), ("kaca,", 12.62, "box")]),
    (14.00, [("jatuh", 12.98, ""), ("pecah.", 13.60, "")]),
    (15.20, [("Dia", 14.05, ""), ("lagi", 14.40, ""), ("selamat.", 14.65, "serif")]),
    (15.85, [("Nak", 15.25, ""), ("buka,", 15.55, "")]),
    (16.75, [("klik", 15.90, ""), ("kat", 16.25, ""), ("sini", 16.50, "")]),
    (17.60, [("sahaja,", 16.78, ""), ("dia", 17.10, ""), ("punya", 17.30, "")]),
    (18.05, [("suis.", 17.65, "box")]),
    (18.95, [("Mod", 18.08, ""), ("pertama,", 18.40, "")]),
    (19.95, [("sangat", 18.95, ""), ("terang.", 19.35, "box")]),
    (20.70, [("Mod", 19.98, ""), ("kedua,", 20.28, "")]),
    (21.80, [("dia", 20.68, ""), ("malap", 20.86, "box"), ("sikit.", 21.27, "")]),
    (22.40, [("Mod", 21.84, ""), ("ketiga,", 21.98, "")]),
    (23.80, [("dia", 22.42, ""), ("berkelip-kelip.", 22.67, "serif")]),
    (24.45, [("Apa", 23.85, ""), ("lagi?", 24.10, "")]),
    (25.25, [("Berminat,", 24.48, ""), ("klik", 25.00, "")]),
    (26.84, [("beg kuning", 25.25, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **lampu gantung**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.40, end=8.10, kicker="01 · MUDAH", title="Senang *dipakai*",
         items=[("Tak payah tarik wire", 4.62), ("Tak payah pasang kabel", 5.56), ("Bawa sebiji sahaja", 6.50)]),
    dict(kind="icon", start=8.10, end=11.05, kicker="02 · PLASTIK", title="Jatuh *tak pecah*", icon="shield"),
    dict(kind="vs", start=11.05, end=15.20, kicker="03 · LAGI SELAMAT", old="Kaca", new="Plastik", new_at=14.40),
    dict(kind="icon", start=15.20, end=18.05, kicker="04 · SUIS", title="Klik *sahaja*", icon="bolt"),
    dict(kind="check", start=18.05, end=23.80, kicker="05 · MOD", title="3 mod *cahaya*",
         items=[("Sangat terang", 19.35), ("Malap sikit", 20.86), ("Berkelip-kelip", 22.67)]),
]
RAIL = dict(start=2.40, end=23.80, steps=[(2.40, "Mudah"), (8.10, "Plastik"), (11.05, "Selamat"), (15.20, "Suis"), (18.05, "Mod")])
CTA = dict(start=23.80, button_at=24.48, button="Tekan *beg kuning*",
           items=["Rechargeable, tanpa wire", "Jatuh tak pecah", "3 mod cahaya"])
