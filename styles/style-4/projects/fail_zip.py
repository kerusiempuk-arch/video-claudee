# Fail A4 Berzip (Drive 1EnlynGed7ME3YAomOMneeGAPuJx3R2AY)
REMOVE = [
    (0.00, 0.34),    # senyap (bunyi 0.40–0.75 = "Fail", jangan buang)
    (2.32, 2.99),    # "haa"
    (5.18, 6.18),    # "okey, haa"
    (9.08, 10.02),   # "okey, haa"
    (15.68, 16.30),  # "haa"
    (18.72, 19.66),  # "haa"
]
# video mentah: kuatkan "Fail" (perlahan) + senyapkan bunyi selepas 26.62 dahulu (orang bercakap lagi selepas "kuning"):
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=9dB:enable='between(t,0.36,0.80)',volume=0:enable='gte(t,26.62)'" -c:a aac raw_m.mp4
SRC_END = 27.60
TAIL = 1.0
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 21.01
HEAD_Y = 800          # kepala di atas frame → tajuk paras dada
CAPTION_Y = 1640
LABEL_Y = 46
PHOTO = dict(at=9.9, crop=(340, 720, 740, 560))   # gambar produk (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (2.00, [("Fail", 0.05, False), ("A4", 0.50, False), ("berzip", 1.36, True)]),
    (2.86, [("Warna", 2.02, False), ("cerah", 2.44, True)]),
    (4.08, [("Boleh", 2.89, False), ("nampak", 3.08, True), ("kat dalam", 3.56, False)]),
    (4.72, [("Nak", 4.10, False), ("buka", 4.29, True)]),
    (5.88, [("Zip", 4.77, True), ("saja", 5.08, False), ("macam ni", 5.44, False)]),
    (6.76, [("Nak", 5.97, False), ("tutup", 6.12, True), ("ni", 6.50, False)]),
    (8.44, [("Nak letak", 6.80, False), ("kertas kerja", 7.42, True), ("ke", 8.20, False)]),
    (9.48, [("Nota", 8.52, True), ("ke", 9.16, False)]),
    (11.06, [("Apa-apa", 9.68, False), ("buku sekolah", 10.14, True), ("ke", 10.90, False)]),
    (12.00, [("Sangat", 11.09, False), ("sesuai", 11.42, True)]),
    (13.56, [("Untuk", 12.08, False), ("kegunaan", 12.57, False), ("pejabat", 13.06, True)]),
    (14.06, [("pun", 13.50, False), ("boleh", 13.66, True)]),
    (14.88, [("Dia", 14.08, False), ("plastik", 14.29, True)]),
    (15.68, [("waterproof", 14.89, True)]),
    (16.84, [("Hujan", 15.69, False), ("tak basah", 16.26, True)]),
    (18.62, [("Harga", 16.96, False), ("memang", 17.43, False), ("tak masuk akal", 17.78, True)]),
]
HOOK = dict(end=4.06, x=560, y=14, kicker="Fail plastik A4", title="Berzip.", title_at=0.44,
            sub=[(G(("Warna ", False), ("cerah", True), (",", False)), 2.02),
                 (G(("nampak ", False), ("dalam", True), (".", False)), 3.08)])
LABELS = [  # (mula, tamat, teks)
    (4.10, 6.76, "buka tutup"),
    (6.80, 8.49, "sesuai untuk"),   # tamat awal: pil kena rambut bila kepala naik
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (4.10, 4.74, G(("Nak ", False), ("buka?", True))),
    (4.77, 5.92, G(("Zip ", False), ("saja.", True))),
    (5.97, 6.76, G(("Nak ", False), ("tutup", True), (" ✓", False))),
    (7.42, 8.49, G(("Kertas ", False), ("kerja", True), (" ✓", False))),
    (8.52, 9.64, G(("Nota", True), (" ✓", False))),
    (10.14, 11.06, G(("Buku ", False), ("sekolah", True), (" ✓", False))),
    (11.09, 12.04, G(("Sangat ", False), ("sesuai.", True))),
    (12.57, 14.01, G(("Kegunaan ", False), ("pejabat", True), (" ✓", False))),
]
PANELS = [
    dict(start=14.08, end=18.66, label="kelebihan", title=("Plastik", "waterproof."),
         items=[(14.41, "01", G(("Fail ", False), ("plastik", True))),
                (15.69, "02", G(("Hujan ", False), ("tak basah", True))),
                (17.43, "03", G(("Harga ", False), ("tak masuk akal", True)))]),
]
CTA = dict(at=18.68, y=1150, kicker="TAK BASAH", name=[G(("Fail A4", False)), G(("Berzip", True))],
           desc=G(("Plastik ", False), ("waterproof", True), (" · nampak dalam.", False)),
           button="Tekan beg kuning", button_at=18.96)
COVERS = [  # at = masa ASAL
    dict(at=24.2, label="saiz a4", kicker="Waterproof", name=[G(("Fail A4", False)), G(("Berzip", True))],
         points=[G(("Hujan ", False), ("tak basah", True))]),
    dict(at=22.8, label="buka tutup", kicker="Zip saja", name=[G(("Fail A4", False)), G(("Berzip", True))],
         points=[G(("Nota · ", False), ("buku sekolah", True))]),
]
