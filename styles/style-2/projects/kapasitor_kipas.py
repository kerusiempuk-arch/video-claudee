# Kapasitor kipas siling (Drive 1n1xhQQ8ri69-0KLO4SQAq_Ky7MOsPq34) — Style 2
REMOVE = [
    (0.00, 0.68),    # senyap + "aa" sebelum "kat rumah"
    (3.68, 3.87),    # "aa" melekat depan "biasa"
    (6.28, 6.82),    # "aa" sebelum "tukar"
    (9.29, 9.60),    # "se-" gagap sebelum "seperti"
    (11.17, 12.20),  # "okey, aa" melekat depan "nak pasang"
    (16.14, 16.36),  # "aa" sebelum "senang saja"
    (17.24, 17.84),  # "okey" sebelum "berminat"
]
SRC_END = 19.80
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 16.16
CAPTION_Y = 655
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}  # bilik gelap, baju cerah

CAPTIONS = [
    (0.76, [("Kat", 0.04, ""), ("rumah,", 0.18, "")]),
    (1.72, [("kipas siling", 0.82, "box"), ("tu,", 1.50, "")]),
    (2.94, [("yang", 1.76, ""), ("dah", 2.00, ""), ("perlahan", 2.15, "serif"), ("tu,", 2.76, "")]),
    (4.14, [("biasa", 2.98, ""), ("masalah", 3.40, ""), ("dia,", 3.78, "")]),
    (5.36, [("kapasitor", 4.22, "box"), ("kipas.", 4.80, "")]),
    (6.84, [("Tukar", 5.40, ""), ("saja", 5.75, ""), ("kapasitor", 6.05, "box"), ("ni,", 6.60, "")]),
    (7.86, [("dia", 6.88, ""), ("akan", 7.02, ""), ("laju balik", 7.22, "serif")]),
    (9.36, [("seperti", 7.90, ""), ("yang", 8.42, ""), ("asal.", 8.70, "")]),
    (10.14, [("Nak", 9.40, ""), ("pasang,", 9.56, "")]),
    (11.16, [("buka", 10.18, "box"), ("yang", 10.42, ""), ("lama,", 10.62, "")]),
    (12.26, [("dah", 11.20, ""), ("kita", 11.38, ""), ("sambung wayar", 11.58, "box")]),
    (13.36, [("seperti", 12.30, ""), ("yang", 12.65, ""), ("lama.", 12.90, "")]),
    (14.32, [("Senang", 13.40, "serif"), ("saja.", 13.85, "")]),
    (14.96, [("Berminat,", 14.36, ""), ("dapatkan", 14.64, "")]),
    (16.16, [("di", 14.98, ""), ("beg kuning", 15.08, "serif")]),
]
HOOK = dict(start=0.15, end=2.05, text="review **kapasitor kipas**", x=300, y=790)
CARDS = [
    dict(kind="check", start=2.10, end=5.34, kicker="MASALAH", title="Kipas *perlahan*?",
         items=[("Kipas siling dah perlahan", 2.76), ("Masalah kapasitor", 4.24)]),
    dict(kind="check", start=5.36, end=9.38, kicker="01 · TUKAR", title="Laju *balik*",
         items=[("Tukar kapasitor saja", 6.05), ("Laju balik", 7.24), ("Seperti yang asal", 8.70)]),
    dict(kind="check", start=9.40, end=12.28, kicker="02 · PASANG", title="Cara *pasang*",
         items=[("Tutup suis utama dulu", 9.90), ("Buka yang lama", 10.40), ("Sambung wayar", 11.60)]),
]
RAIL = dict(side="right", start=5.36, end=12.28, steps=[(5.36, "Tukar"), (9.40, "Pasang")])
CTA = dict(start=12.30, button_at=13.98, button="Tekan *beg kuning*",
           items=["Kipas laju balik", "Sambung seperti yang lama", "Senang saja"])
# Cover: t=3.0 --y 640 --bright 0.12 (kad di dada, muka + dua-dua tangan nampak), 2 pil: --kicker "kipas siling · perlahan" --title "Kapasitor *kipas*" --pills "Laju balik,Senang pasang"
# "Tutup suis utama dulu" tidak disebut – owner minta tambah (keselamatan)
