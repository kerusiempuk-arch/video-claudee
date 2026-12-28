# Teko Tyeso putih (Drive 1eQ_Ibbqo7MkhYrmDJSuovVJAUZXwV8wV)
REMOVE = [
    (7.24, 8.56),    # "haa ni" + senyap sebelum "Terbalik"
    (19.28, 23.00),  # "okey" + "lebih selamat, desain…" cubaan pertama (diulang penuh selepas tu)
]
SRC_END = 28.98
TAIL = 1.2
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}   # teko putih: auto lebih tinggi, produk pudar
# --- overlay, masa ikut video SELEPAS dipotong
END = 23.67
CAPTION_Y = 655
CAPTION_YS = [(0, 655), (2.4, 1325)]   # teko di tengah skrin (picu & penutup mesti nampak) → caption di badan bawah teko
CAPTION_Y_CTA = "below"                # muka muncul semula masa CTA

CAPTIONS = [
    (1.34, [("Ini", 0.06, ""), ("teko", 0.52, "box"), ("rumah", 0.92, "")]),
    (2.38, [("aku,", 1.36, ""), ("yang", 1.68, ""), ("lama.", 1.92, "serif")]),
    (3.56, [("Ini", 2.46, ""), ("yang", 2.92, ""), ("baru,", 3.22, "box")]),
    (4.84, [("daripada", 3.58, ""), ("Tyeso.", 4.20, "serif")]),
    (5.66, [("Aku", 4.92, ""), ("beli", 5.22, ""), ("yang", 5.48, "")]),
    (7.22, [("warna", 5.70, ""), ("putih", 6.20, "box"), ("macam ni.", 6.72, "")]),
    (8.20, [("Terbalik,", 7.30, "box")]),
    (9.40, [("dia", 8.26, ""), ("tak", 8.66, ""), ("tumpah.", 8.92, "serif")]),
    (10.76, [("Kalau", 9.48, ""), ("yang ni,", 9.76, ""), ("terbalik,", 10.15, "box")]),
    (12.06, [("confirm", 10.84, ""), ("air", 11.32, ""), ("tumpah.", 11.52, "serif")]),
    (13.08, [("Sebab", 12.12, ""), ("apa?", 12.50, "")]),
    (14.68, [("Ini,", 13.14, ""), ("dia", 13.68, ""), ("ada", 13.86, ""), ("picu dia.", 14.12, "box")]),
    (15.98, [("Kalau", 14.74, ""), ("kita", 15.02, ""), ("nak", 15.26, ""), ("tuang air,", 15.48, "serif")]),
    (16.74, [("kita", 16.02, ""), ("tekan,", 16.30, "box")]),
    (17.68, [("baru", 16.78, ""), ("air", 16.96, ""), ("keluar.", 17.18, "serif")]),
    (18.52, [("Lebih", 17.80, ""), ("selamat,", 18.12, "box")]),
    (19.84, [("desain pun", 18.54, ""), ("sangat", 19.02, ""), ("menarik.", 19.38, "serif")]),
    (21.30, [("Ada", 20.01, ""), ("pelbagai", 20.25, ""), ("warna.", 20.85, "box")]),
    (23.67, [("Berminat,", 21.34, ""), ("klik", 22.13, ""), ("beg kuning.", 22.36, "box")]),
]
HOOK = dict(start=0.15, end=2.6, text="review **teko Tyeso**", x=480, y=440)   # atas teko, tepi muka

CARDS = [
    dict(kind="vs", start=0.15, end=4.88, kicker="TUKAR TEKO", old="Yang lama", new="Yang baru", new_at=3.22),
    dict(kind="icon", start=4.88, end=7.24, kicker="01 · WARNA", title="Warna *putih*", icon="heart"),
    dict(kind="check", start=7.24, end=9.44, kicker="02 · TERBALIK", title="Air *tak tumpah*",
         items=[("Teko terbalik", 7.45), ("Tak tumpah", 8.92)]),
    dict(kind="vs", start=9.44, end=12.10, kicker="TEKO LAMA · TYESO", old="Tumpah", new="Tak tumpah", new_at=11.52),
    dict(kind="check", start=12.10, end=17.69, kicker="03 · PICU", title="Tekan, *baru keluar*",
         items=[("Ada picu", 14.15), ("Tekan picu", 16.30), ("Air keluar", 17.18)]),
    dict(kind="check", start=17.69, end=19.86, kicker="04 · DESAIN", title="Sangat *menarik*",
         items=[("Lebih selamat", 18.12), ("Desain menarik", 19.38)]),
]
RAIL = dict(start=4.88, end=19.86, steps=[(4.88, "Warna putih"), (7.24, "Tak tumpah"), (12.10, "Tekan picu"), (17.69, "Desain")])
CTA = dict(start=19.86, button_at=21.4, button="Tekan *beg kuning*",
           items=["Terbalik, tak tumpah", "Tekan picu, baru air keluar", "Ada pelbagai warna"])
