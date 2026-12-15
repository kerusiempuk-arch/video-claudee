# Stand / tapak mesin basuh beroda (Drive 1eIKyaiZJRJmsP-pKYPWVhOb_8Ua4yhNr) — produk sama pernah: style-3/projects/stand_peti.py
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (10.95, 11.95),  # "okay, aa"
    (22.70, 24.30),  # "okay" + jeda
    (26.40, 31.38),  # "Berminat dengan… dekatlah. Bila abah tunjuk…" (ambilan CTA tergantung)
]
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 25.43
HEAD_Y = 800          # mencangkung, kepala di bucu atas frame → tajuk paras dada
LABEL_Y = 46
PHOTO = dict(at=1.0, crop=(200, 300, 880, 670))   # tapak + roda dekat
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.38, [("Ini", 0.00, False), ("tapak", 0.66, False)]),
    (2.50, [("mesin", 1.10, False), ("basuh", 1.38, True), ("ataupun", 1.86, False)]),
    (3.20, [("stand", 2.50, True)]),
    (4.10, [("Nak", 3.26, False), ("pasang", 3.38, False)]),
    (4.64, [("nak", 4.10, False), ("letak", 4.16, False), ("kat", 4.50, False)]),
    (5.70, [("peti", 4.64, False), ("sejuk", 4.88, True), ("pun", 5.12, False), ("boleh", 5.34, False)]),
    (6.74, [("Ini", 6.02, False), ("aku", 6.24, False), ("letak", 6.42, False)]),
    (8.00, [("kat", 6.74, False), ("mesin", 6.90, False), ("basuh", 7.14, True), ("rumah", 7.44, False), ("aku", 7.70, False)]),
    (8.80, [("Boleh", 8.18, False), ("lock", 8.44, True)]),
    (9.95, [("supaya", 8.80, False), ("dia", 9.12, False), ("tak", 9.28, False), ("bergerak", 9.46, True)]),
    (10.70, [("Tengok", 10.06, False)]),
    (12.40, [("Nak", 11.24, False), ("gerak", 11.44, False), ("ke", 11.64, False), ("depan", 11.80, True), ("boleh", 12.06, False)]),
    (14.00, [("nak", 12.52, False), ("gerak", 12.70, False), ("ke", 12.92, False), ("belakang", 13.08, True), ("boleh", 13.46, False)]),
    (15.50, [("Dia", 14.28, False), ("ada", 14.40, False), ("roda", 14.54, True), ("kat", 14.94, False), ("bawah", 15.12, False)]),
    (16.95, [("Dengan", 15.56, False), ("ada", 15.80, False), ("stand", 16.08, True), ("macam", 16.30, False), ("ni", 16.58, False)]),
    (18.00, [("senang", 17.06, False), ("kita", 17.24, False), ("nak", 17.46, False), ("cuci", 17.64, True)]),
    (18.80, [("bahagian", 18.02, False), ("bawah", 18.34, True)]),
    (19.66, [("bahagian", 18.82, False), ("tepi", 19.10, True)]),
    (20.70, [("Sangat", 19.70, False), ("stabil", 20.00, True)]),
    (21.64, [("dia", 20.82, False), ("sangat", 20.94, False), ("kuat", 21.26, True)]),
]
HOOK = dict(end=3.20, x=40, y=110, kicker="Tapak mesin basuh", title="Stand.", title_at=0.30,
            sub=[(G(("Ada ", False), ("roda", True), (" · boleh ", False), ("lock", True), (".", False)), 1.10)])
LABELS = [  # (mula, tamat, teks)
    (3.26, 8.10, "boleh letak"),
    (8.18, 9.95, "kunci roda"),
    (10.06, 14.20, "senang gerak"),
    (19.70, 21.64, "tapak stand"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.64, 6.00, G(("Peti ", False), ("sejuk", True), (" ✓", False))),
    (6.90, 8.10, G(("Mesin ", False), ("basuh", True), (" ✓", False))),
    (8.18, 9.95, G(("Boleh ", False), ("lock.", True))),
    (11.24, 12.45, G(("Ke ", False), ("depan", True), (" ✓", False))),
    (12.52, 14.20, G(("Ke ", False), ("belakang", True), (" ✓", False))),
    (19.70, 20.78, G(("Sangat ", False), ("stabil.", True))),
    (20.82, 21.64, G(("Sangat ", False), ("kuat.", True))),
]
PANELS = [
    dict(start=14.28, end=19.66, label="bahagian bawah", title=("Ada", "roda."),
         items=[(14.54, "01", "Roda di bawah"), (17.06, "02", "Senang cuci"),
                (18.02, "03", G(("Bawah ", False), ("& tepi", True)))]),
]
CTA = dict(at=21.68, y=1150, kicker="SENANG GERAK", name=[G(("Stand", False)), G(("Mesin Basuh", True))],
           desc=G(("Ada roda. ", False), ("Boleh lock", True), (" · stabil.", False)),
           button="Tekan beg kuning", button_at=22.30)
COVERS = [  # at = masa video ASAL
    dict(at=33.0, label="tapak stand", kicker="Ada roda · boleh lock", name=[G(("Stand", False)), G(("Mesin Basuh", True))],
         points=[G(("Senang ", False), ("gerak", True), (" · senang cuci", False))]),
    dict(at=1.0, label="boleh letak", kicker="Senang gerak", name=[G(("Stand", False)), G(("Mesin Basuh", True))],
         points=[G(("Mesin basuh · ", False), ("peti sejuk", True)), G(("Sangat ", False), ("stabil", True), (" & kuat", False))]),
]
