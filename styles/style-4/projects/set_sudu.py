# Set Sudu Travel (Drive 12W-vF2HhWMCVUTO-H0Pam6bpMSWfdngq)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (6.56, 13.50),   # "okay… kita tengok dalam" (ulang) + jeda buka kotak + "haa" → terus ke "Spoon"
    (18.16, 18.36),  # jeda selepas "chopstick" ("-stick" habis 18.03, jangan potong awal)
    (22.96, 23.12),  # jeda selepas "memudah-kan" ("-kan" 22.66–22.9 sebahagian perkataan)
]
SRC_END = 30.75
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.93
HEAD_Y = 980          # berdiri, baju kuning/hitam: tajuk di bahagian hitam baju, atas produk (pinggang)
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk
CAPTION_PILL = True   # kotak merah jambu di belakang kapsyen semasa close-up
PHOTO = dict(at=17.4, crop=(60, 830, 1000, 790))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [
    (1.24, [("Set", 0.05, False), ("sudu", 0.40, True)]),
    (1.86, [("untuk", 0.96, False), ("travel", 1.26, True)]),
    (3.04, [("ataupun", 1.90, False), ("bagi ke", 2.34, False), ("anak", 2.82, True)]),
    (3.96, [("untuk", 3.05, False), ("bekal", 3.32, True)]),
    (5.02, [("bawa", 3.98, False), ("ke", 4.20, False), ("sekolah", 4.40, True)]),
    (6.56, [("Kita", 5.06, False), ("tengok", 5.34, False), ("isi dalam", 5.60, True), ("dia", 6.14, False)]),
    (7.34, [("Spoon", 6.72, True)]),
    (8.34, [("garpu", 7.40, True)]),
    (8.94, [("sudu", 8.40, True)]),
    (9.96, [("dan", 8.96, False), ("satu", 9.14, False), ("pasang", 9.42, False)]),
    (11.05, [("chopstick", 9.98, True)]),
    (12.08, [("Untuk", 11.14, False), ("bawa", 11.50, False), ("pergi", 11.82, False)]),
    (13.80, [("travel", 12.10, True), ("ataupun", 12.54, False), ("outstation", 12.98, True)]),
    (14.52, [("Lagi", 13.95, False), ("senang", 14.14, True)]),
    (15.58, [("lagi", 14.56, False), ("memudahkan", 14.70, True)]),
    (17.30, [("ataupun", 15.76, False), ("bagi ke", 16.16, False), ("anak sekolah", 16.60, True)]),
    (18.32, [("untuk", 17.32, False), ("bawa", 17.52, False), ("bekal", 17.70, True)]),
]
HOOK = dict(end=4.98, x=40, y=850, kicker="Lagi senang, lagi mudah", title="Set sudu.", title_at=0.30,
            sub=[(G(("Untuk ", False), ("travel", True)), 1.26),
                 (G(("& bekal ", False), ("sekolah", True), (".", False)), 3.32)])
LABELS = [
    (6.62, 11.00, "isi dalam"),   # close-up isi kotak → tiada tajuk supaya sudu/garpu nampak
]
HEADLINES = [
    (5.06, 6.54, G(("Tengok ", False), ("isi dalam.", True))),
    (16.60, 17.48, G(("Anak ", False), ("sekolah", True), (" ✓", False))),
    (17.52, 18.36, G(("Bawa ", False), ("bekal", True), (" ✓", False))),
]
PANELS = [
    dict(start=11.10, end=15.72, label="set sudu", title=("Lagi", "senang."),
         items=[(12.10, "01", G(("Bawa ", False), ("travel", True))),
                (12.98, "02", G(("Pergi ", False), ("outstation", True))),
                (14.70, "03", G(("Lagi ", False), ("memudahkan", True)))]),
]
CTA = dict(at=18.40, y=1230, kicker="TRAVEL & BEKAL", name=[G(("Set", False)), G(("Sudu", True))],
           desc=G(("Spoon, garpu & ", False), ("chopstick", True), (".", False)),
           button="Tekan beg kuning", button_at=19.20)
COVERS = [  # at = masa ASAL; nama satu baris – muat di bahagian hitam baju, atas produk
    dict(at=1.1, y=830, label="travel & bekal", kicker="Lagi senang", name=[G(("Set ", False), ("Sudu", True))], points=[]),
    dict(at=17.4, y=250, label="isi dalam", kicker="", name=[G(("Set ", False), ("Sudu", True))],
         points=[G(("Spoon, garpu & ", False), ("chopstick", True))]),
]
