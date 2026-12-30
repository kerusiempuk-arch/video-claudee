# Fail Daun A4 – pelbagai warna (Drive 1bghyV3WTshTEwjfe_qpQF4e66D6Ss68_)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (7.50, 9.00),    # "okey" + bunyi
    (13.72, 14.08),  # "okey" sebelum "ataupun" ("a-" bermula 14.13)
    (21.44, 22.61),  # "okey, nah" sebelum "siap ada butang" ("s" bermula 22.63)
    (26.48, 27.28),  # jeda + klik sebelum "lepas tu"
    (32.50, 37.32),  # "Berminat dengan" x2 (tergantung)
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.5
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 32.01
HEAD_Y = 700          # kepala di atas frame, produk di pinggang → tajuk paras dada
LABEL_Y = 780         # pil di bawah tajuk (kepala di kiri atas)
CAPTION_Y = 1640
CAPTION_PILL = True   # fail lutsinar/cerah di belakang kapsyen
SHADE = True          # baju krim + tingkap cerah di belakang tajuk
# SELEPAS build: hilangkan SHADE pada 22.9 (dalam panel) supaya kertas label tak gelap masa close-up:
#   sed -i '/tl.to("#shade"/s/}, 28.56)/}, 22.9)/' work/<nama>/hf/index.html
PHOTO = dict(at=36.0, crop=(200, 740, 880, 740))   # semua warna dibuka macam kipas
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)]) – tiada semasa senarai warna
    (1.22, [("Fail", 0.16, False), ("daun", 0.60, True)]),
    (2.62, [("Ada", 1.24, False), ("pelbagai", 1.60, False), ("warna", 1.98, True)]),
    (7.45, [("Ada lagi", 5.92, False), ("warna", 6.50, False), ("lain", 7.08, True)]),
    (8.85, [("Letak", 7.60, False), ("nota", 7.88, True), ("ke", 8.40, False)]),
    (10.70, [("letak", 8.90, False), ("buku", 9.22, False), ("latihan ke", 9.44, True)]),
    (12.26, [("buku teks", 10.82, True), ("pun", 11.64, False), ("boleh", 11.88, False)]),
    (14.40, [("Ataupun", 12.30, False), ("untuk", 12.78, False), ("urusan kerja", 13.20, True)]),
    (15.72, [("letak", 14.48, False), ("dokumen-dokumen", 14.86, True)]),
    (16.92, [("pun", 15.74, False), ("sangat", 15.94, False), ("sesuai", 16.22, True)]),
    (18.42, [("Hujan", 17.02, True), ("dia", 17.52, False), ("tak basah", 17.68, True)]),
    (19.60, [("Dia", 18.46, False), ("plastik", 18.66, True), ("saja", 19.10, False)]),
    (21.20, [("Siap", 19.62, False), ("ada", 19.90, False), ("butang", 20.12, True), ("macam ni", 20.54, False)]),
    (22.50, [("jadinya", 21.36, False), ("barang", 21.62, False), ("dalam", 21.92, False)]),
    (23.36, [("dia", 22.52, False), ("tak jatuh", 22.70, True)]),
    (24.96, [("Lepas tu", 23.44, False), ("dia ada", 24.04, False), ("lagi", 24.32, False)]),
    (26.34, [("label", 24.98, True), ("dia", 25.48, False), ("untuk", 25.80, False)]),
    (27.50, [("kita", 26.36, False), ("nak", 26.50, False), ("tanda", 26.64, True), ("apa", 27.16, False)]),
    (28.54, [("barang", 27.54, True), ("kat", 27.90, False), ("dalam ni", 28.04, False)]),
]
HOOK = dict(end=2.58, x=40, y=610, kicker="Untuk sekolah & kerja", title="Fail daun.", title_at=0.16,
            sub=[(G(("Ada pelbagai ", False), ("warna", True)), 1.24)])
LABELS = [  # (mula, tamat, teks)
    (2.64, 7.45, "pelbagai warna"),
    (7.60, 12.26, "boleh letak"),
    (12.36, 16.92, "urusan kerja"),
    (23.95, 28.50, "ada label"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (2.64, 3.36, G(("Oren", True), (" ✓", False))),
    (3.38, 3.98, G(("Pink", True), (" ✓", False))),
    (4.00, 4.88, G(("Hitam", True), (" ✓", False))),
    (4.90, 5.88, G(("Ungu", True), (" ✓", False))),
    (5.92, 7.45, G(("Warna ", False), ("lain", True), (" ✓", False))),
    (7.60, 8.86, G(("Nota", True), (" ✓", False))),
    (8.90, 10.78, G(("Buku ", False), ("latihan", True), (" ✓", False))),
    (10.82, 12.26, G(("Buku ", False), ("teks", True), (" ✓", False))),
    (14.48, 15.90, G(("Dokumen", True), (" ✓", False))),
    (15.94, 16.92, G(("Sangat ", False), ("sesuai.", True))),
]
PANELS = [
    dict(start=16.96, end=23.38, label="kelebihan", title=("Fail", "daun."),
         items=[(17.02, "01", G(("Hujan ", False), ("tak basah", True))),
                (19.62, "02", G(("Siap ada ", False), ("butang", True))),
                (21.62, "03", G(("Barang ", False), ("tak jatuh", True)))]),
]
CTA = dict(at=28.56, y=1200, kicker="PELBAGAI WARNA", name=[G(("Fail", False)), G(("Daun", True))],
           desc=G(("Tak basah. ", False), ("Ada butang", True), (" · ada label.", False)),
           button="Tekan beg kuning", button_at=29.66, photo_y=330)   # tepi kepala, atas tingkap – tak tutup produk
COVERS = [  # at = masa ASAL
    dict(at=36.4, label="pelbagai warna", kicker="Untuk sekolah & kerja", name=[G(("Fail", False)), G(("Daun", True))],
         points=[G(("Hujan ", False), ("tak basah", True)), G(("Ada ", False), ("butang", True), (" · ada label", False))], y=1230),
    dict(at=21.3, label="ada butang", kicker="Barang tak jatuh", name=[G(("Fail", False)), G(("Daun", True))],
         points=[G(("Oren, pink, ", False), ("hitam, ungu", True))], y=1300),
]
