# Minyak gris pintu kereta (Drive 1xUifXAckZ_9NjvWqFELRbwpZRJvHVs05)
# Tajuk CTA putih (latar gelap) – selepas SETIAP build.py jalankan:
#   sed -i 's/color: rgb(22,22,26); line-height: 1;/color: #fff; text-shadow: 0 4px 18px rgba(0,0,0,.45); line-height: 1;/' <work>/hf/compositions/cta.html
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (2.30, 5.31),    # senyap / bunyi pintu + "aaa"
    (6.40, 7.30),    # "okey"
    (10.45, 11.37),  # "okey, okey"
    (31.90, 32.72),  # bunyi pendek
    (35.93, 36.96),  # "okey"
]
SRC_END = 43.66
TAIL = 0.0
PUNCH_Y = 0.4        # muka hanya di awal & hujung, tengah tangan + produk

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 30.26
CAPTION_Y = 680
CARD_Y = 1420
ZOOM = 0.04
CAPTION_ACCENT = (255, 212, 59, 255)   # latar kelabu pintu + baju biru: biru-ungu tenggelam

CAPTIONS = [
    (1.30, [("Tengok", 0.10, False), ("aku", 0.70, False), ("buka,", 0.92, True)]),
    (2.30, [("aku", 1.38, False), ("tutup", 1.50, True), ("pintu aku.", 1.74, False)]),
    (3.14, [("Ada", 2.46, False), ("bunyi.", 2.78, True)]),
    (4.12, [("Penyelesaian", 3.14, True), ("dia,", 3.82, False)]),
    (4.64, [("aku", 4.12, False), ("nak", 4.30, False), ("pakai", 4.40, False)]),
    (5.76, [("minyak", 4.72, False), ("gris", 5.32, True), ("ini.", 5.54, False)]),
    (6.68, [("Kat", 5.78, False), ("sini", 6.08, False)]),
    (8.12, [("dah", 6.72, False), ("berkarat", 7.10, True), ("dah.", 7.88, False)]),
    (9.20, [("Ataupun", 8.16, False), ("dia", 8.66, False), ("dah", 9.02, False)]),
    (10.80, [("bergesel", 9.22, True), ("terlalu", 9.98, False), ("kuat.", 10.36, False)]),
    (12.18, [("Jadi", 10.92, False), ("dah", 11.08, False), ("tak licin.", 11.40, True)]),
    (13.04, [("Aku", 12.22, False), ("sapu", 12.48, True)]),
    (13.60, [("minyak", 12.80, False), ("gris", 13.06, True), ("ini", 13.38, False)]),
    (15.08, [("supaya", 13.60, False), ("pergerakan", 14.36, False)]),
    (16.24, [("engsel", 15.08, True), ("pintu", 15.52, False), ("ini", 15.96, False)]),
    (17.14, [("lebih", 16.24, False), ("lancar.", 16.50, True)]),
    (18.24, [("Tak ada", 17.18, False), ("sangkut-sangkut,", 17.44, True)]),
    (19.36, [("tak ada", 18.24, False), ("karat.", 18.60, True)]),
    (20.28, [("Sangat", 19.64, False), ("senang.", 19.80, True)]),
    (21.80, [("Kita buat", 20.32, False), ("macam ini", 20.82, False), ("sahaja.", 21.34, False)]),
    (23.08, [("Siapa-siapa", 21.88, True), ("pun boleh", 22.30, False), ("buat.", 22.68, False)]),
    (24.86, [("Tak perlu", 23.14, False), ("berkemahiran", 23.56, True), ("tinggi.", 24.18, False)]),
    (26.76, [("Harga", 25.18, False), ("sangat", 25.56, False), ("murah.", 25.96, True)]),
    (27.46, [("Apa", 26.82, False), ("lagi?", 27.00, False)]),
    (29.10, [("Kongsikan", 27.56, False), ("benda", 28.32, False), ("yang baik.", 28.54, True)]),
    (29.64, [("Berminat,", 29.12, False)]),
    (30.26, [("klik", 29.64, False), ("beg", 29.80, True), ("kuning", 29.92, True)]),  # disebut "klik belakang ini"
]
HOOK = dict(end=5.72, y=100, kicker="pintu kereta dah", title="berbunyi",
            options=[("Buka pintu", "01"), ("Tutup pintu", "02"), ("Minyak gris", "03")], select_at=[0.92, 1.50, 4.72])
SECTIONS = [
    (12.22, 17.18, "kelebihan", "1 / 3", "pintu lebih lancar"),
    (17.18, 19.42, "kelebihan", "2 / 3", "tak sangkut, tak karat"),
    (19.42, 25.10, "kelebihan", "3 / 3", "senang guna"),
]
STICKERS = [
    (7.10, 12.15, "berkarat ✗", 50, 260, 2.0),
    (9.22, 12.15, "bergesel kuat ✗", 80, 340, -1.5),
    (11.40, 12.15, "tak licin ✗", 110, 420, 1.5),
    (12.80, 17.13, "sapu gris ✓", 50, 260, 2.0),
    (16.50, 17.13, "lebih lancar ✓", 80, 340, -1.5),
    (17.44, 19.37, "tak sangkut ✓", 50, 260, 2.0),
    (18.60, 19.37, "tak ada karat ✓", 80, 340, -1.5),
    (19.80, 25.05, "sangat senang ✓", 50, 260, 2.0),
    (21.88, 25.05, "siapa pun boleh ✓", 80, 340, -1.5),
    (23.56, 25.05, "tak perlu mahir ✓", 110, 420, 1.5),
]
CIRCLES = []
COVERS = [
    dict(at=43.3, name="Minyak Gris", points=["Pintu lancar", "Tak sangkut", "Senang guna"], text_up=-380),
    dict(at=9.0, name="Minyak Gris", points=["Pintu lancar", "Tak ada karat", "Harga murah"], text_up=-540),
]
PHOTOS = []
BIG_WORDS = [(25.96, 26.70, "murah", True)]  # tamat sebelum muka masuk frame (26.72)
CTA = dict(title="lancar", title_at=27.56, title_y=1290, card_at=27.95, card_y=1460,
           card_label="Minyak Gris", name="Minyak Gris", tags="lancar · tak karat · murah",
           button="Tekan beg kuning ↓", button_color=(255, 200, 40, 255), button_text_color=(22, 22, 26, 255))
