# Puzzle Matematik (Drive 1WeQd6d9ZTKXUtig0it9SQFKmbBxWf_SX)
# RAW = raw_b.mp4 (cerah + kurangkan rona biru):
#   ffmpeg -i raw.mp4 -vf "fps=30,curves=all='0/0 0.1/0.13 0.3/0.42 0.6/0.76 1/1',colorbalance=rm=.10:bm=-.05:rh=.06:bh=-.03,eq=saturation=1.12" -c:v libx264 -preset veryfast -crf 14 -g 15 -pix_fmt yuv420p -c:a copy raw_b.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.22),    # senyap awal
    (1.50, 2.25),    # "aa"
    (3.64, 3.85),    # "aa" sebelum "bagi"
    (7.36, 7.60),    # "aa" sebelum "dengan"
    (14.03, 14.285), # "aa" sebelum "boleh"
    (15.25, 17.07),  # "okay" + "aa, dan ada…" (cubaan pertama)
    (20.55, 21.00),  # nafas
    (23.30, 25.895),  # "okay" + "boleh pusing" (ulang) + "sambil" gagap
    (29.14, 29.60),  # "okay"
]
PAD = 0.12
MIN_SILENCE = 0.36
SRC_END = 34.86     # sebelum bunyi klik di hujung
TAIL = 0.45
PUNCH_Y = 0.5
BRIGHTEN = None

# ---------- overlay – masa ikut video SELEPAS dipotong
# tangan + produk sahaja (tiada muka), produk di bahagian atas/tengah → semua teks di bawah produk
HEAD_Y = 1400
LABEL_Y = 1310
CAPTION_Y = 1580
SHADE = True
CTA_DARK = True
END = 26.97
PHOTO = dict(at=9.6, crop=(10, 310, 940, 720))
G = lambda *p: list(p)
CAPTIONS = [
    (1.45, [("Puzzle", 0.10, True), ("matematik", 0.58, True)]),
    (2.68, [("belajar", 1.54, False), ("sambil", 1.78, False), ("bermain", 2.12, True)]),
    (3.70, [("bagi", 2.72, False), ("ke", 3.06, False), ("anak-anak", 3.22, True)]),
    (4.95, [("yang", 3.70, False), ("baru", 3.90, False), ("nak", 4.14, False), ("mengenal,", 4.34, False)]),
    (6.20, [("nak", 4.98, False), ("belajar", 5.12, False), ("nombor", 5.44, True), ("tu", 5.92, False)]),
    (7.26, [("dengan", 6.28, False), ("warna-warni", 6.52, True)]),
    (7.95, [("macam", 7.28, False), ("ni", 7.56, False)]),
    (8.80, [("lebih", 8.02, False), ("menarik", 8.18, True)]),
    (9.86, [("Ada", 8.92, False), ("nombor", 9.22, True), ("asas", 9.54, True)]),
    (10.36, [("kat", 9.86, False), ("sini,", 10.04, False)]),
    (12.24, [("daripada", 10.42, False), ("0", 10.78, True), ("sampai", 11.28, False), ("9", 11.70, True)]),
    (13.08, [("boleh", 12.30, False), ("pusing", 12.52, True)]),
    (13.88, [("Dan", 13.16, False), ("ada", 13.42, False), ("juga", 13.64, False)]),
    (15.42, [("operasi", 13.88, True), ("asas", 14.76, True)]),
    (16.50, [("tambah,", 15.46, False), ("tolak,", 15.98, False)]),
    (17.75, [("darab,", 16.68, False), ("bahagi", 17.08, False)]),
    (18.68, [("dan", 17.88, False), ("sama", 18.06, False), ("dengan", 18.26, False)]),
    (20.12, [("Sambil", 18.78, False), ("anak", 19.08, False), ("bermain", 19.28, True), ("tu,", 19.86, False)]),
    (21.00, [("dia", 20.24, False), ("boleh", 20.38, False), ("belajar", 20.56, True)]),
    (21.90, [("mengenai", 21.00, False), ("nombor", 21.34, True)]),
]
HOOK = dict(end=3.62, x=40, y=1230, kicker="Puzzle matematik", title="Belajar.", title_at=0.3,
            sub=[(G(("sambil ", False), ("bermain", True)), 1.78)])
LABELS = [
    (3.70, 6.20, "untuk anak-anak"),
    (6.28, 8.80, "warna-warni"),
    (8.92, 13.08, "nombor asas"),
    (18.78, 21.90, "sambil bermain"),
]
HEADLINES = [
    (4.30, 6.20, G(("Kenal ", False), ("nombor.", True))),
    (6.40, 8.80, G(("Lebih ", False), ("menarik.", True))),
    (9.22, 12.22, G(("Nombor ", False), ("0–9", True), (" ✓", True))),
    (12.30, 13.10, G(("Boleh ", False), ("pusing", True), (" ✓", True))),
    (18.90, 21.88, G(("Main sambil ", False), ("belajar.", True))),
]
PANELS = [
    dict(start=13.16, end=18.70, label="ada juga", title=("Operasi", "asas."),
         items=[(15.46, "01", "Tambah  +"), (15.98, "02", "Tolak  −"), (16.68, "03", "Darab  ×"),
                (17.08, "04", "Bahagi  ÷"), (18.06, "05", "Sama dengan  =")]),
]
CTA = dict(at=21.94, y=1190, kicker="HARGA SANGAT MURAH", name=[G(("Puzzle", False)), G(("Matematik", True))],
           desc=G(("Nombor 0–9. ", False), ("Operasi asas", True), (".", False)), button="Tekan beg kuning", button_at=23.35,
           photo_y=130)
COVERS = [
    dict(at=9.6, y=1170, label="untuk anak-anak", kicker="Belajar sambil bermain",
         name=[G(("Puzzle", False)), G(("Matematik", True))], points=["Nombor 0–9", "Operasi asas"]),
    dict(at=18.4, y=1170, label="mainan belajar", kicker="Belajar sambil bermain",
         name=[G(("Puzzle", False)), G(("Matematik", True))], points=["Tambah, tolak, darab, bahagi", "Boleh pusing"]),
]
