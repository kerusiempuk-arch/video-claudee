# Lampu suluh lens warna (Drive 1DnxPbz0doF8LF1_laAra9S61rybI5UFD) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 2.34),   # senyap + "aku buka," pertama (gagap)
    (4.30, 4.95),   # "okey"
    (7.90, 13.35),  # "okey" + "aku pasang" pertama + jalan
    (18.55, 19.42), # bunyi pendek antara "lampu ni" / "Lampu ni"
    (23.94, 24.28), # "okey" selepas "dongak ke atas"
    (27.60, 28.45), # bunyi tak jelas ("aaa"?) selepas "hujan"
    (30.62, 31.02), # "okey" selepas "sangat sesuai"
    (34.14, 35.50), # "apa-apa aktiviti" pertama (ulangan)
]
SRC_END = 41.75        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.5         # kebanyakan tangan + produk

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 24.50
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}  # auto (0.5) terlalu terang di hujung (orang disuluh lampu)
# RAW = raw_blur.mp4 – plat kereta dikaburkan dengan tools/blur_plate_track.py:
#   --range 5.5:7.8 --seed 6.4:705,336,90,24 --seed 7.3:378,430,72,22 --range 13.3:14.4 --seed 13.4:190,305,76,20
#   --seed 13.5:265,310,76,20 --seed 13.6:340,318,78,22 --range 16.4:18.5 --seed 17.8:90,495,75,30

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.78, W_(("Aku", 0.00, False), ("buka", 0.24, True))),
    (1.90, W_(("lens", 0.78, True), ("dia", 1.32, False), ("ni", 1.62, False))),
    (2.32, W_(("dia", 1.96, False), ("akan", 2.02, False), ("jadi", 2.16, False))),
    (3.10, W_(("warna", 2.32, False), ("kuning", 2.58, True))),
    (3.88, W_(("Tengok", 3.18, False), ("aku", 3.42, False), ("suluh", 3.60, True))),
    (4.40, W_(("kat", 3.88, False), ("situ", 4.06, False))),
    (5.26, W_(("Aku", 4.46, False), ("pasang", 4.64, True))),
    (5.80, W_(("dia", 5.30, False), ("jadi", 5.56, False))),
    (6.62, W_(("warna", 5.80, False), ("biru", 6.06, True))),
    (7.86, W_(("Ikut", 6.68, False), ("warna", 6.98, False), ("lens", 7.48, True))),
    (8.76, W_(("pada", 7.86, False), ("lampu", 8.16, False), ("ni", 8.60, False))),
    (9.56, W_(("Lampu", 8.84, False), ("ni", 9.16, False), ("boleh", 9.36, False))),
    (10.36, W_(("tunduk", 9.56, True), ("ke", 9.86, False), ("bawah", 10.02, False))),
    (11.74, W_(("boleh", 10.42, False), ("dongak", 10.58, True), ("ke atas", 10.88, False))),
    (12.98, W_(("Di", 12.10, False), ("waktu", 12.18, False), ("malam", 12.38, True))),
    (14.10, W_(("berkabus", 12.98, True))),
    (14.66, W_(("hujan", 14.16, True))),
    (15.64, W_(("cahaya", 14.70, False), ("warna", 14.90, False), ("kuning", 15.18, True))),
    (16.80, W_(("sangat", 15.64, False), ("sesuai", 16.02, True))),
    (17.94, W_(("Nak", 17.00, False), ("bagi", 17.12, False), ("mancing", 17.34, True))),
    (19.30, W_(("camping", 18.32, True))),
    (20.64, W_(("semua", 19.38, False), ("aktiviti", 19.74, False))),
    (20.98, W_(("outdoor", 20.64, True))),
    (22.04, W_(("sangat", 20.98, False), ("sesuai", 21.38, True))),
    (23.30, W_(("lampu", 22.64, False), ("ni", 23.04, False))),
    (23.86, W_(("berminat?", 23.32, False))),
    (24.50, W_(("klik", 23.86, False), ("beg", 24.08, True), ("kuning", 24.18, True))),
]
HOOK = dict(end=6.62, y=100, kicker="lampu suluh tukar", title="warna",
            options=[("Lens kuning", "01"), ("Lens biru", "02")], select_at=[2.58, 6.06])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.68, 8.80, "kelebihan", "1 / 3", "warna ikut lens"),
    (8.80, 11.90, "kelebihan", "2 / 3", "boleh tunduk & dongak"),
    (12.00, 21.96, "kelebihan", "3 / 3", "sesuai malam & outdoor"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (6.98, 8.70, "kuning / biru ✓", 50, 250, 2.0),
    (9.56, 11.80, "tunduk ke bawah", 50, 260, 2.0),
    (10.58, 11.80, "dongak ke atas ✓", 80, 340, -1.5),
    (12.38, 14.66, "malam", 50, 260, 2.0),
    (12.98, 14.66, "berkabus", 80, 340, -1.5),
    (14.16, 14.66, "hujan ✓", 110, 420, 1.5),
    (17.34, 21.90, "mancing", 50, 260, 2.0),
    (18.32, 21.90, "camping", 80, 340, -1.5),
    (20.64, 21.90, "outdoor ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(15.18, 16.80, "kuning.", True)]
COVERS = [  # at = masa video ASAL
    dict(at=41.4, name="Lampu Suluh Lens", points=["lens kuning / biru", "tunduk & dongak", "sesuai outdoor"]),
    dict(at=30.0, name="Lampu Suluh Lens", points=["tukar warna lens", "malam & hujan", "mancing & camping"]),
]
CTA = dict(title="sesuai", title_at=22.10, title_y=840,  # muka tinggi dalam frame -> tajuk CTA di paras dada (bawah kapsyen), tak tutup muka
           card_at=22.25, card_y=1180,
           card_label="Lampu Suluh", name="Lampu Suluh Lens", tags="lens kuning · lens biru · boleh laras",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
