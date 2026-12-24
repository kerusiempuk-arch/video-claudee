# Stiker Trooper (Drive 1HAwC-pneEHfDRdmU3TjibX8nFfoODroU)
# selepas build + cover: python3 -I styles/style-4/projects/stiker_trooper_assets/gambar.py <hf> <cover_dir>  (gambar listing di CTA + cover)
# RAW = raw_m.mp4: ayat akhir ditutup angin (jalur 600–1000 Hz) → tapis + kuatkan; senyap selepas "beg kuning":
#   ffmpeg -i raw.mp4 -c:v copy -af "equalizer=f=800:t=h:w=500:g=-14:enable='gte(t,12.98)',volume=9dB:enable='gte(t,12.98)',volume=0:enable='gte(t,14.64)'" -c:a aac -b:a 192k raw_m.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (3.00, 3.88),    # "atau pada…" tergagap (simpan "ataupun mana-mana tempat")
    (7.36, 8.28),    # "okay, pas…" + angin
    (9.64, 10.08),   # "okay"
]
SRC_END = 15.50
PAD = 0.12
MIN_SILENCE = 0.6
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 13.26
HEAD_Y = 130
LABEL_Y = 46
CAPTION_Y = 1640      # bawah stiker putih
PHOTO = dict(file="styles/style-4/projects/stiker_trooper_assets/listing.jpg")   # gambar listing owner (rekaan + dah dipasang)
G = lambda *p: list(p)
CAPTIONS = [
    (1.60, [("Stiker", 0.30, False), ("Trooper", 0.90, False)]),
    (2.95, [("pasang", 1.66, False), ("pada", 2.18, False), ("body", 2.42, False)]),
    (3.84, [("ataupun", 3.02, False), ("mana-mana", 3.46, False)]),
    (4.98, [("tempat", 3.87, False), ("yang", 4.19, False), ("sesuai", 4.33, False)]),
    (6.46, [("Sangat", 5.06, False), ("cantik", 5.35, False), ("stiker ni", 5.80, False)]),
    (7.82, [("Harga", 6.50, False), ("pun", 6.95, False), ("sangat", 7.09, False), ("murah", 7.37, True)]),
    (8.56, [("Sekali", 7.88, False), ("dapat", 8.20, False)]),
    (9.55, [("satu", 8.58, True), ("pasang", 8.87, True)]),
    (10.80, [("Nak", 9.62, False), ("pasang", 9.84, False), ("pun", 10.19, False), ("senang", 10.34, True)]),
]
HOOK = dict(end=4.95, x=40, y=14, kicker="Stiker body", title="Trooper.", title_at=0.30,
            sub=[(G(("Pasang pada ", False), ("body", True)), 1.66),
                 (G(("atau ", False), ("mana-mana", True), (" tempat.", False)), 3.02)])
LABELS = []
HEADLINES = [
    (5.06, 6.46, G(("Sangat ", False), ("cantik.", True))),
]
PANELS = [
    dict(start=6.50, end=10.80, label="stiker ni", title=("Stiker", "Trooper."),
         items=[(7.09, "01", G(("Harga ", False), ("murah", True))),
                (8.20, "02", G(("Dapat ", False), ("satu pasang", True))),
                (10.19, "03", G(("Senang ", False), ("pasang", True)))]),
]
SFX_QUIET = [(10.80, 12.60)]   # "Berminat, dapatkan di beg kuning" perlahan (angin)
CTA = dict(at=10.84, y=1150, kicker="SEKALI DAPAT SATU PASANG", name=[G(("Stiker", False)), G(("Trooper", True))],
           desc=G(("Harga murah. ", False), ("Senang pasang", True), (".", False)),
           button="Tekan beg kuning", button_at=11.05)
COVERS = [  # at = masa ASAL
    dict(at=13.0, y=1180, label="stiker body", kicker="Sangat cantik", name=[G(("Stiker", False)), G(("Trooper", True))],
         points=[G(("Dapat ", False), ("satu pasang", True))]),
    dict(at=2.0, y=1180, label="senang pasang", kicker="Harga murah", name=[G(("Stiker", False)), G(("Trooper", True))],
         points=[G(("Body · ", False), ("mana-mana tempat", True))]),
]
