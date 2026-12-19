# Fail jernih / plastik dokumen (Drive 13IHRejInW1kC3w1Mw1q1F5RqpXfjbLMg) — Style 1. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (1.12, 1.58),    # "haa" (selepas "Fail.")
    (8.00, 8.95),    # "okay"
    (18.50, 19.15),  # "okay"
]
SRC_END = 24.50
TAIL = 0.0
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 20.01
CAPTION_Y = 740       # 680 kena tepi mulut/dagu (berdiri, kerap tunduk lihat produk)
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None   # YAVG 129 – tak gelap

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.84, W_(("Fail", 0.00, True))),
    (1.90, W_(("Letak", 0.84, False), ("nota", 1.12, True))),
    (2.66, W_(("letak", 2.16, False), ("dokumen", 2.34, True))),
    (3.56, W_(("penting", 2.66, True))),
    (4.32, W_(("ataupun", 3.56, False), ("nak", 3.84, False), ("buat", 4.08, False))),
    (5.18, W_(("frame", 4.32, False), ("gambar", 4.52, True))),
    (6.12, W_(("frame", 5.18, False), ("sijil", 5.30, True))),
    (6.90, W_(("sangat", 6.12, False), ("sesuai", 6.22, True))),
    (7.90, W_(("Dia", 6.90, False), ("warna", 7.06, False), ("jernih", 7.30, True))),
    (8.44, W_(("macam ni", 7.90, False))),
    (8.84, W_(("Buka", 8.44, True))),
    (9.36, W_(("macam ni", 8.84, False), ("kita", 9.12, False))),
    (10.38, W_(("letak", 9.36, True), ("dalam ni", 9.70, False))),
    (11.30, W_(("Lebih", 10.38, False), ("selamat", 10.62, True))),
    (11.86, W_(("Hujan", 11.30, False), ("dia", 11.70, False))),
    (12.60, W_(("tak basah", 11.86, True))),
    (13.30, W_(("Plastik", 12.60, False), ("dia", 12.88, False), ("pun", 13.06, False))),
    (14.34, W_(("sangat", 13.30, False), ("tebal", 13.68, True))),
    (15.48, W_(("Susah", 14.34, False), ("nak", 14.70, False), ("koyak", 14.84, True))),
    (16.84, W_(("Harga", 15.48, False), ("sangat", 15.68, False), ("berbaloi", 15.94, True))),
    (17.56, W_(("Berminat", 16.84, False), ("dengan", 17.22, False))),
    (18.20, W_(("fail", 17.56, True))),
    (19.24, W_(("dia", 18.20, False), ("warna", 18.24, False), ("jernih ni", 18.50, True))),
    (20.01, W_(("dapatkan", 19.24, False), ("di beg", 19.54, True), ("kuning", 19.74, True))),
]
HOOK = dict(end=6.90, y=100, kicker="fail jernih", title="sesuai",  # ayat pembuka sebut 4 kegunaan -> 3 pilihan, "frame sijil" dalam kapsyen saja
            options=[("Nota", "01"), ("Dokumen penting", "02"), ("Frame gambar", "03")], select_at=[1.12, 2.34, 4.32])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (6.90, 10.38, "kelebihan", "1 / 3", "jernih, senang buka"),
    (10.38, 12.60, "kelebihan", "2 / 3", "lebih selamat"),
    (12.60, 15.48, "kelebihan", "3 / 3", "plastik tebal"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut) — seksyen 1–2 di kanan (muka kiri/atas)
    (7.30, 10.34, "warna jernih ✓", 720, 260, 2.0),
    (8.44, 10.34, "senang buka ✓", 700, 340, -1.5),
    (10.62, 12.56, "lebih selamat ✓", 720, 260, 2.0),
    (11.86, 12.56, "tak basah ✓", 760, 340, -1.5),
    (13.68, 15.44, "plastik tebal ✓", 50, 260, 2.0),
    (14.84, 15.44, "susah koyak ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = []
BIG_WORDS = []
COVERS = [  # at = masa video ASAL; produk dipegang paras perut -> text_up 150 (260 kena dagu)
    dict(at=23.2, name="Transparent Clear Holder File", points=["Jernih", "Plastik tebal", "Susah koyak"], text_up=150),
    dict(at=21.0, name="Transparent Clear Holder File", points=["Lebih selamat", "Tak basah", "Harga berbaloi"], text_up=150),
]
CTA = dict(title="berbaloi", title_at=15.94, title_y=880, card_at=16.84, card_y=1460,  # "Harga sangat berbaloi"; muka tinggi (230 tutup kepala) -> 880 (CAPTION_Y 740), produk rendah -> kad 1460
           card_label="Transparent Clear Holder File", name="Transparent Clear Holder File", tags="jernih · tebal · susah koyak",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
