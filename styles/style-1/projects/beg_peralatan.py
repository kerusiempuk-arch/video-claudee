# Beg peralatan kanvas (Drive 1mZILcek_WrldFiYns6Y-hbHHf_uJfL-P) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.85),    # "ah"
    (14.15, 15.38),  # "okay" + "ha"
    (19.40, 19.72),  # "ah"
    (21.18, 22.20),  # "okey"
    (27.08, 30.10),  # "atau apa-apa barang yang" (tak habis) -> simpan ulangan lengkap
    (35.40, 39.00),  # "berminat dengan... bag ke apa ni?" (cubaan pertama CTA)
]
SRC_END = 42.6        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 28.54           # tempoh selepas potongan (build.py --plan)
CAPTION_Y = 900       # orang duduk bersila, muka rendah dalam frame -> paras dada
CARD_Y = 1420         # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"
# DENOISE = True

F, T = False, True
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.04, [("Beg untuk", 0.00, F), ("nak letak", 0.48, F)]),
    (2.70, [("peralatan", 1.04, T), ("membaiki", 1.82, F)]),
    (4.30, [("Sangat", 2.70, F), ("sesuai", 3.08, T)]),
    (6.40, [("Beg ni", 4.30, F), ("dia", 4.84, F), ("tebal", 5.18, T)]),
    (7.28, [("Nak letak", 6.40, F), ("tools", 7.00, T)]),
    (8.24, [("ataupun", 7.28, F), ("hardware", 7.82, T)]),
    (9.58, [("apa-apa", 8.24, F), ("sangat", 8.76, F), ("sesuai", 9.08, T)]),
    (10.22, [("beg ni", 9.58, F)]),
    (12.16, [("Zip", 10.22, T), ("dia pun", 10.40, F), ("kemas", 11.18, T)]),
    (13.24, [("Tengok", 12.16, F), ("nak", 12.52, F), ("buka", 12.68, T)]),
    (14.76, [("nak", 13.24, F), ("tutup", 13.36, T)]),
    (15.50, [("Senang", 14.76, F), ("saja", 15.20, F)]),
    (16.36, [("pemegang", 15.50, T), ("dia", 16.16, F)]),
    (17.36, [("macam ni", 16.36, F)]),
    (18.54, [("Contoh", 17.36, F), ("nak letak", 17.82, F)]),
    (19.58, [("spana", 18.54, T), ("ke", 19.12, F)]),
    (20.34, [("plier", 19.58, T), ("ke", 19.92, F)]),
    (21.84, [("ataupun", 20.34, F), ("apa-apa", 21.04, F), ("barang", 21.50, F)]),
    (22.50, [("macam", 21.84, F), ("paku", 22.16, T)]),
    (23.52, [("ke apa semua", 22.50, F)]),
    (24.26, [("Dia", 23.52, F), ("selamat", 23.80, T)]),
    (25.28, [("dia tak", 24.26, F), ("tembus", 24.54, T)]),
    (26.18, [("Berminat", 25.28, F), ("dengan", 25.72, F)]),
    (27.26, [("beg", 26.18, F), ("kanvas ni", 26.46, T)]),
    (28.54, [("Dapatkan", 27.26, F), ("di", 27.58, F), ("beg", 27.70, T), ("kuning", 27.82, T)]),
]
HOOK = dict(end=9.98, y=100, kicker="beg peralatan, kain", title="tebal",
            options=[("Peralatan membaiki", "01"), ("Tools", "02"), ("Hardware", "03")], select_at=[1.04, 7.00, 7.82])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (9.98, 14.70, "kelebihan", "1 / 3", "zip kemas"),
    (14.70, 17.30, "kelebihan", "2 / 3", "senang pegang"),
    (17.30, 25.20, "kelebihan", "3 / 3", "tak tembus"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (10.22, 14.65, "zip kemas ✓", 50, 250, 2.0),
    (12.68, 14.65, "senang buka tutup", 80, 320, -1.5),
    (15.50, 17.25, "senang pegang ✓", 50, 250, 2.0),
    (18.54, 23.50, "spana", 50, 260, 2.0),
    (19.58, 23.50, "plier", 80, 340, -1.5),
    (22.16, 23.50, "paku ✓", 110, 420, 1.5),
]
CIRCLES = []
BIG_WORDS = [(23.80, 25.20, "selamat", True)]
COVERS = [  # at = masa video ASAL
    dict(at=40.6, name="Beg Peralatan", points=["kain tebal", "zip kemas", "tak tembus"]),
    dict(at=2.5, name="Beg Peralatan", points=["senang pegang", "muat spana", "tak tembus"]),
]
CTA = dict(title="tebal", title_at=25.28, title_y=230, card_at=25.60, card_y=1460,
           card_label="Beg Peralatan", name="Beg Peralatan", tags="kain tebal · zip kemas · tak tembus",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
