# Seluar kargo (Drive 1ap-xm_pcbotQK4f_OOi4Omi__xor3aFG) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.66, 2.12),    # "okey"
    (4.95, 5.57),    # "okey"
    (8.75, 12.22),   # "okey. aaa nak, nak, nak apa ni?"
    (16.40, 17.33),  # "okey" + "nah" pendek sebelum "poket"
    (32.90, 33.10),  # bunyi pendek selepas "beg kuning"
    (24.90, 28.18),  # "okey. ada pelbagai saiz" (cubaan pertama, simpan yang kedua)
]
SRC_END = 33.6        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.25        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 22.23
CAPTION_Y = 900       # orang duduk, muka rendah (680 kena dagu)
CARD_Y = 1420
ZOOM = 0.04
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.20, W_(("Seluar", 0.00, False), ("kargo", 0.68, True))),
    (2.80, W_(("Kain dia", 1.26, False), ("sangat", 1.86, False), ("tebal", 2.20, True))),
    (3.80, W_(("susah", 2.86, False), ("nak", 3.18, False), ("koyak", 3.38, True))),
    (4.70, W_(("Aktiviti", 3.92, False), ("lasak", 4.14, True))),
    (5.66, W_(("aktiviti", 4.78, False), ("outdoor", 5.26, True))),
    (6.90, W_(("sangat", 5.70, False), ("sesuai", 6.18, True))),
    (7.90, W_(("Nak", 6.96, False), ("camping", 7.02, True))),
    (8.66, W_(("naik", 7.98, False), ("gunung", 8.08, True))),
    (9.50, W_(("naik", 8.72, False), ("motor", 8.84, True))),
    (10.24, W_(("semua", 9.66, False), ("boleh", 9.90, True))),
    (11.30, W_(("Poket", 10.28, False), ("pun", 10.64, False), ("banyak", 10.78, True))),
    (12.56, W_(("belah", 11.68, False), ("belakang", 11.90, True))),
    (13.40, W_(("ada", 12.62, False), ("dua", 12.70, True), ("poket", 12.92, False))),
    (14.10, W_(("Paha", 13.50, False))),
    (15.00, W_(("kanan", 14.14, True), ("dan", 14.46, False), ("kiri", 14.62, True))),
    (15.76, W_(("dan", 15.04, False), ("juga", 15.38, False))),
    (16.40, W_(("bahagian", 15.80, False), ("poket", 16.10, False))),
    (17.30, W_(("yang", 16.44, False), ("biasa", 16.66, True), ("ni", 17.06, False))),
    (18.40, W_(("Ada", 17.46, False), ("pelbagai", 17.56, False), ("saiz", 17.98, True))),
    (19.90, W_(("ada", 18.56, False), ("pelbagai", 18.68, False), ("warna", 19.08, True))),
    (20.80, W_(("Berminat", 19.98, False), ("dapatkan", 20.42, False))),
    (22.23, W_(("di", 20.82, False), ("beg", 20.92, True), ("kuning", 21.10, True))),
]
HOOK = dict(end=6.76, y=100, kicker="seluar kargo untuk", title="lasak",
            options=[("Kain tebal", "01"), ("Susah koyak", "02"), ("Outdoor", "03")], select_at=[1.26, 2.86, 5.26])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.76, 10.24, "kelebihan", "1 / 3", "semua aktiviti boleh"),
    (10.24, 17.30, "kelebihan", "2 / 3", "poket banyak"),
    (17.30, 19.90, "kelebihan", "3 / 3", "pelbagai pilihan"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.02, 10.10, "camping ✓", 560, 260, 2.0),
    (7.98, 10.10, "naik gunung ✓", 590, 340, -1.5),
    (8.72, 10.10, "naik motor ✓", 620, 420, 1.5),
    (12.62, 17.20, "2 poket belakang", 50, 260, 2.0),
    (14.14, 17.20, "paha kanan & kiri", 80, 340, -1.5),
    (16.10, 17.20, "poket biasa ✓", 110, 420, 1.5),
    (17.56, 19.85, "pelbagai saiz ✓", 560, 260, 2.0),
    (18.68, 19.85, "pelbagai warna ✓", 590, 340, -1.5),
]
CIRCLES = []
BIG_WORDS = [(10.78, 12.50, "banyak", True)]
COVERS = [  # at = masa video ASAL
    dict(at=30.5, name="Seluar Kargo", points=["Kain tebal", "Susah koyak", "Poket banyak"]),
    dict(at=9.5, name="Seluar Kargo", points=["Aktiviti lasak", "Pelbagai saiz", "Pelbagai warna"]),
]
CTA = dict(title="lasak", title_at=19.98, title_y=230, card_at=20.30, card_y=1460,
           card_label="Seluar Kargo", name="Seluar Kargo", tags="kain tebal · poket banyak · pelbagai saiz",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
