# Lighter USB / electric v2 (Drive 1RfywYVrQJaT_Ka8mGltmDjeI-Zkq6F6v) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 2.55),  # bunyi pendek + cubaan pertama "ini lighter yang..." (tak habis), simpan ulangan lengkap
    (7.94, 8.26),  # "haa" sebelum "dia boleh charge"
    (17.90, 18.30),  # "okay" sebelum "ketahanan bateri"
]
SRC_END = 25.5        # potong selepas ni (orang keluar frame / kamera jatuh)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2s supaya kad CTA sempat dibaca)
PUNCH_Y = 0.35        # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 19.36
CAPTION_Y = 680       # atas, paras dada
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.02, W_(("Ini", 0.06, False), ("lighter", 0.64, False))),
    (2.30, W_(("yang", 1.02, False), ("biasa", 1.28, True))),
    (3.28, W_(("Ini", 2.38, False), ("lighter", 2.76, False))),
    (4.20, W_(("USB", 3.28, True))),
    (5.10, W_(("ataupun", 4.22, False), ("electric", 4.56, True))),
    (5.84, W_(("dia", 5.14, False), ("boleh", 5.30, False), ("charge", 5.56, True))),
    (6.60, W_(("kat", 5.84, False), ("sini", 6.06, False))),
    (7.80, W_(("Tangan", 6.88, False), ("basah", 7.22, True))),
    (8.80, W_(("udara", 7.86, False), ("berangin", 8.12, True))),
    (9.62, W_(("habis", 8.84, False), ("gas", 9.22, True))),
    (10.70, W_(("tak", 9.66, False), ("boleh", 9.74, False), ("pakai", 9.88, True))),
    (11.32, W_(("Ini", 10.78, False), ("tak ada", 11.00, False))),
    (12.26, W_(("masalah", 11.32, True), ("semua", 11.74, False), ("tu", 12.08, False))),
    (13.40, W_(("Kita", 12.32, False), ("charge", 12.56, True), ("saja", 12.90, False))),
    (14.36, W_(("Ketahanan", 13.48, False), ("bateri", 13.94, True))),
    (15.70, W_(("sangat", 14.64, False), ("lama", 15.00, True))),
    (16.34, W_(("Harga", 15.74, False), ("sangat", 16.00, False))),
    (17.00, W_(("sangat", 16.34, False), ("murah", 16.60, True))),
    (17.90, W_(("Nak", 17.04, False), ("tahu?", 17.12, False))),
    (19.36, W_(("klik", 18.00, False), ("beg", 18.14, True), ("kuning", 18.30, True))),
]
HOOK = dict(end=6.50, y=100, kicker="lighter", title="USB",
            options=[("Lighter biasa", "01"), ("Lighter USB", "02")], select_at=[0.64, 2.76])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (10.78, 13.44, "kelebihan", "1 / 3", "tak ada masalah, charge saja"),
    (13.44, 15.70, "kelebihan", "2 / 3", "bateri tahan lama"),
    (15.70, 17.02, "kelebihan", "3 / 3", "harga sangat murah"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (7.22, 10.60, "tangan basah ✗", 50, 260, 2.0),
    (8.12, 10.60, "berangin ✗", 80, 340, -1.5),
    (9.22, 10.60, "habis gas ✗", 110, 420, 1.5),
    (11.32, 13.40, "tangan basah ✓", 50, 260, 2.0),
    (11.50, 13.40, "berangin ✓", 80, 340, -1.5),
    (12.56, 13.40, "charge saja ✓", 110, 420, 1.5),
    (13.94, 15.60, "bateri tahan lama ✓", 50, 260, 2.0),
]
CIRCLES = []
BIG_WORDS = []  # "murah." tutup muka; tajuk CTA "murah" sudah ada
COVERS = [  # at = masa video ASAL
    dict(at=22.5, name="Lighter USB", points=["Charge saja", "Bateri tahan lama", "Harga murah"]),
    dict(at=4.0, name="Lighter USB", lines=["Lighter USB"], points=["Tangan basah ✓", "Berangin ✓", "Charge saja"]),
]
CTA = dict(title="murah", title_at=17.04, title_y=840, card_at=17.20, card_y=1460,
           card_label="Lighter USB", name="Lighter USB", tags="charge saja · tahan lama · murah",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
