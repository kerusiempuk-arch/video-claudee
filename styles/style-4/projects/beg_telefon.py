# Beg Telefon Waterproof (Drive 1QbFKjw6bgL5V6w3i71-r53cxbbteRZq3) — produk sama pernah: style-4 sarung_waterproof.py, sarung_telefon_hujan.py; style-3 beg_telefon.py
# RAW = raw_m.mp4 (bunyi selepas "beg kuning" disenyapkan):
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,21.98)'" -c:a aac -b:a 192k raw_m.mp4
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.30),    # senyap di awal
    (6.50, 7.10),    # "okay" selepas "jalan-jalan"
    (14.58, 15.00),  # "okay" selepas "sahaja"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25
BRIGHTEN = dict(exposure=0.22, shadows=0.30, blacks=0.05)   # muka gelap walau dinding kuning terang (YAVG 112)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 19.68
HEAD_Y = 740          # kepala dekat atas frame → tajuk paras dada (dagu sampai ~650 pada 6–7 s)
LABEL_Y = 850         # pil di bawah tajuk (atas = kepala)
CAPTION_Y = 1730      # bawah produk (dipegang di pinggang)
SHADE = True          # baju krim cerah di belakang tajuk
PHOTO = dict(file="assets/products/beg_telefon_waterproof/crop/p4_hujan_motor_crop.jpg")   # gambar listing owner
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.90, [("Beg", 0.00, False), ("telefon", 0.38, False)]),
    (1.94, [("waterproof", 0.92, True)]),
    (3.02, [("Letak", 2.02, False), ("dalam", 2.22, False), ("poket", 2.46, True)]),
    (3.94, [("letak", 3.10, False), ("dalam", 3.22, False), ("beg", 3.58, True)]),
    (4.88, [("naik", 3.98, False), ("motor", 4.08, True)]),
    (5.80, [("jalan-jalan", 4.94, True)]),
    (6.58, [("Kalau", 5.84, False), ("hujan", 5.96, True)]),
    (7.42, [("lebih", 6.62, False), ("selamat", 6.68, True)]),
    (8.36, [("Kalau", 7.50, False), ("nak", 7.66, False), ("cas", 7.94, True)]),
    (9.08, [("kita", 8.42, False), ("tak payah", 8.60, True), ("nak", 8.94, False)]),
    (10.04, [("buka", 9.10, True), ("sarung", 9.32, False), ("ni", 9.74, False)]),
    (10.90, [("Kita", 10.10, False), ("masukkan", 10.38, False)]),
    (11.64, [("kabel", 10.92, True), ("pengecas", 11.24, True)]),
    (12.86, [("sebelah", 11.66, False), ("bawah", 11.96, True), ("ni sahaja", 12.32, False)]),
    (14.36, [("Siap", 12.98, False), ("ada", 13.18, False), ("butang", 13.32, True), ("lagi", 13.80, False)]),
    (15.56, [("Harga", 14.40, False), ("sangat", 14.72, False), ("murah", 15.04, True)]),
]
HOOK = dict(end=3.86, x=40, y=770, kicker="Beg telefon", title="Waterproof.", title_at=0.30,
            sub=[(G(("Letak dalam ", False), ("poket", True)), 2.02), (G((" · ", False), ("beg", True)), 3.10)])
LABELS = [  # (mula, tamat, teks)
    (3.98, 5.80, "sesuai untuk"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.98, 4.90, G(("Naik ", False), ("motor", True), (" ✓", False))),
    (4.94, 5.80, G(("Jalan-jalan", True), (" ✓", False))),
    (5.84, 6.58, G(("Kalau ", False), ("hujan?", True))),
    (6.62, 7.42, G(("Lebih ", False), ("selamat.", True))),
    (12.98, 14.36, G(("Siap ada ", False), ("butang", True), (" ✓", False))),
    (14.40, 15.56, G(("Sangat ", False), ("murah.", True))),
]
PANELS = [
    dict(start=7.46, end=12.86, label="nak cas", title=("Boleh", "cas."),
         items=[(8.60, "01", G(("Tak payah ", False), ("buka", True))),
                (10.92, "02", G(("Masuk ", False), ("kabel pengecas", True))),
                (11.66, "03", G(("Sebelah ", False), ("bawah sahaja", True)))]),
]
CTA = dict(at=15.60, y=1230, photo_y=560, kicker="HUJAN LEBIH SELAMAT", name=[G(("Beg Telefon", False)), G(("Waterproof", True))],
           desc=G(("Siap butang. ", False), ("Boleh cas", True), (" tanpa buka.", False)),
           button="Tekan beg kuning", button_at=16.40)
COVERS = [  # at = masa ASAL
    dict(at=20.4, y=1200, label="kalis air", kicker="Hujan lebih selamat", name=[G(("Beg Telefon", False)), G(("Waterproof", True))],
         points=[G(("Boleh cas · ", False), ("siap butang", True))]),
    dict(at=16.0, y=1200, label="boleh cas", kicker="Tak payah buka", name=[G(("Beg Telefon", False)), G(("Waterproof", True))],
         points=[G(("Poket · beg · ", False), ("naik motor", True))]),
]
