# Stand beroda peti sejuk / mesin basuh, boleh laras (Drive 14ec4oVvLsucmD8-9w3e7qOQPIIuALsP2) — produk sama: styles/style-3/projects/stand_peti.py
# Cover: python3 -I tools/cover/make_cover.py <raw> 34.6 cover.png --style 2 --kicker "peti sejuk · mesin basuh" --title "Stand *beroda*" --pills "Boleh laras,Senang cuci" --y 1020
REMOVE = [
    (0.00, 1.40),    # bunyi letak stand sebelum "Nah ni"
    (6.74, 7.18),    # "okey" selepas "mesin basuh"
    (15.57, 16.80),  # "okey, nah"
    (29.70, 33.24),  # "berminat dengan stand" pertama – diulang
]
SRC_END = 37.52
TAIL = 1.2
VOICE_BOOST = [(36.61, 36.90, 10)]  # "-ning" pada "beg kuning" terlalu perlahan

# --- overlay, masa ikut video SELEPAS dipotong
END = 30.07
CAPTION_Y = 655   # jangan lebih: 690 bertindih senarai CTA

CAPTIONS = [
    (0.78, [("Nah", 0.05, ""), ("ni,", 0.26, "")]),
    (2.55, [("stand", 0.78, "box"), ("untuk", 1.04, ""), ("peti sejuk.", 1.48, "serif")]),
    (4.05, [("Boleh", 2.55, ""), ("juga", 2.92, ""), ("kita", 3.17, ""), ("gunakan", 3.42, "")]),
    (5.34, [("untuk", 4.05, ""), ("mesin basuh.", 4.30, "serif")]),
    (7.20, [("Nah ni,", 5.34, ""), ("dia", 5.70, ""), ("beroda", 5.97, "box"), ("bawahnya,", 6.46, "")]),
    (8.91, [("jadinya", 7.20, ""), ("bila", 7.75, ""), ("letak", 8.02, ""), ("benda ni", 8.40, "")]),
    (9.65, [("kat", 8.91, ""), ("bawah,", 9.25, "")]),
    (10.78, [("kita", 9.65, ""), ("nak", 9.85, ""), ("cuci", 10.03, "box"), ("bahagian", 10.29, "")]),
    (12.05, [("bawah", 10.78, ""), ("peti sejuk,", 11.09, "serif")]),
    (13.50, [("bahagian", 12.05, ""), ("belakang,", 12.37, ""), ("senang.", 12.90, "box")]),
    (14.72, [("Dia", 13.50, ""), ("sangat", 13.86, ""), ("kuat.", 14.31, "serif")]),
    (16.05, [("Ni", 14.72, ""), ("boleh", 14.95, ""), ("laras,", 15.46, "box")]),
    (17.90, [("nak", 16.05, ""), ("besar,", 16.37, ""), ("nak", 17.05, ""), ("kecil,", 17.45, "")]),
    (18.85, [("ikut", 17.90, ""), ("kesesuaian", 18.15, "")]),
    (19.72, [("saiz", 18.85, "box"), ("barang", 19.10, ""), ("yang", 19.50, "")]),
    (20.75, [("kita", 19.72, ""), ("nak", 20.02, ""), ("letak.", 20.25, "")]),
    (22.10, [("Dan yang", 20.79, ""), ("spesial", 21.18, "serif"), ("lagi,", 21.75, "")]),
    (23.69, [("dia", 22.10, ""), ("ada", 22.50, ""), ("bacaan air", 22.78, "box")]),
    (24.95, [("dia", 23.69, ""), ("untuk", 23.90, ""), ("balancing,", 24.15, "serif")]),
    (25.79, [("ada", 24.95, ""), ("span.", 25.45, "box")]),
    (26.45, [("Berminat", 25.79, ""), ("dengan", 26.23, "")]),
    (27.95, [("adjustable", 26.45, ""), ("stand", 27.15, "box"), ("ni,", 27.65, "")]),
    (30.07, [("dapatkan", 27.95, ""), ("di", 28.40, ""), ("beg kuning", 28.52, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **stand peti sejuk**", x=350, y=860)

CARDS = [
    dict(kind="check", start=0.78, end=5.34, kicker="01 · SESUAI", title="Dua *kegunaan*",
         items=[("Peti sejuk", 1.48), ("Mesin basuh", 4.30)]),
    dict(kind="check", start=5.34, end=13.50, kicker="02 · BERODA", title="Senang *cuci*",
         items=[("Beroda bawahnya", 5.97), ("Bahagian bawah", 10.78), ("Bahagian belakang", 12.37)]),
    dict(kind="check", start=13.50, end=20.75, kicker="03 · LARAS", title="Boleh *laras*",
         items=[("Sangat kuat", 14.31), ("Nak besar", 16.37), ("Nak kecil", 17.45)]),
    dict(kind="check", start=20.75, end=25.79, kicker="04 · SPESIAL", title="Ada *bacaan air*",
         items=[("Bacaan air", 22.78), ("Untuk balancing", 24.15), ("Ada span", 25.20)]),
]
RAIL = dict(start=0.78, end=25.79, steps=[(0.78, "Sesuai"), (5.34, "Beroda"), (13.50, "Boleh laras"), (20.75, "Bacaan air")])
CTA = dict(start=25.79, button_at=27.87, button="Tekan *beg kuning*",
           items=["Peti sejuk & mesin basuh", "Beroda, senang cuci", "Boleh laras, sangat kuat", "Bacaan air untuk balancing"])
