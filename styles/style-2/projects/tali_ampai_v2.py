# Tali ampai berlubang windproof v2 (Drive 1U9GpxleO5IHbz0gyrbF1hK_KwIk5OFKG) — produk sama dengan projects/tali_ampai.py
# Cover: python3 -I tools/cover/make_cover.py <raw> 32.5 cover.png --style 2 --kicker "windproof · tak merapat" --title "Tali ampai *berlubang*" --pills "Sangat kuat,Susah putus,Senang kering" --y 1250
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)
REMOVE = [
    (3.80, 4.42),    # "okay" sebelum "specialnya"
    (8.60, 10.62),   # "okay, aa, dia" sebelum "kita sangkut hanger"
]
SRC_END = 36.75
TAIL = 1.2
END = 31.04
CAPTION_Y = 655

CAPTIONS = [
    (1.11, [("Tali", 0.02, ""), ("ampai", 0.34, "box"), ("yang", 0.86, "")]),
    (2.04, [("berlubang,", 1.11, "serif")]),
    (2.96, [("windproof.", 2.04, "box")]),
    (4.12, [("Specialnya", 2.96, ""), ("tali", 3.55, "box"), ("ni,", 3.82, "")]),
    (5.39, [("walaupun", 4.12, ""), ("dia", 4.68, ""), ("kecil,", 4.89, "serif")]),
    (6.26, [("dia", 5.39, ""), ("sangat", 5.55, ""), ("kuat,", 5.97, "box")]),
    (7.24, [("susah", 6.26, ""), ("nak", 6.61, ""), ("putus.", 6.82, "serif")]),
    (8.24, [("Kita", 7.24, ""), ("sangkut", 7.57, ""), ("hanger", 7.88, "box")]),
    (8.98, [("pada", 8.24, ""), ("bahagian", 8.50, "")]),
    (9.88, [("lubang-lubang", 8.98, "serif"), ("ni,", 9.84, "")]),
    (10.74, [("hanger", 9.88, ""), ("banyak", 10.21, "box"), ("atau", 10.44, "")]),
    (11.33, [("apa", 10.74, ""), ("semua,", 10.84, "")]),
    (12.31, [("dia", 11.33, ""), ("tak", 11.41, ""), ("melenduk,", 11.58, "serif")]),
    (13.20, [("dia", 12.31, ""), ("tak", 12.48, ""), ("bergerak.", 12.66, "box")]),
    (14.25, [("Berbanding,", 13.20, "serif")]),
    (15.60, [("kali", 14.25, ""), ("ini", 14.65, ""), ("aku", 14.88, ""), ("pakai", 15.15, "")]),
    (16.80, [("tali", 15.60, ""), ("biasa", 15.94, "box"), ("saja,", 16.40, "")]),
    (17.66, [("sangkut", 16.80, ""), ("hanger,", 17.16, "")]),
    (18.61, [("dia", 17.66, ""), ("melenduk,", 17.83, "serif")]),
    (19.72, [("dia", 18.61, ""), ("akan", 18.79, ""), ("merapat.", 19.04, "box")]),
    (20.58, [("Bila", 19.72, ""), ("macam", 20.05, ""), ("ni,", 20.25, "")]),
    (21.17, [("pakaian", 20.58, "box")]),
    (22.12, [("susah", 21.17, ""), ("nak", 21.37, ""), ("kering.", 21.55, "serif")]),
    (23.04, [("Nah", 22.12, ""), ("macam", 22.45, ""), ("ni,", 22.69, "")]),
    (23.95, [("dia", 23.04, ""), ("tak", 23.25, ""), ("merapat,", 23.57, "box")]),
    (25.22, [("pakaian", 23.95, ""), ("dia", 24.61, ""), ("senang", 24.80, "serif")]),
    (25.96, [("nak", 25.22, ""), ("kering", 25.43, "box")]),
    (27.40, [("sebabnya", 25.96, ""), ("pengaliran", 26.62, "")]),
    (28.75, [("udara", 27.40, "box"), ("tak", 27.62, ""), ("terganggu.", 27.82, "serif")]),
    (29.54, [("Berminat,", 28.75, ""), ("dapatkan", 29.08, "")]),
    (31.04, [("di", 29.54, ""), ("beg kuning.", 29.81, "box")]),
]

HOOK = dict(start=0.15, end=2.04, text="review **tali ampai**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.96, end=7.24, kicker="01 · KUAT", title="Kecil tapi *kuat*",
         items=[("Walaupun kecil", 4.89), ("Sangat kuat", 5.55), ("Susah nak putus", 6.82)]),
    dict(kind="check", start=7.24, end=13.20, kicker="02 · BERLUBANG", title="Tak *bergerak*",
         items=[("Sangkut di lubang", 8.98), ("Tak melenduk", 11.58), ("Tak bergerak", 12.66)]),
    dict(kind="vs", start=13.20, end=25.96, kicker="03 · TALI BIASA", old="Tali biasa", new="Berlubang", new_at=22.12),
]
RAIL = dict(start=2.96, end=25.96, steps=[(2.96, "Kuat"), (7.24, "Berlubang"), (13.20, "Banding")])
# raw habis ~0.9 s selepas "beg kuning" -> CTA mula pada "sebabnya", ciri terakhir jadi baris CTA (contoh kuali.py)
CTA = dict(start=25.96, button_at=28.84, button="Tekan *beg kuning*",
           items=["Tali ampai berlubang", "Kuat, susah nak putus", "Udara tak terganggu"])

# Gambar listing (assets/products/tali_ampai/, simpan untuk video akan datang) – padan dengan apa yang disebut
IMAGES = [
    dict(src="assets/products/tali_ampai/p1_windproof.jpg", start=2.10, end=3.50),        # "windproof"
    dict(src="assets/products/tali_ampai/p4_sangkut_hanger.jpg", start=7.60, end=9.00),   # "kita sangkut hanger pada bahagian lubang-lubang"
    dict(src="assets/products/tali_ampai/p7_six_column.jpg", start=23.10, end=24.50),     # "dia tak merapat"
]
