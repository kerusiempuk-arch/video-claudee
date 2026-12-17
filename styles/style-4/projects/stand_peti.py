# Stand peti sejuk & mesin basuh boleh laras (Drive 1PmB7vVhcr9l3K1Peoa3m_S5FfhTKJc32)
REMOVE = [
    (0.00, 0.86),    # ketawa sebelum "Stand"
    (2.45, 3.25),    # bunyi tanpa perkataan
    (16.20, 18.08),  # "okay" + "aduh"
    (21.20, 21.70),  # "okay"
    (26.30, 28.55),  # "Berminat" pertama (ambilan tak lengkap)
]
SRC_END = 31.55
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.21
HEAD_Y = 800          # mencangkung, kepala di bahagian atas frame (shot lebar + punch-in)
LABEL_Y = 46
PHOTO = dict(at=1.0, crop=(0, 640, 1080, 820))   # gambar produk (kad condong panel + CTA)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.55, [("Stand", 0.00, False), ("untuk", 0.70, False), ("peti sejuk", 0.98, True)]),
    (2.48, [("Untuk", 1.76, False), ("mesin basuh", 1.94, True)]),
    (3.05, [("pun", 2.48, False), ("boleh", 2.66, False)]),
    (4.05, [("Boleh", 3.10, False), ("laras", 3.56, True)]),
    (4.74, [("Nak", 4.00, False), ("besar", 4.12, True)]),
    (5.50, [("nak", 4.76, False), ("kecil", 4.92, True)]),
    (6.58, [("Ikut", 5.58, False), ("kesesuaian", 5.82, False)]),
    (7.20, [("saiz", 6.64, True), ("barang", 6.86, False)]),
    (8.00, [("yang", 7.16, False), ("kita", 7.26, False), ("nak letak", 7.46, False)]),
    (8.95, [("Bawah", 8.06, False), ("dia", 8.72, False), ("ada", 8.86, False)]),
    (9.75, [("roda", 8.98, True), ("dia", 9.36, False)]),
    (10.25, [("Boleh", 9.82, False), ("pusing", 9.98, False)]),
    (11.72, [("360", 10.24, True), ("darjah", 11.02, False)]),
    (12.30, [("Dan", 11.78, False), ("juga", 11.92, False), ("kita", 12.12, False)]),
    (13.35, [("boleh", 12.34, False), ("nak", 12.52, False), ("lock", 12.76, True), ("dia", 12.96, False)]),
    (14.20, [("Ada", 13.40, False), ("bacaan", 13.52, False)]),
    (15.10, [("untuk", 14.00, False), ("balancing", 14.22, True)]),
    (16.40, [("untuk", 15.22, False), ("seimbangkan", 15.48, True)]),
    (17.10, [("Ada", 16.50, False), ("span", 16.62, True)]),
    (18.05, [("Dia", 17.24, False), ("sangat", 17.38, False), ("kuat", 17.68, True)]),
    (18.88, [("Boleh", 18.10, False), ("tampung", 18.28, False), ("beban", 18.58, False)]),
    (20.20, [("sampai", 18.88, False), ("500 kilogram", 19.16, True)]),
]
HOOK = dict(end=3.05, x=40, y=620, kicker="Boleh laras", title="Stand.", title_at=0.30,
            sub=[(G(("Untuk ", False), ("peti sejuk", True), (",", False)), 0.98),
                 (G(("mesin basuh", True), (" pun boleh.", False)), 1.94)])
LABELS = [  # (mula, tamat, teks) – pil mono kiri atas
    (3.10, 8.00, "boleh laras"),
    (8.06, 13.35, "bawah dia"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.10, 4.10, G(("Boleh ", False), ("laras.", True))),
    (4.12, 4.74, G(("Nak ", False), ("besar", True), (" ✓", False))),
    (4.76, 5.56, G(("Nak ", False), ("kecil", True), (" ✓", False))),
    (5.58, 8.00, G(("Ikut ", False), ("saiz.", True))),
    (8.06, 9.78, G(("Ada ", False), ("roda.", True))),
    (9.82, 11.74, G(("Pusing ", False), ("360°", True), (" ✓", False))),
    (11.78, 13.35, G(("Boleh ", False), ("lock", True), (" ✓", False))),
]
PANELS = [
    dict(start=13.40, end=20.25, label="stand ni", title=("Sangat", "kuat."),
         items=[(13.52, "01", "Bacaan balancing"), (16.50, "02", "Ada span"), (18.10, "03", G(("Tampung ", False), ("500 kg", True)))]),
]
CTA = dict(at=20.30, y=1150, kicker="BOLEH LARAS", name=[G(("Stand", False)), G(("Beroda", True))],
           desc=G(("Peti sejuk · mesin basuh. ", False), ("Tampung 500 kg", True), (".", False)),
           button="Tekan beg kuning", button_at=20.82)
COVERS = [  # at = masa video ASAL
    dict(at=30.8, label="boleh laras", kicker="Peti sejuk · mesin basuh", name=[G(("Stand", False)), G(("Beroda", True))],
         points=[G(("Tampung ", False), ("500 kg", True))]),
    dict(at=13.0, label="bawah dia", kicker="Pusing 360°", name=[G(("Stand", False)), G(("Beroda", True))],
         points=[G(("Ada ", False), ("roda", True), (" · boleh lock", False))]),
]
