# Stand peti sejuk beroda boleh laras, ada span (Drive 1TWe5bVUv_moUGrfNJoNgI0BK6M0cwwZQ) — produk serupa: stand_peti.py (Style 3) — final dihantar
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.22, 6.10),    # "ni… letak kat bawah ni…" ambilan pertama – simpan yang kedua
    (7.36, 8.36),    # "dia boleh nak ge-" tergantung → "Kita boleh nak gerak peti sejuk ni…"
    (11.60, 12.25),  # "okey" sebelum "Senang"
    (13.72, 14.34),  # bunyi "okey" sebelum "Ini ada roda"
    (15.52, 16.52),  # bunyi/filler sebelum "Lepas itu"
    (21.54, 24.38),  # "nak panjang, nak pendek" ulang + "ok"/"ha"
    (26.10, 26.34),  # "haa" sebelum "Jadinya"
    (30.40, 30.72),  # "haa" sebelum "dia lebih selamat"
]
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.78
# duduk bersila, kepala di atas frame (dagu ~730), produk di riba/lantai → tajuk di dada
HEAD_Y = 860
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=13.6, crop=(360, 1110, 720, 548))   # stand dengan roda nampak
G = lambda *p: list(p)
CAPTIONS = [
    (1.70, [("Stand", 0.05, True), ("untuk", 0.70, False), ("peti", 1.06, True), ("sejuk.", 1.28, True)]),
    (2.98, [("Letak", 1.92, False), ("kat", 2.18, False), ("bawah", 2.38, True), ("ni,", 2.78, False)]),
    (4.80, [("kita", 3.00, False), ("boleh", 3.24, False), ("gerak", 3.64, True), ("peti", 3.88, False), ("sejuk", 4.16, False), ("ni", 4.46, False)]),
    (6.10, [("ke", 4.82, False), ("depan,", 4.92, True), ("ke", 5.28, False), ("belakang.", 5.46, True)]),
    (7.66, [("Senang", 6.14, False), ("nak", 6.42, False), ("cuci", 6.60, True), ("bahagian", 6.90, False), ("bawah.", 7.18, False)]),
    (8.76, [("Dia", 7.76, False), ("ada", 7.84, False), ("roda", 7.94, True), ("dia.", 8.40, False)]),
    (10.30, [("Lepas", 8.98, False), ("tu,", 9.08, False), ("dia", 9.40, False), ("boleh", 9.46, False), ("laras.", 9.62, True)]),
    (11.44, [("Kita", 10.56, False), ("nak", 10.76, False), ("panjang,", 10.90, True)]),
    (12.28, [("nak", 11.56, False), ("pendek.", 11.72, True)]),
    (13.62, [("Begitu", 12.36, False), ("juga", 12.56, False), ("yang", 12.80, False), ("sini.", 13.02, False)]),
    (15.46, [("Bahagian", 13.80, False), ("atas", 14.08, False), ("ni", 14.42, False), ("dia", 14.58, False), ("ada", 14.72, False), ("span.", 14.88, True)]),
    (16.68, [("Jadinya,", 15.48, False), ("sentuh", 16.10, False), ("dengan", 16.46, False)]),
    (18.62, [("bahagian", 16.70, False), ("bodi", 17.04, True), ("peti", 17.48, False), ("sejuk", 17.72, False), ("bawah", 18.02, False), ("pun,", 18.46, False)]),
    (19.66, [("dia", 18.54, False), ("lebih", 18.84, False), ("selamat.", 19.06, True)]),
]
HOOK = dict(end=2.96, x=40, y=790, kicker="Untuk peti sejuk", title="Stand.", title_at=0.05,
            sub=[(G(("Letak ", False), ("kat bawah", True)), 1.92)])
LABELS = [
    (3.00, 6.08, "beroda"),
    (10.60, 13.60, "boleh laras"),
    (13.80, 15.41, "bahagian atas"),
]
HEADLINES = [
    (3.24, 4.80, G(("Senang ", False), ("gerak.", True))),
    (4.82, 6.10, G(("Depan, ", False), ("belakang", True), (" ✓", False))),
    (6.14, 7.70, G(("Senang ", False), ("cuci", True), (" ✓", False))),
    (7.76, 8.90, G(("Ada ", False), ("roda.", True))),
    (9.40, 10.52, G(("Boleh ", False), ("laras.", True))),
    (10.60, 11.50, G(("Nak ", False), ("panjang", True), (" ✓", False))),
    (11.56, 13.60, G(("Nak ", False), ("pendek", True), (" ✓", False))),
    (14.58, 15.46, G(("Ada ", False), ("span.", True))),
]
PANELS = [
    dict(start=15.44, end=19.72, label="stand peti sejuk", title=("Ada", "span."),
         items=[(15.76, "01", G(("Span di ", False), ("bahagian atas", True))),
                (17.04, "02", G(("Sentuh ", False), ("bodi peti sejuk", True))),
                (18.84, "03", G(("Lebih ", False), ("selamat", True)))]),
]
CTA = dict(at=19.76, y=1150, kicker="BERODA · BOLEH LARAS", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
           desc=G(("Senang gerak. Senang cuci. ", False), ("Ada span", True), (".", False)),
           button="Tekan beg kuning", button_at=20.56, photo_y=690)
COVERS = [
    dict(at=32.8, y=570, label="beroda", kicker="Boleh laras · ada span", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
         points=[G(("Senang ", False), ("gerak & cuci", True))]),
    dict(at=13.6, y=650, label="ada roda", kicker="Senang gerak", name=[G(("Stand", False)), G(("Peti Sejuk", True))],
         points=[G(("Boleh ", False), ("laras", True))]),
]
