# Fail A4 Berzip (Drive 1EnlynGed7ME3YAomOMneeGAPuJx3R2AY)
REMOVE = [
    (0.00, 0.80),    # "haa"
    (2.32, 2.99),    # "haa"
    (5.18, 6.18),    # "okey, haa"
    (9.08, 10.02),   # "okey, haa"
    (15.68, 16.30),  # "haa"
    (18.72, 19.66),  # "haa"
]
# video mentah: senyapkan bunyi selepas 26.62 dahulu (orang bercakap lagi selepas "kuning"):
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,26.62)'" -c:a aac raw_m.mp4
SRC_END = 27.60
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 20.55
HEAD_Y = 800          # kepala di atas frame → tajuk paras dada
CAPTION_Y = 1640
LABEL_Y = 46
PHOTO = dict(at=9.9, crop=(340, 720, 740, 560))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.54, [("Fail", 0.03, False), ("A4", 0.25, False), ("berzip", 0.90, True)]),
    (2.40, [("Warna", 1.56, False), ("cerah", 1.98, True)]),
    (3.62, [("Boleh", 2.43, False), ("nampak", 2.62, True), ("kat dalam", 3.10, False)]),
    (4.26, [("Nak", 3.64, False), ("buka", 3.83, True)]),
    (5.42, [("Zip", 4.31, True), ("saja", 4.62, False), ("macam ni", 4.98, False)]),
    (6.30, [("Nak", 5.51, False), ("tutup", 5.66, True), ("ni", 6.04, False)]),
    (7.98, [("Nak letak", 6.34, False), ("kertas kerja", 6.96, True), ("ke", 7.74, False)]),
    (9.02, [("Nota", 8.06, True), ("ke", 8.70, False)]),
    (10.60, [("Apa-apa", 9.22, False), ("buku sekolah", 9.68, True), ("ke", 10.44, False)]),
    (11.54, [("Sangat", 10.63, False), ("sesuai", 10.96, True)]),
    (13.10, [("Untuk", 11.62, False), ("kegunaan", 12.11, False), ("pejabat", 12.60, True)]),
    (13.60, [("pun", 13.04, False), ("boleh", 13.20, True)]),
    (14.42, [("Dia", 13.62, False), ("plastik", 13.83, True)]),
    (15.22, [("waterproof", 14.43, True)]),
    (16.38, [("Hujan", 15.23, False), ("tak basah", 15.80, True)]),
    (18.16, [("Harga", 16.50, False), ("memang", 16.97, False), ("tak masuk akal", 17.32, True)]),
]
HOOK = dict(end=3.60, x=540, y=60, kicker="Fail plastik A4", title="Berzip.", title_at=0.30,
            sub=[(G(("Warna ", False), ("cerah", True), (",", False)), 1.56),
                 (G(("nampak ", False), ("dalam", True), (".", False)), 2.62)])
LABELS = [  # (mula, tamat, teks)
    (3.64, 6.30, "buka tutup"),
    (6.34, 8.03, "sesuai untuk"),   # tamat awal: pil kena rambut bila kepala naik
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.64, 4.28, G(("Nak ", False), ("buka?", True))),
    (4.31, 5.46, G(("Zip ", False), ("saja.", True))),
    (5.51, 6.30, G(("Nak ", False), ("tutup", True), (" ✓", False))),
    (6.96, 8.03, G(("Kertas ", False), ("kerja", True), (" ✓", False))),
    (8.06, 9.18, G(("Nota", True), (" ✓", False))),
    (9.68, 10.60, G(("Buku ", False), ("sekolah", True), (" ✓", False))),
    (10.63, 11.58, G(("Sangat ", False), ("sesuai.", True))),
    (12.11, 13.55, G(("Kegunaan ", False), ("pejabat", True), (" ✓", False))),
]
PANELS = [
    dict(start=13.62, end=18.20, label="kelebihan", title=("Plastik", "waterproof."),
         items=[(13.95, "01", G(("Fail ", False), ("plastik", True))),
                (15.23, "02", G(("Hujan ", False), ("tak basah", True))),
                (16.97, "03", G(("Harga ", False), ("tak masuk akal", True)))]),
]
CTA = dict(at=18.22, y=1150, kicker="TAK BASAH", name=[G(("Fail A4", False)), G(("Berzip", True))],
           desc=G(("Plastik ", False), ("waterproof", True), (" · nampak dalam.", False)),
           button="Tekan beg kuning", button_at=18.50)
COVERS = [  # at = masa ASAL
    dict(at=24.2, label="saiz a4", kicker="Waterproof", name=[G(("Fail A4", False)), G(("Berzip", True))],
         points=[G(("Hujan ", False), ("tak basah", True))]),
    dict(at=22.8, label="buka tutup", kicker="Zip saja", name=[G(("Fail A4", False)), G(("Berzip", True))],
         points=[G(("Nota · ", False), ("buku sekolah", True))]),
]
