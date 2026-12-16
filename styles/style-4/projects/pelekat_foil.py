# Pelekat Aluminium Foil dapur (Drive 1Nn0bD2L1v84ySJZBcJZlmTTemSu01MwI)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # bunyi barang berlaga antara ayat ("BUNYI PENDEK?", tiada perkataan dalam transkrip ASAL) → buang di sini
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # hujung perkataan sebelum potongan terpotong ("ban…") → semak RMS, mula REMOVE selepas hujung sebenar perkataan
    # gagap perkataan berulang ("pokok, pokok") → simpan perkataan PERTAMA yang lengkap (semak RMS), buang yang kedua
    (0.00, 0.90),    # "Nah, ni."
    (14.45, 15.86),  # bunyi + "okay" + "nah" sebelum "Kalau"
    (21.05, 21.60),  # "okey" sebelum "Nampak"
    (24.52, 32.28),  # CTA pertama tak lengkap ("…dekat merah, apa yang sama kalau abah tunjuk") – simpan CTA terakhir
]
# SRC_END = 0.0      # potong selepas ni (pilihan)
TAIL = 1.0            # video pendek, butang CTA < 2 s → 1.5 + CTA mula sebaik ayat terakhir tamat
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.98
HEAD_Y = 165          # ruang dinding atas kepala (kepala turun masa punch-in)
LABEL_Y = 46
PHOTO = dict(at=7.0, crop=(380, 980, 680, 510))   # dinding foil belakang dapur (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.34, [("Aku", 0.00, False), ("dah", 0.30, False), ("pasang", 0.42, True)]),
    (2.62, [("aluminium", 1.34, True), ("foil", 1.62, True), ("pada", 2.08, False)]),
    (3.62, [("belakang", 2.62, False), ("dapur", 3.06, True)]),
    (4.80, [("masak", 3.62, False), ("kat", 4.08, False), ("rumah", 4.22, False), ("aku.", 4.46, False)]),
    (6.20, [("Dengan", 4.82, False), ("pasang", 5.08, True), ("benda", 5.50, False), ("ni,", 5.68, False)]),
    (7.62, [("kesan", 6.28, False), ("minyak", 6.60, True), ("ke", 7.02, False), ("apa", 7.18, False), ("semua,", 7.32, False)]),
    (9.20, [("senang", 7.66, True), ("kita", 8.24, False), ("nak", 8.44, False), ("cuci.", 8.60, True)]),
    (10.60, [("Tengok,", 9.40, False), ("aku", 9.70, False), ("lap", 10.04, True)]),
    (12.30, [("dengan", 10.66, False), ("kain", 10.90, True), ("kat", 11.22, False), ("dapur", 11.42, False), ("ni.", 11.90, False)]),
    (13.90, [("Kalau", 12.46, False), ("tak", 12.74, False), ("letak", 13.00, True), ("macam", 13.36, False), ("ni,", 13.62, False)]),
    (15.06, [("kotoran,", 14.08, True), ("berminyak", 14.42, True)]),
    (15.76, [("ke", 15.06, False), ("apa", 15.18, False), ("semua,", 15.32, False)]),
    (17.10, [("dia", 15.58, False), ("susah", 15.78, True), ("nak", 16.14, False), ("cuci.", 16.32, False)]),
    (18.56, [("Nampak", 17.26, False), ("pun", 17.66, False), ("lebih", 17.76, False), ("menarik,", 17.96, True)]),
    (19.30, [("lebih", 18.62, False), ("kemas.", 18.78, True)]),
]
HOOK = dict(end=4.76, x=40, y=620, kicker="Belakang dapur", title="Foil.", title_at=1.34,
            sub=[(G(("Dah ", False), ("pasang", True)), 0.42),
                 (G((" · belakang ", False), ("dapur", True)), 2.62)])
LABELS = [  # (mula, tamat, teks)
    (14.08, 17.15, "kalau tak letak")   # 12.46–14.04 kepala di bucu atas kiri → tiada tajuk/pil,
]
HEADLINES = [
    (4.82, 6.24, G(("Lepas ", False), ("pasang", True))),
    (6.28, 7.62, G(("Kesan ", False), ("minyak?", True))),
    (7.66, 9.36, G(("Senang ", False), ("cuci.", True))),
    (9.40, 12.40, G(("Lap dengan ", False), ("kain", True))),
    (14.08, 15.56, G(("Berminyak", True), (" ✗", False))),
    (15.58, 17.15, G(("Susah ", False), ("cuci", True), (" ✗", False))),
]
PANELS = [
    dict(start=17.20, end=19.30, label="pelekat foil", title=("Nampak", "kemas."),
         items=[(17.26, "01", G(("Senang ", False), ("cuci", True))),
                (17.96, "02", G(("Lebih ", False), ("menarik", True))),
                (18.62, "03", G(("Lebih ", False), ("kemas", True)))]),
]
CTA = dict(at=19.32, y=1150, kicker="BELAKANG DAPUR", name=[G(("Pelekat", False)), G(("Aluminium Foil", True))],
           desc=G(("Kesan minyak? ", False), ("Senang cuci", True), (".", False)),
           button="Tekan beg kuning", button_at=20.10)
COVERS = [
    dict(at=36.5, label="belakang dapur", kicker="Senang cuci", name=[G(("Pelekat", False)), G(("Aluminium Foil", True))],
         points=[G(("Kesan minyak ", False), ("senang lap", True)), G(("Nampak ", False), ("kemas", True))]),
    dict(at=12.0, label="pelekat foil", kicker="Lap dengan kain", name=[G(("Pelekat", False)), G(("Aluminium Foil", True))],
         points=[G(("Senang ", False), ("cuci", True))]),
]
