# Magnetic frame A4 (sijil/gambar) v2 (Drive 1wWPrs9Avh-4aP2c6sHVQjMLUD3wfh6Z-)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (4.44, 4.72),    # "okay" selepas "sijil pun boleh"
    (13.18, 14.16),  # "okay" + "haa" selepas "lipat ke apa semua"
]
SRC_END = 27.95
TAIL = 0.0
PUNCH_Y = 0.25
END = 22.22
CAPTION_Y = 760   # 680 kena janggut/mulut
CAPTION_ACCENT = (255, 212, 59, 255)   # baju teal – biru tenggelam
CARD_Y = 1420
ZOOM = 0.04
BRIGHTEN = None   # YAVG 122 – cukup cerah
W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (0.86, W_(("Frame", 0.00, False), ("gambar", 0.38, True))),
    (1.48, W_(("pun", 0.86, False), ("boleh", 1.02, False))),
    (1.92, W_(("frame", 1.48, False), ("untuk", 1.66, False))),
    (2.64, W_(("nak", 1.92, False), ("letak", 2.06, False), ("sijil", 2.28, True))),
    (3.28, W_(("pun", 2.64, False), ("boleh", 2.92, False))),
    (4.74, W_(("Ini", 3.28, False), ("kalau", 3.90, False), ("jatuh", 4.08, True))),
    (5.54, W_(("dia", 4.74, False), ("pecah", 4.82, True))),
    (6.48, W_(("Ini", 5.54, False), ("dia", 5.88, False))),
    (7.26, W_(("magnetic", 5.96, True), ("saja", 6.48, False))),
    (7.86, W_(("Jatuh", 7.26, False))),
    (9.08, W_(("dia", 7.86, False), ("tak", 7.94, True), ("pecah", 8.08, True))),
    (9.84, W_(("Boleh", 9.08, False), ("nak", 9.26, False), ("lipat", 9.44, True))),
    (11.36, W_(("ke", 9.84, False), ("apa", 10.06, False), ("semua", 10.20, False))),
    (12.48, W_(("Ini", 11.36, False), ("tepi-tepi", 11.58, True), ("ini", 12.30, False))),
    (13.20, W_(("dia", 12.48, False), ("melekat", 12.66, True))),
    (13.96, W_(("dia", 13.20, False), ("bermagnet", 13.30, True))),
    (14.80, W_(("Dia", 13.96, False), ("ada", 14.12, False), ("beberapa", 14.30, False))),
    (16.20, W_(("color", 14.80, True), ("yang", 15.26, False), ("tepi", 15.54, False))),
    (16.98, W_(("Yang", 16.20, False), ("aku", 16.38, False), ("ni", 16.58, False))),
    (17.82, W_(("color", 16.98, False), ("gold", 17.40, True))),
    (19.08, W_(("Harga", 17.82, False), ("sangat", 18.08, False), ("murah", 18.34, True))),
    (20.02, W_(("Saiz", 19.08, False), ("A4", 19.30, True))),
    (20.62, W_(("Berminat", 20.02, False), ("dengan", 20.30, False))),
    (21.66, W_(("magnetic", 20.62, True), ("frame", 21.10, True), ("ni", 21.34, False))),
    (22.22, W_(("klik", 21.66, False), ("beg kuning", 21.78, True))),
]
HOOK = dict(end=3.28, y=100, kicker="frame untuk", title="letak",
            options=[("Gambar", "01"), ("Sijil", "02")], select_at=[0.38, 2.28])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (3.28, 9.08, "kelebihan", "1 / 3", "jatuh tak pecah"),
    (9.08, 13.96, "kelebihan", "2 / 3", "boleh lipat"),
    (13.96, 18.34, "kelebihan", "3 / 3", "beberapa warna"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (4.82, 9.00, "kaca pecah ✗", 720, 260, 2.0),
    (5.96, 9.00, "magnetic ✓", 760, 340, -1.5),
    (8.08, 9.00, "tak pecah ✓", 740, 420, 1.5),   # muka tengah-atas -> sticker kanan
    (9.44, 13.90, "boleh lipat ✓", 50, 260, 2.0),
    (12.66, 13.90, "tepi melekat ✓", 80, 340, -1.5),
    (13.30, 13.90, "bermagnet ✓", 110, 420, 1.5),
    (14.30, 18.30, "beberapa warna ✓", 50, 260, 2.0),
    (17.40, 18.30, "warna gold ✓", 80, 340, -1.5),
]
CIRCLES = []
PHOTOS = [  # gambar listing dari owner (asal penuh dalam magnetic_frame_v2_assets/asal/)
    (0.00, 1.48, "magnetic_frame_v2_assets/dinding_gambar.jpg", 560, 830, 400, 3.0),   # "frame gambar pun boleh"
    (1.48, 3.28, "magnetic_frame_v2_assets/dinding_sijil.jpg", 560, 830, 420, -2.5),   # "letak sijil pun boleh"
    (9.44, 11.30, "magnetic_frame_v2_assets/gulung.jpg", 560, 830, 420, 3.0),          # "boleh nak lipat"
    (12.48, 13.96, "magnetic_frame_v2_assets/magnet_tepi.jpg", 580, 830, 400, -2.5),   # "dia melekat, dia bermagnet"
    (14.30, 16.20, "magnetic_frame_v2_assets/warna.jpg", 540, 830, 460, 3.0),          # "beberapa color"
    (16.98, 18.30, "magnetic_frame_v2_assets/gold.jpg", 680, 830, 300, -2.5),          # "color gold"
]
BIG_WORDS = []
COVERS = [  # at = masa video ASAL
    dict(at=25.5, name="Magnetic Frame", points=["Saiz A4", "Tak pecah", "Bermagnet"], text_up=160),   # pandang kamera, frame di paras perut -> teks di dada (bawah dagu)
    dict(at=22.5, name="Magnetic Frame", points=["Boleh lipat", "Tepi melekat", "Warna gold"], text_up=500),  # close-up, teks atas produk
]
CTA = dict(title="murah", title_at=18.34, title_y=900, card_at=20.02, card_y=1460,
           card_label="Magnetic Frame", name="Magnetic Frame A4", tags="saiz A4 · bermagnet · tak pecah",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
