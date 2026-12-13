# Perangkap Cicak (Drive 16HFryLxAk5tTtMD59F8visDOjZkZ3Qqd)
# Bina: python3 -I styles/style-2/build.py work/v16HF/raw.mp4 styles/style-2/projects/perangkap_cicak.py work/v16HF/hf
# Cover: python3 -I tools/cover/make_cover.py <raw> 3.2 cover.png --style 2 --kicker "cicak · lipas · serangga" --title "Perangkap cicak *murah*" --pills "Getah sangat kuat,Senang guna,Sepuluh pek" --y 1350  (pek kipas di tengah → kad ke bawah)

REMOVE = [
    (0.00, 0.49),    # "Aa," pembuka
    (1.45, 2.16),    # "perangkap" pertama (ulang) – simpan "perangkap cicak"
    (8.40, 9.70),    # "nak guna," pertama – simpan "cara nak guna"
    (11.45, 11.94),  # "Aa,"
    (13.00, 13.62),  # "aa"
    (5.76, 6.05),    # "ke" (owner: sebutan k buang) – simpan "boleh, dia melekat"
    (6.76, 7.03),    # "Aa" sebelum "ini umpan dia"
    (26.30, 28.60),  # "Dengan harga, harga" – ulang, simpan "Harga pun sangat murah"
]
SRC_END = 38.36
TAIL = 1.2
AUDIO_END = 37.32   # selepas "kuning" penuh, sebelum "ni"

END = 30.48
CAPTION_Y = 655       # muka rendah dalam frame – 545 tutup mulut

CAPTIONS = [
    (0.99, [("Tengok", 0.04, ""), ("banyak", 0.50, "")]),
    (2.40, [("perangkap", 0.99, ""), ("cicak,", 1.75, "serif")]),
    (3.75, [("ataupun", 2.40, ""), ("lipas", 3.18, "box"), ("pun,", 3.48, "")]),
    (4.64, [("kita", 3.75, ""), ("boleh,", 4.13, "")]),
    (5.36, [("dia", 4.64, ""), ("melekat.", 4.87, "serif")]),
    (6.36, [("Ini", 5.36, ""), ("umpan", 5.52, "box"), ("dia,", 5.93, "")]),
    (7.18, [("cara", 6.36, ""), ("nak", 6.76, ""), ("guna", 6.96, "")]),
    (8.11, [("sangat", 7.18, ""), ("senang.", 7.63, "serif")]),
    (9.15, [("Kita", 8.11, ""), ("buka", 8.34, ""), ("saja", 8.61, ""), ("ini.", 8.79, "")]),
    (9.97, [("Ini", 9.15, ""), ("seal", 9.40, "box"), ("dia,", 9.66, "")]),
    (10.76, [("kita", 9.97, ""), ("buka", 10.24, ""), ("seal", 10.51, "")]),
    (11.29, [("dan", 10.76, ""), ("kita", 10.95, "")]),
    (12.17, [("letak", 11.29, ""), ("umpan", 11.59, "serif"), ("ini.", 11.85, "")]),
    (13.16, [("Nanti", 12.17, ""), ("cicak", 12.67, "box")]),
    (13.95, [("ataupun", 13.16, ""), ("lipas,", 13.66, "box")]),
    (15.69, [("atau", 13.95, ""), ("apa-apa", 14.28, ""), ("serangga,", 14.84, "serif")]),
    (16.69, [("dia", 15.69, ""), ("akan", 15.88, ""), ("datang", 16.23, ""), ("kat", 16.51, "")]),
    (17.51, [("sini,", 16.69, ""), ("dia", 17.01, ""), ("terus", 17.19, "")]),
    (18.09, [("melekat.", 17.51, "box")]),
    (19.33, [("Sangat", 18.09, ""), ("berkesan.", 18.50, "serif")]),
    (20.04, [("Getah", 19.33, "box"), ("dia,", 19.83, "")]),
    (21.08, [("sangat", 20.04, ""), ("kuat.", 20.48, "")]),
    (22.67, [("Harga", 21.08, ""), ("pun", 21.40, ""), ("sangat", 21.73, ""), ("murah.", 22.20, "serif")]),
    (23.66, [("Tengok", 22.67, ""), ("dengan", 23.17, ""), ("banyak", 23.32, "")]),
    (24.42, [("macam", 23.66, ""), ("ini,", 23.96, "")]),
    (25.17, [("sepuluh pek.", 24.42, "box")]),
    (26.59, [("Memang", 25.17, ""), ("sangat", 25.67, ""), ("berbaloi.", 25.90, "serif")]),
    (27.58, [("Berminat", 26.63, ""), ("dengan", 27.15, "")]),
    (28.97, [("perangkap", 27.58, ""), ("cicak", 28.27, "box"), ("ni,", 28.58, "")]),
    (30.48, [("klik", 28.97, ""), ("beg kuning", 29.19, "serif")]),
]

HOOK = dict(start=0.15, end=2.40, text="review **perangkap cicak**", x=350, y=1330)  # pek dipegang paras dada → hook bawah kipas pek

CARDS = [
    dict(kind="check", start=2.40, end=5.36, kicker="01 · TANGKAP", title="Cicak & *lipas*",
         items=[("Cicak", 2.60), ("Lipas", 3.18), ("Terus melekat", 4.87)]),
    dict(kind="check", start=5.36, end=12.17, kicker="02 · CARA GUNA", title="Sangat *senang*",
         items=[("Sangat senang", 7.63), ("Buka seal", 10.24), ("Letak umpan", 11.59)]),
    dict(kind="check", start=12.17, end=18.09, kicker="03 · MELEKAT", title="Semua *serangga*",
         items=[("Cicak", 12.67), ("Lipas", 13.66), ("Apa-apa serangga", 14.84)]),
    dict(kind="check", start=18.09, end=21.08, kicker="04 · GETAH", title="Sangat *kuat*",
         items=[("Sangat berkesan", 18.50), ("Getah sangat kuat", 20.48)]),
    dict(kind="check", start=21.08, end=26.63, kicker="05 · MURAH", title="Sangat *berbaloi*",
         items=[("Harga sangat murah", 22.20), ("Sepuluh pek", 24.42), ("Memang berbaloi", 25.90)]),
]
RAIL = dict(start=2.40, end=26.63, steps=[(2.40, "Tangkap"), (5.36, "Cara guna"), (12.17, "Melekat"),
                                          (18.09, "Getah"), (21.08, "Murah")])
CTA = dict(start=26.63, button_at=28.27, button="Tekan *beg kuning*",
           items=["Cicak & lipas melekat", "Senang guna", "Getah sangat kuat", "Sepuluh pek, murah"])
