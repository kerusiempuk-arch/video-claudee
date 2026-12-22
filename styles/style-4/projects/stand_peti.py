# Stand Beroda – stand peti sejuk boleh laras (Drive 1gOkSucZ0XWs_7ygTtHj7H_lQWIozqSbs)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.62),    # "haa" sebelum "Stand"
    (3.74, 5.02),    # "nak besar" kali kedua (simpan yang pertama, lengkap)
    (10.50, 11.04),  # "okey"
    (20.12, 24.62),  # "okey" + bunyi + "siap ada… balancing" (tergantung; simpan "siap ada untuk kita nak tengok balancing")
    (29.84, 30.30),  # "okay" sebelum "Harga"
]
SRC_END = 33.42
TAIL = 0.45           # video habis cepat lepas "beg kuning" → CTA mula awal supaya butang ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 24.36
HEAD_Y = 640          # berdiri, kepala di bucu atas → tajuk paras dada, atas produk
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk
PHOTO = dict(at=33.5, crop=(60, 1040, 1020, 830))   # seluruh stand (4 penjuru)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.44, [("Stand", 0.02, True), ("untuk", 0.38, False), ("peti sejuk", 0.62, True)]),
    (2.44, [("Ini", 1.54, False), ("boleh", 1.76, False), ("laras", 1.98, True)]),
    (3.06, [("nak", 2.44, False), ("besar", 2.62, True)]),
    (4.58, [("ataupun", 3.10, False), ("nak", 3.76, False), ("kecil", 4.00, True)]),
    (5.86, [("Ikut", 4.64, False), ("kesesuaian", 5.04, True)]),
    (6.96, [("saiz", 5.88, True), ("barang", 6.60, False)]),
    (8.08, [("yang kita", 6.98, False), ("nak", 7.30, False), ("letak", 7.44, False)]),
    # "belah/belakang" tak jelas → tak ditulis
    (9.95, [("Bagi", 8.30, False), ("bawah ni", 9.22, False)]),
    (10.86, [("dia", 10.02, False), ("ada", 10.20, False), ("roda", 10.36, True)]),
    (11.80, [("Dia", 10.92, False), ("boleh", 11.06, False), ("pusing", 11.26, True)]),
    (13.40, [("360", 11.80, True), ("darjah", 12.66, True)]),
    (14.40, [("Semua", 13.74, False), ("roda", 14.00, True)]),
    (15.24, [("empat", 14.42, True), ("penjuru", 14.68, True)]),
    (16.70, [("Dia ada", 15.38, False), ("stand", 15.68, True), ("untuk kekal", 15.88, False)]),
    (17.86, [("Siap ada", 16.80, False), ("untuk", 17.32, False)]),
    (19.20, [("kita nak", 17.90, False), ("tengok", 18.36, False), ("balancing", 18.64, True)]),
    (20.72, [("Dia macam", 19.56, False), ("sukatan", 19.98, True), ("air", 20.46, True)]),
    (21.40, [("macam itu", 20.76, False)]),
]
HOOK = dict(end=3.06, x=40, y=600, kicker="Untuk peti sejuk", title="Stand.", title_at=0.05,
            sub=[(G(("Boleh ", False), ("laras", True)), 1.76)])
LABELS = [  # (mula, tamat, teks)
    (3.10, 8.08, "boleh laras"),
    (8.30, 9.96, "bahagian bawah"),
    (10.02, 13.40, "ada roda"),
    (19.56, 21.40, "balancing"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.10, 4.60, G(("Besar ", False), ("& ", False), ("kecil.", True))),
    (4.64, 8.08, G(("Ikut ", False), ("saiz.", True))),
    # "Ada roda." → pil label sahaja (tajuk tutup roda yang ditunjuk)
    (10.92, 13.40, G(("Pusing ", False), ("360°", True))),
    (19.56, 21.40, G(("Macam ", False), ("sukatan air.", True))),
]
PANELS = [
    dict(start=13.72, end=19.42, label="ciri-ciri", title=("Semua", "siap ada."),
         items=[(14.00, "01", G(("Roda ", True), ("4 penjuru", False))),
                (15.68, "02", G(("Stand ", False), ("untuk kekal", True))),
                (18.36, "03", G(("Tengok ", False), ("balancing", True)))]),
]
CTA = dict(at=21.62, y=1150, kicker="HARGA SANGAT MURAH", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
           desc=G(("Boleh laras. ", False), ("Roda 360°", True), (".", False)),
           button="Tekan beg kuning", button_at=22.02)
COVERS = [  # at = masa ASAL
    dict(at=32.4, y=560, label="boleh laras", kicker="Ikut saiz barang", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
         points=[G(("Roda ", False), ("360°", True))]),
    dict(at=11.8, label="ada roda", kicker="Roda 4 penjuru", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
         points=[G(("Pusing ", False), ("360°", True)), G(("Siap ", False), ("balancing", True))]),
]
