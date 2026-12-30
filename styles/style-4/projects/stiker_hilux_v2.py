# Stiker Hilux – video ke-2 (Drive 1nD9zhpo0A1N5uaxVephCoEPYZn7JoKh1) – video pertama: stiker_hilux.py
# "dapat 2 pieces, satu pasang" perlahan (angin + bunyi kertas) → dikuatkan dalam raw_m.mp4, build guna raw_m.mp4:
#   ffmpeg -i raw.mp4 -c:v copy -af "highpass=f=180:enable='between(t,8.3,10.7)',volume=7dB:enable='between(t,8.3,10.7)',alimiter=limit=0.9:level=0" -c:a aac -b:a 192k raw_m.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (5.70, 5.88),    # jeda "kiri | bodi"
    (6.90, 7.71),    # "okey… haa" (sebelum "sekali")
    (10.68, 11.60),  # bunyi kertas + "okey… haa" ("pasang" bermula 11.65)
    (14.24, 14.45),  # jeda sebelum "berminat"
]
MIN_SILENCE = 0.6     # auto memotong "-x" perlahan dalam "Hilux" (1.27–1.39) → jeda dibuang manual
SRC_END = 18.20
TAIL = 1.1
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 16.08
HEAD_Y = 80
LABEL_Y = 46
CAPTION_Y = 1700      # bawah stiker putih
CAPTION_PILL = True   # batu/kertas putih di belakang kapsyen
CTA_DARK = True       # stiker putih di belakang teks CTA
PHOTO = dict(file="assets/products/stiker_hilux/kanan_kiri.jpg")   # gambar listing owner (rupa bila dah pasang)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.40, [("Stiker", 0.15, False), ("Hilux", 0.80, True)]),
    (2.34, [("sangat", 1.42, False), ("menarik", 1.86, True)]),
    (3.98, [("Stiker", 2.36, False), ("ni", 2.82, False), ("tampal", 3.06, True)]),
    (5.06, [("pada", 4.02, False), ("kanan", 4.66, True)]),
    (5.72, [("dan", 5.08, False), ("kiri", 5.26, True)]),
    (6.68, [("bodi", 5.76, False), ("kereta", 6.12, True)]),
    (7.80, [("Sekali", 6.77, False), ("beli", 7.27, False), ("dapat", 7.51, False)]),
    (8.76, [("2", 7.83, True), ("pieces", 8.09, True)]),
    (9.70, [("satu", 8.80, False), ("pasang", 9.10, True)]),
    (10.75, [("Pasang", 9.74, False), ("ni", 10.15, False), ("nampak", 10.43, False)]),
    (11.55, [("lebih", 10.77, False), ("garang", 10.99, True)]),
    (12.36, [("lebih", 11.59, False), ("menarik", 11.82, True)]),
]
HOOK = dict(end=3.00, x=40, y=40, kicker="Stiker body kereta", title="Hilux.", title_at=0.30,
            sub=[(G(("Sangat ", False), ("menarik", True), (".", False)), 1.42)])
LABELS = []
HEADLINES = [
    (4.95, 6.70, G(("Kanan ", False), ("& kiri", True), (" ✓", False))),
    (7.51, 9.15, G(("Dapat ", False), ("2 pieces", True))),
]
PANELS = [
    dict(start=9.74, end=12.38, label="bila dah pasang", title=("Nampak lebih", "garang."),
         items=[(10.15, "01", G(("Satu ", False), ("pasang", True))), (10.80, "02", G(("Kanan ", False), ("& kiri", True))),
                (11.59, "03", G(("Lebih ", False), ("menarik", True)))]),
]
CTA = dict(at=12.42, y=1150, kicker="KANAN & KIRI", name=[G(("Stiker", False)), G(("Hilux", True))],
           desc=G(("Sekali beli dapat ", False), ("2 pieces", True), (".", False)),
           button="Tekan beg kuning", button_at=12.65)
COVERS = [  # at = masa ASAL
    dict(at=3.0, label="stiker body", kicker="Nampak lebih garang", name=[G(("Stiker", False)), G(("Hilux", True))],
         points=[G(("Dapat ", False), ("2 pieces", True))], y=1300),
    dict(at=17.0, label="kanan & kiri", kicker="Satu pasang", name=[G(("Stiker", False)), G(("Hilux", True))],
         points=[G(("Lebih ", False), ("menarik", True))], y=1300),
]
