# Set penyapu + penyodok boleh lipat (Drive 15ekB08yqGy6R_b4Bm4Tn5cIc4HoEGyoh)
# Cover: make_cover.py raw.mp4 33.0 --style 2 --kicker "SET PENYAPU · BOLEH LIPAT" --title "Set *penyapu*" --pills "Buang rambut senang,Jimat ruang" --y 560
# Bina: python3 -I styles/style-2/build.py work/v15ek/raw.mp4 styles/style-2/projects/set_penyapu.py work/v15ek/hf
REMOVE = [
    (0.00, 0.46),   # "aa" sebelum "sapu sampah"
    (2.78, 3.95),   # "okay" selepas "rumah"
    (5.93, 9.91),   # "okay" + "sekiranya terlekat, apa ni" (ambil yang kedua)
    (14.52, 15.13), # "aa" selepas "buang"
    (16.18, 16.61), # "aa/nah" sebelum "kita buat"
    (22.91, 23.40), # "aa" selepas "selepas guna"
]
SRC_END = 37.10       # hujung klip (~0.7 s selepas "kuning")
TAIL = 1.2
# --- overlay, masa ikut video SELEPAS dipotong
END = 26.06
CAPTION_Y = 655

CAPTIONS = [
    (1.01, [("Sapu", 0.00, ""), ("sampah", 0.30, "box")]),
    (2.10, [("ke", 0.78, ""), ("dalam", 1.26, ""), ("rumah,", 1.68, "")]),
    (3.39, [("menggunakan", 2.10, "")]),
    (4.03, [("penyapu", 3.39, "serif"), ("ni.", 3.85, "")]),
    (5.43, [("Sekiranya", 4.03, ""), ("terlekat", 4.83, "box")]),
    (6.24, [("rambut", 5.43, "serif"), ("ke,", 5.88, "")]),
    (7.79, [("benda-benda", 6.24, ""), ("yang", 6.94, ""), ("panjang", 7.39, "box")]),
    (8.59, [("ke,", 7.79, ""), ("kita", 7.91, ""), ("nak", 8.15, ""), ("buang,", 8.21, "")]),
    (9.83, [("ini", 8.59, ""), ("penyodok", 8.77, "box"), ("dia", 9.39, ""), ("ni,", 9.43, "")]),
    (10.76, [("kita", 9.83, ""), ("buat", 9.97, ""), ("macam", 10.15, ""), ("tu,", 10.46, "")]),
    (11.76, [("kita", 10.76, ""), ("tarik", 11.00, "serif"), ("saja.", 11.29, "")]),
    (13.01, [("Sangat", 11.76, ""), ("senang,", 12.44, "box")]),
    (14.35, [("sangat", 13.01, ""), ("memudahkan.", 13.38, "serif")]),
    (15.59, [("Selepas", 14.35, ""), ("guna,", 14.98, "")]),
    (16.33, [("kita", 15.59, ""), ("kepit", 15.88, "box")]),
    (17.47, [("macam", 16.33, ""), ("ni", 16.78, ""), ("saja.", 17.05, "")]),
    (17.97, [("Dah", 17.47, ""), ("ini,", 17.66, "")]),
    (19.29, [("kita", 17.97, ""), ("boleh", 18.26, ""), ("lipat.", 18.70, "serif")]),
    (20.66, [("Jadinya", 19.29, ""), ("menjimatkan", 19.62, "box")]),
    (21.23, [("ruang,", 20.66, "serif")]),
    (22.43, [("nampak", 21.23, ""), ("lebih", 21.59, ""), ("kemas.", 21.97, "box")]),
    (23.44, [("Berminat", 22.43, ""), ("dengan", 23.03, "")]),
    (24.34, [("set", 23.44, ""), ("penyapu", 23.67, "serif"), ("ni,", 24.08, "")]),
    (26.06, [("klik", 24.34, ""), ("beg kuning", 24.71, "serif")]),
]

HOOK = dict(start=0.15, end=2.6, text="review **set penyapu**", x=350, y=860)

CARDS = [
    dict(kind="icon", start=1.26, end=4.03, kicker="01 · SAPU", title="Sapu *dalam rumah*", icon="star"),
    dict(kind="check", start=4.03, end=11.76, kicker="02 · RAMBUT", title="Buang *rambut*",
         items=[("Rambut & benda panjang", 6.24), ("Tarik pada penyodok", 11.00)]),
    dict(kind="icon", start=11.76, end=14.35, kicker="03 · SENANG", title="Sangat *memudahkan*", icon="bolt"),
    dict(kind="check", start=14.35, end=19.29, kicker="04 · LIPAT", title="Boleh *lipat*",
         items=[("Kepit penyapu", 15.88), ("Lipat selepas guna", 18.70)]),
]
RAIL = dict(start=1.26, end=19.29, steps=[(1.26, "Sapu"), (4.03, "Rambut"), (11.76, "Senang"), (14.35, "Lipat")])
CTA = dict(start=19.29, button_at=23.86,  # mula awal: klip asal habis ~0.7 s selepas "kuning"; jimat ruang jadi baris terakhir CTA
           button="Tekan *beg kuning*",
           items=["Buang rambut senang", "Sangat memudahkan", "Boleh lipat", "Jimat ruang, lebih kemas"])
