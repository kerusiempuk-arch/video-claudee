# Perangkap Cicak v2 (Drive 1hYM9KqiTUXJMM05hQ6ONcXSbSmBnEr3_) — produk sama dengan perangkap_cicak.py (video lain)
# Bina: python3 -I styles/style-2/build.py work/v1hY/raw.mp4 styles/style-2/projects/perangkap_cicak_v2.py work/v1hY/hf

REMOVE = [
    (0.00, 0.50),    # "Aa," pembuka
    (2.58, 3.11),    # "Okey,"
    (5.28, 7.58),    # "aa" / bunyi kecil sebelum "ini, pelekat dia"
    (11.58, 13.18),  # "Harga dia." – tak jelas & tergantung (harga tak disebut)
    (17.10, 19.62),  # "kita buka seal dia," – ulang, simpan "buka seal"
    (20.78, 22.32),  # "Okey, aa"
    (26.90, 28.64),  # "Okey, aa bila letak" – ulang, simpan "bila letak umpan tu"
    (32.70, 35.47),  # "Okey, aa ni, aa"
    (38.20, 38.50),  # "ya"
    (39.13, 39.66),  # "aa" selepas "jangka"
    (41.72, 42.36),  # "okey"
]
SRC_END = 49.78
TAIL = 1.2

END = 33.11
CAPTION_Y = 655       # bawah dagu; produk di atas meja paras pinggang

CAPTIONS = [
    (0.70, [("Ni", 0.03, ""), ("aku", 0.20, ""), ("baru", 0.48, "")]),
    (1.60, [("dapatkan", 0.72, "")]),
    (2.10, [("perangkap", 1.60, ""), ("cicak.", 1.85, "serif")]),
    (3.04, [("Kita", 2.10, ""), ("buka.", 2.45, "")]),
    (4.27, [("Ini", 3.04, ""), ("umpan", 3.35, "box"), ("dia,", 3.85, "")]),
    (6.00, [("ini", 4.27, ""), ("pelekat", 5.20, "box"), ("dia,", 5.47, "")]),
    (7.93, [("sepuluh", 6.00, ""), ("pieces", 6.50, "serif"), ("semua.", 7.00, "")]),
    (8.95, [("Ini", 7.95, ""), ("kita", 8.15, ""), ("buka", 8.40, ""), ("dia", 8.75, "")]),
    (9.68, [("macam", 8.95, ""), ("ni.", 9.25, "")]),
    (10.75, [("Ini", 9.68, ""), ("dia", 9.95, ""), ("punya", 10.25, "")]),
    (11.33, [("seal", 10.75, "box"), ("dia,", 11.05, "")]),
    (12.49, [("buka", 11.33, ""), ("seal.", 11.90, "serif")]),
    (13.20, [("Kemudian", 12.49, "")]),
    (14.55, [("ini", 13.20, ""), ("dia", 13.45, ""), ("melekat", 13.70, "box"), ("ni,", 14.06, "")]),
    (15.50, [("kat", 14.55, ""), ("tengah-tengah", 14.75, "serif"), ("ni,", 15.30, "")]),
    (16.90, [("terletak", 15.50, ""), ("umpan", 15.98, "box"), ("dia.", 16.37, "")]),
    (18.23, [("Bila", 16.90, ""), ("letak", 17.17, ""), ("umpan", 17.55, "box"), ("tu,", 17.95, "")]),
    (19.34, [("ini", 18.23, ""), ("atas", 18.74, ""), ("ni,", 18.92, "")]),
    (20.83, [("kita", 19.34, ""), ("pasang", 19.55, "serif"), ("saja", 19.95, ""), ("macam ni.", 20.25, "")]),
    (22.09, [("Nanti", 20.83, ""), ("dia", 21.15, ""), ("akan", 21.35, ""), ("melekat,", 21.60, "box")]),
    (22.96, [("kita", 22.09, ""), ("letak", 22.27, ""), ("saja", 22.55, "")]),
    (23.54, [("kat", 22.96, ""), ("mana-mana,", 23.14, "serif")]),
    (24.18, [("kita", 23.54, ""), ("jangka", 23.85, "")]),
    (25.20, [("laluan", 24.18, ""), ("cicak,", 24.69, "box")]),
    (26.25, [("dah", 25.20, ""), ("cicak", 25.33, ""), ("akan", 25.62, ""), ("datang.", 25.85, "")]),
    (27.23, [("Sangat", 26.25, ""), ("senang.", 26.62, "serif")]),
    (28.40, [("Bukan", 27.23, ""), ("sahaja", 27.55, ""), ("cicak,", 27.95, "")]),
    (29.30, [("lipas", 28.40, "box"), ("pun", 28.70, ""), ("boleh.", 28.88, "")]),
    (30.50, [("Berminat", 29.30, ""), ("dengan", 29.85, "")]),
    (31.64, [("perangkap", 30.50, ""), ("cicak", 31.00, "box"), ("ni,", 31.35, "")]),
    (33.11, [("klik", 31.64, ""), ("beg kuning", 31.82, "serif")]),
]

HOOK = dict(start=0.15, end=2.10, text="review **perangkap cicak**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.04, end=7.93, kicker="DAPAT 1 SET", title="10 pieces *semua*",
         items=[("Umpan", 3.35), ("Pelekat", 5.20), ("Sepuluh pieces", 6.00)]),
    dict(kind="check", start=7.93, end=12.49, kicker="01 · BUKA", title="Buka *seal*",
         items=[("Buka kotak", 8.40), ("Buka seal", 11.33)]),
    dict(kind="check", start=12.49, end=16.90, kicker="02 · UMPAN", title="Di *tengah-tengah*",
         items=[("Pelekat", 13.70), ("Tengah-tengah", 14.75), ("Terletak umpan", 15.98)]),
    dict(kind="check", start=16.90, end=20.83, kicker="03 · PASANG", title="Pasang *saja*",
         items=[("Letak umpan", 17.55), ("Pasang atas", 19.55)]),
    dict(kind="check", start=20.83, end=26.25, kicker="04 · LETAK", title="Mana-*mana*",
         items=[("Terus melekat", 21.60), ("Letak mana-mana", 23.14), ("Laluan cicak", 24.18)]),
]
RAIL = dict(start=7.93, end=26.25, steps=[(7.93, "Buka seal"), (12.49, "Umpan"), (16.90, "Pasang"),
                                          (20.83, "Letak")])
CTA = dict(start=26.25, button_at=30.91, button="Tekan *beg kuning*",
           items=["Sepuluh pieces", "Senang pasang", "Sangat senang", "Cicak & lipas pun boleh"])
