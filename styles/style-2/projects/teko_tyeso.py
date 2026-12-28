# Teko Tyeso putih (Drive 1eQ_Ibbqo7MkhYrmDJSuovVJAUZXwV8wV)
REMOVE = [
    (0.0, 0.285),    # "haa" sebelum "Ini"
    (2.36, 2.555),   # "haa" sebelum "Ini yang baru"
    (7.24, 8.56),    # "haa ni" + senyap sebelum "Terbalik"
    (19.28, 23.00),  # "okey" + "lebih selamat, desain…" cubaan pertama (diulang penuh selepas tu)
    (13.45, 13.78),  # "haa" sebelum "sebab apa" ("tumpah" habis 13.30)
]
SRC_END = 28.98
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}   # teko putih: auto lebih tinggi, produk pudar
# --- overlay, masa ikut video SELEPAS dipotong
END = 22.86
CAPTION_Y = 655
CAPTION_YS = [(0, 655), (1.9, 1325)]   # teko di tengah skrin (picu & penutup mesti nampak) → caption di badan bawah teko
CAPTION_Y_CTA = "below"                # muka muncul semula masa CTA

CAPTIONS = [
    (1.06, [("Ini", 0.00, ""), ("teko", 0.24, "box"), ("rumah", 0.64, "")]),
    (1.90, [("aku,", 1.08, ""), ("yang", 1.40, ""), ("lama.", 1.64, "serif")]),
    (3.08, [("Ini", 1.98, ""), ("yang", 2.44, ""), ("baru,", 2.74, "box")]),
    (4.36, [("daripada", 3.10, ""), ("Tyeso.", 3.72, "serif")]),
    (5.18, [("Aku", 4.44, ""), ("beli", 4.74, ""), ("yang", 5.00, "")]),
    (6.74, [("warna", 5.22, ""), ("putih", 5.72, "box"), ("macam ni.", 6.24, "")]),
    (7.72, [("Terbalik,", 6.82, "box")]),
    (8.92, [("dia", 7.78, ""), ("tak", 8.18, ""), ("tumpah.", 8.44, "serif")]),
    (10.28, [("Kalau", 9.00, ""), ("yang ni,", 9.28, ""), ("terbalik,", 9.67, "box")]),
    (11.25, [("confirm", 10.36, ""), ("air", 10.84, ""), ("tumpah.", 11.04, "serif")]),
    (12.27, [("Sebab", 11.31, ""), ("apa?", 11.69, "")]),
    (13.87, [("Ini,", 12.33, ""), ("dia", 12.87, ""), ("ada", 13.05, ""), ("picu dia.", 13.31, "box")]),
    (15.17, [("Kalau", 13.93, ""), ("kita", 14.21, ""), ("nak", 14.45, ""), ("tuang air,", 14.67, "serif")]),
    (15.93, [("kita", 15.21, ""), ("tekan,", 15.49, "box")]),
    (16.87, [("baru", 15.97, ""), ("air", 16.15, ""), ("keluar.", 16.37, "serif")]),
    (17.71, [("Lebih", 16.99, ""), ("selamat,", 17.31, "box")]),
    (19.03, [("desain pun", 17.73, ""), ("sangat", 18.21, ""), ("menarik.", 18.57, "serif")]),
    (20.49, [("Ada", 19.20, ""), ("pelbagai", 19.44, ""), ("warna.", 20.04, "box")]),
    (22.86, [("Berminat,", 20.53, ""), ("klik", 21.32, ""), ("beg kuning.", 21.55, "box")]),
]
HOOK = dict(start=0.15, end=2.12, text="review **teko Tyeso**", x=480, y=440)   # atas teko, tepi muka

CARDS = [
    dict(kind="vs", start=0.15, end=4.40, kicker="TUKAR TEKO", old="Yang lama", new="Yang baru", new_at=2.74),
    dict(kind="icon", start=4.40, end=6.76, kicker="01 · WARNA", title="Warna *putih*", icon="heart"),
    dict(kind="check", start=6.76, end=8.96, kicker="02 · TERBALIK", title="Air *tak tumpah*",
         items=[("Teko terbalik", 6.97), ("Tak tumpah", 8.44)]),
    dict(kind="vs", start=8.96, end=12.30, kicker="TEKO LAMA · TYESO", old="Tumpah", new="Tak tumpah", new_at=10.94),
    dict(kind="check", start=12.30, end=16.88, kicker="03 · PICU", title="Tekan, *baru keluar*",
         items=[("Ada picu", 13.34), ("Tekan picu", 15.49), ("Air keluar", 16.37)]),
    dict(kind="check", start=16.88, end=19.05, kicker="04 · DESAIN", title="Sangat *menarik*",
         items=[("Lebih selamat", 17.31), ("Desain menarik", 18.57)]),
]
RAIL = dict(start=4.40, end=19.05, steps=[(4.40, "Warna putih"), (6.76, "Tak tumpah"), (12.30, "Tekan picu"), (16.88, "Desain")])
CTA = dict(start=19.05, button_at=20.59, button="Tekan *beg kuning*",
           items=["Terbalik, tak tumpah", "Tekan picu, baru air keluar", "Ada pelbagai warna"])
# Cover: python3 -I tools/cover/make_cover.py work/teko_tyeso/raw.mp4 28.5 work/teko_tyeso/cover.png --style 2 --kicker "Terbalik · tak tumpah" --title "Teko *Tyeso*" --pills "Tekan picu,Pelbagai warna" --y 640
