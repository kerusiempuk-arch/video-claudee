# Perangkap Cicak v2 (Drive 1hYM9KqiTUXJMM05hQ6ONcXSbSmBnEr3_) — produk sama dengan perangkap_cicak.py (video lain)
# Bina: python3 -I styles/style-2/build.py work/v1hY/raw.mp4 styles/style-2/projects/perangkap_cicak_v2.py work/v1hY/hf
# Cover: python3 -I tools/cover/make_cover.py <raw> 2.0 cover.png --style 2 --kicker "cicak · lipas · umpan" --title "Perangkap cicak *senang*" --pills "Sepuluh pieces,Senang pasang" --y 700  (kotak paras pinggang → kad atas dada)

REMOVE = [
    (0.00, 0.50),    # "Aa," pembuka
    (2.88, 3.26),    # "Okey," – simpan "-cak" (2.71–2.85) supaya "perangkap cicak" penuh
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

END = 33.26
CAPTION_Y = 655       # bawah dagu; produk di atas meja paras pinggang

CAPTIONS = [
    (0.70, [("Ni", 0.03, ""), ("aku", 0.20, ""), ("baru", 0.48, "")]),
    (1.60, [("dapatkan", 0.72, "")]),
    (2.25, [("perangkap", 1.60, ""), ("cicak.", 1.85, "serif")]),
    (3.19, [("Kita", 2.40, ""), ("buka.", 2.60, "")]),
    (4.42, [("Ini", 3.19, ""), ("umpan", 3.50, "box"), ("dia,", 4.00, "")]),
    (6.15, [("ini", 4.42, ""), ("pelekat", 5.35, "box"), ("dia,", 5.62, "")]),
    (8.08, [("sepuluh", 6.15, ""), ("pieces", 6.65, "serif"), ("semua.", 7.15, "")]),
    (9.10, [("Ini", 8.10, ""), ("kita", 8.30, ""), ("buka", 8.55, ""), ("dia", 8.90, "")]),
    (9.83, [("macam", 9.10, ""), ("ni.", 9.40, "")]),
    (10.90, [("Ini", 9.83, ""), ("dia", 10.10, ""), ("punya", 10.40, "")]),
    (11.48, [("seal", 10.90, "box"), ("dia,", 11.20, "")]),
    (12.64, [("buka", 11.48, ""), ("seal.", 12.05, "serif")]),
    (13.35, [("Kemudian", 12.64, "")]),
    (14.70, [("ini", 13.35, ""), ("dia", 13.60, ""), ("melekat", 13.85, "box"), ("ni,", 14.21, "")]),
    (15.65, [("kat", 14.70, ""), ("tengah-tengah", 14.90, "serif"), ("ni,", 15.45, "")]),
    (17.05, [("terletak", 15.65, ""), ("umpan", 16.13, "box"), ("dia.", 16.52, "")]),
    (18.38, [("Bila", 17.05, ""), ("letak", 17.32, ""), ("umpan", 17.70, "box"), ("tu,", 18.10, "")]),
    (19.49, [("ini", 18.38, ""), ("atas", 18.89, ""), ("ni,", 19.07, "")]),
    (20.98, [("kita", 19.49, ""), ("pasang", 19.70, "serif"), ("saja", 20.10, ""), ("macam ni.", 20.40, "")]),
    (22.24, [("Nanti", 20.98, ""), ("dia", 21.30, ""), ("akan", 21.50, ""), ("melekat,", 21.75, "box")]),
    (23.11, [("kita", 22.24, ""), ("letak", 22.42, ""), ("saja", 22.70, "")]),
    (23.69, [("kat", 23.11, ""), ("mana-mana,", 23.29, "serif")]),
    (24.33, [("kita", 23.69, ""), ("jangka", 24.00, "")]),
    (25.35, [("laluan", 24.33, ""), ("cicak,", 24.84, "box")]),
    (26.40, [("dah", 25.35, ""), ("cicak", 25.48, ""), ("akan", 25.77, ""), ("datang.", 26.00, "")]),
    (27.38, [("Sangat", 26.40, ""), ("senang.", 26.77, "serif")]),
    (28.55, [("Bukan", 27.38, ""), ("sahaja", 27.70, ""), ("cicak,", 28.10, "")]),
    (29.45, [("lipas", 28.55, "box"), ("pun", 28.85, ""), ("boleh.", 29.03, "")]),
    (30.65, [("Berminat", 29.45, ""), ("dengan", 30.00, "")]),
    (31.79, [("perangkap", 30.65, ""), ("cicak", 31.15, "box"), ("ni,", 31.50, "")]),
    (33.26, [("klik", 31.79, ""), ("beg kuning", 31.97, "serif")]),
]

HOOK = dict(start=0.15, end=2.25, text="review **perangkap cicak**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.19, end=8.08, kicker="DAPAT 1 SET", title="10 pieces *semua*",
         items=[("Umpan", 3.50), ("Pelekat", 5.35), ("Sepuluh pieces", 6.15)]),
    dict(kind="check", start=8.08, end=12.64, kicker="01 · BUKA", title="Buka *seal*",
         items=[("Buka kotak", 8.55), ("Buka seal", 11.48)]),
    dict(kind="check", start=12.64, end=17.05, kicker="02 · UMPAN", title="Di *tengah-tengah*",
         items=[("Pelekat", 13.85), ("Tengah-tengah", 14.90), ("Terletak umpan", 16.13)]),
    dict(kind="check", start=17.05, end=20.98, kicker="03 · PASANG", title="Pasang *saja*",
         items=[("Letak umpan", 17.70), ("Pasang atas", 19.70)]),
    dict(kind="check", start=20.98, end=26.40, kicker="04 · LETAK", title="Mana-*mana*",
         items=[("Terus melekat", 21.75), ("Letak mana-mana", 23.29), ("Laluan cicak", 24.33)]),
]
RAIL = dict(start=8.08, end=26.40, steps=[(8.08, "Buka seal"), (12.64, "Umpan"), (17.05, "Pasang"),
                                          (20.98, "Letak")])
CTA = dict(start=26.40, button_at=31.06, button="Tekan *beg kuning*",
           items=["Sepuluh pieces", "Senang pasang", "Sangat senang", "Cicak & lipas pun boleh"])
