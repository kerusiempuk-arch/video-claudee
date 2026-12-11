# Paip Tangan Robot / paip mekanikal (Drive 1VkxFNjRwjwqS9md5kMakyO9OJbNauJVf)
REMOVE = [
    (0.00, 1.20),    # "Kenapa habis tu?" – sebelum mula
    (8.15, 9.25),    # bunyi + "okay"
    (12.15, 15.15),  # "okay, dia pusingan dia," – ulang, simpan "pusingan dia 360 darjah"
    (23.05, 24.25),  # "ya, okay"
    (31.30, 33.15),  # "ke seluruh lu-, atau" – ulang, simpan "ataupun ke seluruh lubang"
    (34.30, 35.65),  # "okay"
    (38.75, 43.75),  # CTA ambilan pertama – simpan ambilan terakhir yang terus ke "dapatkan di beg kuning"
]
TAIL = 1.0
PUNCH_Y = 0.25
END = 31.19
HEAD_Y = 160          # ada ruang atas kepala + pil label (800 menutup produk di dada)
LABEL_Y = 46
PHOTO = dict(at=3.5, crop=(120, 800, 1000, 760))   # paip zig-zag penuh dipegang di dada (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.30, [("Mekanikal", 0.56, False), ("paip,", 0.96, True)]),
    (2.66, [("ataupun", 1.48, False), ("aku", 2.00, False), ("panggil", 2.20, False)]),
    (3.90, [("paip", 2.66, False), ("tangan", 3.06, True), ("robot.", 3.38, True)]),
    (5.04, [("Ini", 3.98, False), ("kita", 4.28, False), ("sambung", 4.54, True)]),
    (6.70, [("kat", 5.04, False), ("wall", 5.36, False), ("ataupun", 5.64, False), ("dinding.", 6.08, True)]),
    (7.60, [("Boleh", 6.86, False), ("nak", 6.98, False), ("adjust,", 7.22, True)]),
    (8.34, [("nak", 7.64, False), ("turun,", 7.82, True)]),
    (9.00, [("nak", 8.38, False), ("naik.", 8.56, True)]),
    (9.76, [("Pusingan", 9.04, False), ("dia", 9.56, False)]),
    (11.55, [("360", 9.78, True), ("darjah.", 10.94, False)]),
    (12.68, [("Begitu", 11.66, False), ("juga", 12.02, False), ("bagi", 12.36, False)]),
    (13.76, [("kepala", 12.70, True), ("ni,", 13.24, False)]),
    (14.40, [("kita", 13.46, False), ("boleh", 13.78, False), ("pusing", 14.00, False)]),
    (15.96, [("360", 14.40, True), ("darjah.", 15.44, False)]),
    (16.92, [("Dan", 16.00, False), ("lagi", 16.34, False), ("satu,", 16.58, False)]),
    (18.38, [("untuk", 16.94, False), ("saluran,", 17.68, True)]),
    (19.56, [("untuk", 18.40, False), ("lubang", 18.68, False), ("air", 18.94, True), ("keluar.", 19.18, False)]),
    (20.74, [("Kita", 19.76, False), ("boleh", 19.94, False), ("nak", 20.14, False), ("laras", 20.38, True)]),
    (21.44, [("air", 20.76, False), ("keluar", 21.02, False)]),
    (21.90, [("ikut", 21.26, False), ("tengah", 21.46, True)]),
    (23.04, [("ataupun", 21.92, False), ("keseluruhan", 22.42, True)]),
    (23.58, [("lubang.", 23.04, False)]),
    (24.44, [("Nak", 23.60, False), ("buka", 23.76, True), ("dia,", 24.14, False)]),
    (25.84, [("tolak", 24.82, True), ("macam", 25.02, False), ("tu", 25.34, False), ("saja.", 25.58, False)]),
]
HOOK = dict(end=3.90, x=40, y=620, kicker="Paip mekanikal", title="Paip.", title_at=0.40,
            sub=[(G(("Tangan ", False), ("robot", True)), 3.06)])
LABELS = [  # (mula, tamat, teks)
    (3.98, 9.00, "cara pasang"),
    (9.04, 15.96, "pusingan"),
    (23.60, 25.84, "cara buka"),
]
HEADLINES = [
    (3.98, 6.80, G(("Sambung ", False), ("dinding.", True))),
    (6.86, 7.62, G(("Boleh ", False), ("adjust", True), (" ✓", False))),
    (7.64, 8.36, G(("Turun", True), (" ✓", False))),
    (8.38, 9.00, G(("Naik", True), (" ✓", False))),
    (9.04, 11.60, G(("Pusing ", False), ("360°.", True))),
    (11.66, 13.44, G(("Kepala", True), (" pun", False))),
    (13.46, 15.96, G(("Pusing ", False), ("360°", True), (" ✓", False))),
    (16.00, 17.66, G(("Lagi ", False), ("satu.", True))),
    (23.60, 24.78, G(("Nak ", False), ("buka?", True))),
    (24.82, 25.84, G(("Tolak ", False), ("saja.", True))),
]
PANELS = [
    dict(start=17.68, end=23.60, label="saluran air", title=("Laras", "air keluar."),
         items=[(18.40, "01", G(("Lubang ", False), ("air keluar", True))),
                (21.26, "02", G(("Ikut ", False), ("tengah", True))),
                (22.42, "03", G(("Keseluruhan ", False), ("lubang", True)))]),
]
CTA = dict(at=25.84, y=1150, kicker="PUSING 360°", name=[G(("Paip Tangan", False)), G(("Robot", True))],
           desc=G(("Sambung ke dinding. ", False), ("Laras air", True), (" ikut suka.", False)),
           button="Tekan beg kuning", button_at=27.00)
COVERS = [
    dict(at=46.5, label="paip mekanikal", kicker="Pusing 360°", name=[G(("Paip Tangan", False)), G(("Robot", True))],
         points=[G(("Pusing ", False), ("360°", True)), G(("Laras ", False), ("air keluar", True))]),
    dict(at=3.5, label="paip tangan robot", kicker="Boleh adjust", name=[G(("Paip Tangan", False)), G(("Robot", True))],
         points=[G(("Sambung ke ", False), ("dinding", True))]),
]
