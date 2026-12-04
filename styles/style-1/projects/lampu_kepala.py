# Lampu kepala (Drive 1poVuzbfRGlLefsDKxy0OYn1llV28Vdu6). Bina: python3 -I styles/style-1/build.py <raw_np.mp4> <fail ini> <work_dir>
# Plate kereta (26.5–36 s) dikaburkan dulu: .venv-style1/bin/python -I styles/style-1/tools/blur_plate.py raw.mp4 raw_np.mp4 --ref 33 --box 682,997,70,19 --window 6
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.56),    # "okay"
    (2.14, 2.46),    # "okay"
    (5.86, 6.16),    # "okay"
    (6.42, 6.66),    # bunyi pendek sebelum "satu pokok"
    (10.22, 10.54),  # "okay"
    (15.84, 16.20),  # bunyi pendek
    (17.82, 18.34),  # "okey" selepas "lembut"
    (23.60, 25.95),  # "ini cahaya" cubaan pertama (tak habis)
    (42.15, 63.90),  # cari sensor "mana dia ada sensor? tak payahlah" + jalan
]
SRC_END = 67.20
TAIL = 1.2
PUNCH_Y = 0.25

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 27.41
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04

W_ = lambda *ws: [(w, t, h) for w, t, h in ws]
CAPTIONS = [  # (group_end, [(perkataan, mula, highlight)])
    (1.50, W_(("Sekarang", 0.00, False), ("tengok", 0.30, False), ("cahaya", 0.60, True))),
    (2.30, W_(("Zoom", 1.60, False), ("out", 1.88, True))),
    (3.05, W_(("zoom", 2.34, False), ("in", 2.54, True))),
    (3.95, W_(("Sangat", 3.12, False), ("terang", 3.48, True))),
    (5.20, W_(("Satu", 4.00, False), ("pokok", 4.18, True), ("terang", 4.56, True))),
    (6.02, W_(("Dengan", 5.24, False), ("aku", 5.52, False))),
    (6.90, W_(("zoom", 5.78, False), ("out", 6.02, True), ("macam ni", 6.28, False))),
    (8.60, W_(("Ini", 7.12, False), ("lampu", 7.40, False), ("kepala", 7.96, True))),
    (9.70, W_(("Ada", 8.76, False), ("indikator", 8.92, True))),
    (10.45, W_(("bateri", 9.70, True), ("dia", 10.14, False))),
    (11.44, W_(("Getah", 10.60, True), ("pun", 10.88, False))),
    (11.95, W_(("sangat", 11.12, False), ("lembut", 11.44, True))),
    (13.00, W_(("Nak", 12.04, False), ("tunduk", 12.14, True), ("ke bawah", 12.40, False))),
    (13.90, W_(("nak", 13.04, False), ("dongak", 13.14, True), ("ke atas", 13.42, False))),
    (15.50, W_(("Kita", 13.94, False), ("tengok", 14.14, False), ("cahaya", 14.78, True))),
    (16.56, W_(("Ini", 15.96, False), ("cahaya", 16.18, False))),
    (17.20, W_(("warna", 16.56, False), ("putih", 16.80, True))),
    (18.20, W_(("warna", 17.52, False), ("kuning", 17.76, True))),
    (19.30, W_(("warna", 18.58, False), ("biru", 18.84, True))),
    (20.05, W_(("Lepas", 19.32, False), ("tu", 19.50, False))),
    (20.85, W_(("kat", 20.12, False), ("tepi", 20.22, True), ("ni", 20.60, False))),
    (21.46, W_(("dia", 20.88, False), ("ada", 21.00, False), ("lagi", 21.18, False))),
    (22.55, W_(("cahaya", 21.46, False), ("warna", 21.86, False), ("putih", 22.08, True))),
    (23.15, W_(("warna", 22.62, False), ("merah", 22.78, True))),
    (24.55, W_(("merah", 23.18, False), ("berkelip-kelip", 23.72, True))),
    (25.32, W_(("Berminat", 24.64, False), ("dengan", 24.96, False))),
    (26.45, W_(("lampu", 25.32, False), ("kepala", 25.70, True), ("ni", 26.10, False))),
    (27.41, W_(("Dapatkan", 26.50, False), ("di", 26.84, False), ("beg kuning", 26.96, True))),
]
HOOK = dict(end=6.9, y=100, kicker="lampu kepala", title="terang",
            options=[("Zoom out", "01"), ("Zoom in", "02")], select_at=[1.60, 2.34])
SECTIONS = [  # (mula, tamat, label, "n / 3", subtajuk)
    (7.12, 13.90, "kelebihan", "1 / 3", "indikator bateri & getah lembut"),
    (13.94, 19.30, "kelebihan", "2 / 3", "3 warna cahaya depan"),
    (19.32, 24.50, "kelebihan", "3 / 3", "lampu sisi"),
]
STICKERS = [  # (mula, tamat, teks, x, y, sudut)
    (8.92, 13.8, "indikator bateri", 50, 260, 2.0),
    (10.88, 13.8, "getah lembut", 80, 340, -1.5),
    (12.14, 13.8, "tunduk / dongak ✓", 110, 420, 1.5),
    (16.80, 19.2, "putih", 50, 260, 2.0),
    (17.76, 19.2, "kuning", 80, 340, -1.5),
    (18.84, 19.2, "biru ✓", 110, 420, 1.5),
    (22.08, 24.4, "putih", 50, 260, 2.0),
    (22.78, 24.4, "merah", 80, 340, -1.5),
    (23.72, 24.4, "merah berkelip ✓", 110, 420, 1.5),
]
CIRCLES = []
COVERS = [  # at = masa video ASAL
    dict(at=66.8, name="Lampu Kepala", points=["sangat terang", "boleh zoom", "indikator bateri"]),
    dict(at=56.5, name="Lampu Kepala", points=["3 warna cahaya", "lampu sisi", "getah lembut"]),
]
BIG_WORDS = []
CTA = dict(title="terang", title_at=24.64, title_y=230, card_at=24.90, card_y=1460,
           card_label="Lampu Kepala", name="Lampu Kepala", tags="sangat terang · boleh zoom · lampu sisi",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
