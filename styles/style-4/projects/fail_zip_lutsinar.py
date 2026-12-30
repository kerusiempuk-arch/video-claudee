# Fail Berzip (Drive 1zV24aU0M-LgtRT5P0Ekrj2j9-sKnX-0J)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.20),    # senyap ("Fail" bermula ~0.25)
    (1.48, 1.83),    # "haa" sebelum "zip dia"
    (6.42, 8.46),    # "okay… dia," sebelum "warna dia cerah"
    (13.80, 15.98),  # "main… haa, fail-" tergantung → terus "fail ni, hujan…"
    (18.05, 18.24),  # bunyi pendek
    (19.70, 20.22),  # "okay"
    (21.75, 22.58),  # "haa" sebelum "untuk bawa buku" (21.36 = "-ta" pada "nota", jangan buang)
    (23.80, 24.06),  # jeda
    (29.55, 30.12),  # bunyi pendek sebelum "beli ni"
]
# video mentah: senyapkan bunyi selepas "kuning" dahulu:
#   ffmpeg -i raw.mp4 -c:v copy -af "volume=0:enable='gte(t,33.36)'" -c:a aac -b:a 192k raw_m.mp4
SRC_END = 34.30
TAIL = 1.0
PUNCH_Y = 0.25
PAD = 0.12
MIN_SILENCE = 0.36

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 25.98
HEAD_Y = 700          # berdiri, kepala dekat atas, fail dipegang di pinggang → tajuk di dada
LABEL_Y = 46
CAPTION_Y = 1640      # bawah fail
CTA_DARK = True       # fail pucat di belakang teks CTA
PHOTO = dict(at=7.0, crop=(100, 820, 980, 745))
G = lambda *p: list(p)
CAPTIONS = [
    (1.28, [("Fail", 0.05, False), ("berzip", 0.62, True)]),
    (1.98, [("Zip", 1.32, True), ("dia", 1.64, False)]),
    (3.10, [("ada", 1.99, False), ("tali", 2.26, True), ("macam ni", 2.62, False)]),
    (4.50, [("Senang", 3.24, False), ("nak", 3.56, False), ("buka", 3.72, True)]),
    (5.95, [("senang", 4.84, False), ("nak", 5.18, False), ("tutup", 5.38, True)]),
    (6.68, [("Warna", 6.10, False), ("dia", 6.40, False)]),
    (7.80, [("cerah", 6.70, True), ("macam ni", 7.22, False)]),
    (8.52, [("Bahagian", 7.88, False), ("dalam", 8.12, True)]),
    (9.66, [("kita", 8.58, False), ("boleh", 8.76, False), ("nampak", 8.95, True)]),
    (10.95, [("Dan", 9.80, False), ("dia", 9.98, False), ("spesialnya", 10.16, True)]),
    (11.64, [("fail", 11.05, False), ("ni", 11.36, False)]),
    (12.36, [("hujan", 11.70, True)]),
    (13.06, [("belah", 12.46, False), ("dalam", 12.60, False), ("dia", 12.90, False)]),
    (13.80, [("tak", 13.07, True), ("basah", 13.25, True)]),
    (14.54, [("Untuk", 13.88, False), ("nak", 14.10, False), ("bawa", 14.31, False)]),
    (15.10, [("nota", 14.55, True)]),
    (15.64, [("untuk", 15.18, False), ("bawa", 15.37, False)]),
    (16.40, [("buku", 15.66, True)]),
    (17.72, [("kertas-kertas", 16.56, True), ("nota", 17.27, True)]),
    (18.26, [("ke", 17.73, False), ("apa", 17.88, False), ("semua", 18.01, False)]),
    (19.06, [("bagi ke", 18.27, False), ("anak-anak", 18.62, True)]),
    (20.05, [("sangat", 19.07, False), ("sesuai", 19.40, True)]),
    (21.00, [("Sekolah", 20.34, True), ("dah", 20.73, False), ("tak", 20.87, False)]),
    (21.86, [("lama", 21.01, False), ("lagi", 21.29, False), ("dah", 21.61, False)]),
    (23.40, [("Beli", 22.02, False), ("ni", 22.46, False), ("bagi", 22.59, False), ("anak", 22.95, True)]),
]
HOOK = dict(end=3.16, x=40, y=110, kicker="Fail plastik", title="Berzip.", title_at=0.62,
            sub=[(G(("Zip dia ", False), ("ada tali", True), (".", False)), 1.99)])
LABELS = [
    (3.24, 5.95, "buka tutup"),
    (11.05, 13.80, "spesialnya"),
]
HEADLINES = [
    (3.24, 4.60, G(("Senang ", False), ("buka", True), (" ✓", False))),
    (4.84, 5.95, G(("Senang ", False), ("tutup", True), (" ✓", False))),
    (6.40, 7.80, G(("Warna ", False), ("cerah.", True))),
    (8.12, 9.72, G(("Nampak ", False), ("dalam", True), (" ✓", False))),
    (11.70, 12.42, G(("Kalau ", False), ("hujan?", True))),
    (12.46, 13.80, G(("Tak ", False), ("basah.", True))),
    (20.40, 21.90, G(("Sekolah dah ", False), ("dekat.", True))),
]
PANELS = [
    dict(start=13.86, end=20.20, label="untuk bawa", title=("Sangat", "sesuai."),
         items=[(14.55, "01", G(("Bawa ", False), ("nota", True))),
                (15.66, "02", G(("Bawa ", False), ("buku", True))),
                (16.56, "03", G(("Kertas-kertas ", False), ("nota", True))),
                (18.62, "04", G(("Bagi ", False), ("anak-anak", True)))]),
]
SFX_QUIET = [(19.0, 20.1)]
CTA = dict(at=23.42, y=1150, kicker="DALAM TAK BASAH", name=[G(("Fail", False)), G(("Berzip", True))],
           desc=G(("Senang buka, senang tutup · ", False), ("nampak dalam", True), (".", False)),
           button="Tekan beg kuning", button_at=23.78)
COVERS = [  # at = masa ASAL
    dict(at=27.0, y=1330, label="nampak dalam", kicker="Hujan tak basah", name=[G(("Fail", False)), G(("Berzip", True))],
         points=[G(("Nota · ", False), ("buku", True))]),
    dict(at=12.0, y=1330, label="buka tutup", kicker="Senang buka", name=[G(("Fail", False)), G(("Berzip", True))],
         points=[G(("Untuk ", False), ("anak sekolah", True))]),
]
