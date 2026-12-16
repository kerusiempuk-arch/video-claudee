# Gauge Tayar – kepala pengisi angin + meter (Drive 1Zdm4-svN_ov6rlqQUVqYgcUj5c7YE-P7)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.76),    # senyap sebelum "Nak"
    (5.98, 6.72),    # "okay"
    (12.75, 14.45),  # "okay, angin tengok, okay" – simpan "Angin terus keluar"
    (24.45, 25.18),  # "okay"
]
SRC_END = 29.50       # hujung klip (ekor untuk butang CTA)
TAIL = 1.6
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 25.02
HEAD_Y = 800          # berdiri, kepala di atas frame → tajuk paras dada
LABEL_Y = 46
CAPTION_Y = 1640      # bawah produk (dipegang paras pinggang)
PHOTO = dict(at=26.5, crop=(0, 960, 960, 720))   # gauge + hos penuh (masa ASAL)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.04, [("Nak", 0.00, False), ("isi", 0.36, False), ("angin", 0.62, True)]),
    (3.40, [("supaya", 1.04, False), ("lebih", 2.30, False), ("tepat.", 2.66, True)]),
    (5.30, [("Ini", 3.86, False), ("siap", 3.98, False), ("ada", 4.26, False), ("meter", 4.38, True), ("lagi.", 4.80, False)]),
    (7.95, [("Gauge,", 5.44, True), ("kepala", 5.82, False), ("pengisi", 6.74, False), ("angin.", 7.22, True)]),
    (9.64, [("Hujung", 8.16, False), ("ada", 8.66, False), ("klip", 8.88, True), ("kat", 9.22, False), ("sini.", 9.42, False)]),
    (11.40, [("Kita", 9.66, False), ("tekan", 9.84, False), ("sahaja", 10.22, False), ("picu", 10.50, True), ("dia", 10.94, False), ("ni.", 11.10, False)]),
    (12.45, [("Angin", 11.54, False), ("terus", 11.80, False), ("keluar.", 12.00, True)]),
    (13.66, [("Ini", 12.50, False), ("kita", 12.62, False), ("sambung", 12.84, False), ("dengan", 13.40, False)]),
    (15.30, [("wayar", 13.66, False), ("pada", 14.06, False), ("kompresor.", 14.30, True)]),
    (16.64, [("Ataupun", 15.44, False), ("kalau", 15.96, False), ("ada", 16.42, False)]),
    (17.80, [("kompresor", 16.64, True), ("sendiri", 17.08, False), ("kat", 17.30, False), ("rumah,", 17.48, False)]),
    (18.86, [("kecil-kecil", 17.94, False), ("yang", 18.38, False), ("beli", 18.52, False)]),
    (19.64, [("kat", 18.86, False), ("online", 19.26, True)]),
    (20.95, [("itu", 19.64, False), ("boleh", 20.04, False), ("juga.", 20.40, False)]),
    (22.40, [("Barang", 21.04, False), ("sangat", 21.30, False), ("berkualiti.", 21.58, True)]),
    (22.95, [("Heavy", 22.48, True), ("duty.", 22.66, True)]),
]
HOOK = dict(end=3.40, x=40, y=620, kicker="Isi angin tayar", title="Gauge.", title_at=0.0,
            sub=[(G(("Isi ", False), ("angin", True)), 0.36),
                 (G((" lebih ", False), ("tepat", True), (".", False)), 2.30)])
LABELS = [  # (mula, tamat, teks)
    (3.86, 7.95, "gauge ni"),
    (8.16, 12.45, "cara guna"),
    (12.50, 20.95, "sambung pada"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.86, 5.40, G(("Siap ada ", False), ("meter.", True))),
    (5.44, 7.95, G(("Kepala ", False), ("angin.", True))),
    (8.16, 9.64, G(("Ada ", False), ("klip", True), (" ✓", False))),
    (9.66, 11.40, G(("Tekan ", False), ("picu", True), (" ✓", False))),
    (11.54, 12.45, G(("Angin ", False), ("keluar", True), (" ✓", False))),
    (12.50, 15.40, G(("Kompresor", True), (" ✓", False))),
    (15.44, 18.40, G(("Kompresor ", False), ("rumah", True), (" ✓", False))),
    (18.52, 20.95, G(("Beli ", False), ("online", True), (" ✓", False))),
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    dict(start=21.04, end=22.95, label="gauge tayar", title=("Sangat", "berkualiti."),
         items=[(21.10, "01", G(("Siap ada ", False), ("meter", True))),
                (21.58, "02", G(("Barang ", False), ("berkualiti", True))),
                (22.48, "03", G(("Heavy ", True), ("duty", True)))]),
]
CTA = dict(at=22.95, y=1150, kicker="ISI ANGIN LEBIH TEPAT", name=[G(("Gauge", False)), G(("Tayar", True))],
           desc=G(("Siap ada meter. ", False), ("Heavy duty", True), (".", False)),
           button="Tekan beg kuning", button_at=22.98)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    dict(at=26.5, y=620, label="isi angin tayar", kicker="Siap ada meter", name=[G(("Gauge", False)), G(("Tayar", True))],
         points=[G(("Isi angin lebih ", False), ("tepat", True)), G(("Heavy ", False), ("duty", True))]),
    dict(at=11.5, y=620, label="gauge tayar", kicker="Tekan picu saja", name=[G(("Gauge", False)), G(("Tayar", True))],
         points=[G(("Sambung pada ", False), ("kompresor", True))]),
]
