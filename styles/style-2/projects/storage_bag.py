# Storage bag besar, beli 3 pieces (Drive 1V55mZmciDqjeoexJP-MebrD0vLMlA01N)
REMOVE = [
    (0.00, 0.23),    # senyap awal
    (2.14, 2.76),    # "Aa,"
    (6.51, 7.37),    # "okey. Aa"
    (14.92, 15.62),  # "okey."
    (19.30, 19.70),  # bunyi kecil sebelum "sampai"
    (24.10, 28.38),  # bunyi zip / bising, tiada suara
    (29.93, 31.45),  # "kanan." pertama (ulangan)
    (33.92, 34.52),  # "aa"
    (37.17, 38.02),  # "okey."
]
SRC_END = 47.50
TAIL = 1.2
AUDIO_END = 46.95
# --- overlay, masa ikut video SELEPAS dipotong
END = 36.47
CAPTION_Y = 655

CAPTIONS = [
    (0.81, [("Besar", 0.20, ""), ("betul", 0.45, "")]),
    (2.07, [("storage", 0.85, "box"), ("bag", 1.50, ""), ("ni.", 1.78, "")]),
    (3.12, [("Tengok,", 2.07, ""), ("aku", 2.25, ""), ("sekali", 2.32, ""), ("beli", 2.79, "")]),
    (4.11, [("tiga", 3.12, "box"), ("pieces,", 3.45, "")]),
    (4.68, [("sekali", 4.11, ""), ("aku", 4.34, ""), ("dapat", 4.50, "")]),
    (5.60, [("sebanyak", 4.68, "serif"), ("ni.", 5.25, "")]),
    (7.18, [("Nak", 5.62, ""), ("simpan", 5.90, ""), ("selimut", 6.40, "box"), ("ke,", 6.95, "")]),
    (8.00, [("bantal", 7.20, "box"), ("ke,", 7.70, "")]),
    (9.08, [("ataupun", 8.00, ""), ("barang-barang", 8.42, "")]),
    (9.76, [("yang", 9.08, ""), ("besar", 9.33, "box")]),
    (10.46, [("kat", 9.76, ""), ("rumah", 9.85, ""), ("tu,", 10.15, "")]),
    (11.20, [("letak", 10.46, ""), ("dalam", 10.70, ""), ("ni.", 10.95, "")]),
    (12.30, [("Lebih", 11.28, ""), ("tersusun,", 11.56, "serif")]),
    (12.92, [("lebih", 12.35, ""), ("kemas.", 12.58, "serif")]),
    (14.68, [("Zip", 12.94, "box"), ("dia", 13.17, ""), ("keliling.", 13.55, "serif")]),
    (15.75, [("Tengok", 14.70, ""), ("aku", 15.16, ""), ("buka", 15.45, "")]),
    (16.55, [("zip", 15.81, "box"), ("dia,", 16.05, "")]),
    (18.00, [("sampai", 16.58, ""), ("ke", 17.20, ""), ("hujung.", 17.35, "serif")]),
    (18.90, [("Jadinya", 17.95, ""), ("kita", 18.45, ""), ("nak", 18.75, "")]),
    (20.24, [("isi", 18.90, ""), ("barang", 19.05, "box"), ("kat dalam ni,", 19.40, "")]),
    (21.02, [("senang.", 20.33, "serif")]),
    (22.44, [("Zip", 21.00, "box"), ("dia", 21.22, ""), ("ada", 21.50, ""), ("dua,", 21.82, "serif")]),
    (23.25, [("kanan", 22.49, "box"), ("dan", 22.75, ""), ("kiri", 22.94, "box")]),
    (24.00, [("yang", 23.25, ""), ("kita", 23.50, ""), ("boleh", 23.69, "")]),
    (24.92, [("buka", 24.00, ""), ("macam", 24.24, ""), ("ni.", 24.55, "")]),
    (25.79, [("Isi", 25.07, ""), ("barang,", 25.30, "box")]),
    (26.40, [("senang,", 25.96, "serif")]),
    (27.63, [("letak", 26.40, ""), ("dalam", 26.68, ""), ("ni", 26.96, ""), ("sahaja.", 27.07, "")]),
    (29.01, [("Siap", 27.65, ""), ("ada", 28.22, ""), ("tangkai", 28.46, "box")]),
    (30.33, [("lagi,", 29.01, ""), ("kiri", 29.43, ""), ("kanan.", 29.77, "serif")]),
    (31.55, [("Senang", 30.33, ""), ("nak", 30.70, ""), ("bawa.", 30.89, "serif")]),
    (32.92, [("Dia", 31.55, ""), ("pun", 31.80, ""), ("tebal.", 32.22, "serif")]),
    (34.00, [("Berminat", 32.92, ""), ("dengan", 33.37, "")]),
    (34.97, [("storage", 34.00, "box"), ("bag", 34.30, ""), ("ni,", 34.64, "")]),
    (36.47, [("dapatkan", 34.97, ""), ("di", 35.24, ""), ("beg kuning.", 35.40, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **storage bag**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.07, end=5.60, kicker="DAPAT 3 PIECES", title="Sekali *beli*",
         items=[("3 pieces", 3.12), ("Dapat sebanyak ni", 4.68)]),
    dict(kind="check", start=5.60, end=12.94, kicker="01 · SIMPAN", title="Lebih *kemas*",
         items=[("Selimut", 6.40), ("Bantal", 7.20), ("Barang besar", 9.33)]),
    dict(kind="check", start=12.94, end=21.00, kicker="02 · ZIP", title="Zip *keliling*",
         items=[("Keliling", 13.55), ("Buka sampai hujung", 17.35), ("Senang isi barang", 20.33)]),
    dict(kind="check", start=21.00, end=27.65, kicker="03 · ZIP DUA", title="Kanan & *kiri*",
         items=[("Zip ada dua", 21.82), ("Buka kanan & kiri", 22.94), ("Senang isi barang", 25.96)]),
    dict(kind="check", start=27.65, end=31.55, kicker="04 · TANGKAI", title="Senang *bawa*",
         items=[("Tangkai kiri kanan", 29.77), ("Senang nak bawa", 30.89)]),
]
RAIL = dict(start=5.60, end=31.55, steps=[(5.60, "Simpan"), (12.94, "Zip keliling"), (21.00, "Zip dua"), (27.65, "Tangkai")])
CTA = dict(start=31.55, button_at=34.27, button="Tekan *beg kuning*",
           items=["3 pieces sekali beli", "Zip keliling", "Tangkai kiri kanan", "Tebal"])
