# Pelekat tikus / perangkap tikus (Drive 1bsnwtcVPV-fZCMcflWjUK9bCKvgFKAaR)
# Cover: python3 -I tools/cover/make_cover.py <raw> 32.5 cover.png --style 2 --kicker "tanpa racun · getah kuat" --title "Pelekat tikus *murah*" --pills "Tanpa bahan kimia,Getah sangat kuat,Banyak pieces"
# Cover video ni: teks di TENGAH (owner minta) – salinan make_cover dengan .box/.card text-align:center + .row justify-content:center
REMOVE = [
    (1.34, 1.86),    # "aa"
    (7.48, 7.82),    # "aa"
    (9.04, 9.40),    # "aa"
    (12.70, 13.76),  # "aa, okey, aa"
    (16.24, 16.58),  # "aa"
    (19.02, 19.28),  # "okey"
    (21.30, 22.74),  # "dia pijak kat sini. aa" (ulangan – simpan yang lengkap)
    (25.90, 26.94),  # "okey. ha"
    (29.41, 29.61),  # "okay"
]
SRC_END = 35.4
TAIL = 0.7
END = 27.08
CAPTION_Y = 655

CAPTIONS = [
    (1.28, [("Perangkap", 0.00, ""), ("tikus,", 0.68, "serif")]),
    (2.42, [("cara", 1.28, ""), ("nak", 1.60, ""), ("guna", 1.82, "")]),
    (3.30, [("sangat", 2.42, ""), ("senang.", 2.74, "box")]),
    (4.26, [("Tanpa", 3.40, ""), ("menggunakan", 3.66, "")]),
    (5.20, [("bahan", 4.26, ""), ("kimia,", 4.48, "box")]),
    (6.60, [("tanpa", 5.22, ""), ("menggunakan", 5.44, ""), ("racun.", 5.86, "serif")]),
    (7.70, [("Kita", 6.68, ""), ("buka", 6.86, ""), ("saja,", 7.22, "")]),
    (8.95, [("getah", 7.78, "box"), ("dia", 8.02, ""), ("tu", 8.16, ""), ("sangat kuat.", 8.30, "")]),
    (9.40, [("Dia", 8.95, ""), ("melekat.", 9.02, "serif")]),
    (10.52, [("Nah,", 9.42, ""), ("kita", 9.68, ""), ("letak", 9.80, "")]),
    (11.62, [("di", 10.52, ""), ("tempat-tempat", 10.68, ""), ("yang", 11.16, ""), ("kita", 11.32, "")]),
    (13.10, [("jangka", 11.62, ""), ("laluan", 12.08, ""), ("tikus.", 12.44, "box")]),
    (13.92, [("Contohnya,", 13.26, "")]),
    (14.76, [("kat", 13.92, ""), ("belakang", 13.98, ""), ("rumah", 14.30, "serif"), ("ni", 14.60, "")]),
    (15.58, [("kita", 14.76, ""), ("letak.", 15.00, "")]),
    (16.32, [("Nanti", 15.58, ""), ("tikus", 15.76, "box")]),
    (17.12, [("dia", 16.32, ""), ("akan", 16.56, ""), ("datang.", 16.72, "")]),
    (17.74, [("Dia", 17.12, ""), ("pijak", 17.28, "box"), ("kat", 17.56, "")]),
    (19.00, [("bahagian", 17.74, ""), ("yang", 18.14, ""), ("bergetah", 18.28, "serif"), ("ni,", 18.78, "")]),
    (19.86, [("dia", 19.00, ""), ("akan", 19.16, ""), ("melekat.", 19.36, "box")]),
    (21.08, [("Tengok,", 19.86, ""), ("sekali", 20.06, ""), ("beli,", 20.42, "")]),
    (22.26, [("banyak", 21.08, ""), ("pieces", 21.14, "box"), ("dia", 21.58, ""), ("bagi.", 21.78, "")]),
    (23.48, [("Harga", 22.26, ""), ("pun", 22.66, ""), ("sangat", 22.76, ""), ("murah.", 23.04, "serif")]),
    (24.36, [("Berminat", 23.48, ""), ("dengan", 23.84, "")]),
    (25.54, [("pelekat", 24.36, ""), ("tikus", 24.70, "box"), ("ni,", 25.16, "")]),
    (25.96, [("dapatkan", 25.54, ""), ("di", 25.84, "")]),
    (27.08, [("beg kuning", 25.96, "serif")]),
]

HOOK = dict(start=0.15, end=3.30, text="review **pelekat tikus**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.30, end=6.68, kicker="SELAMAT", title="Tanpa *racun*",
         items=[("Tanpa bahan kimia", 4.48), ("Tanpa racun", 5.86)]),
    dict(kind="check", start=6.68, end=9.42, kicker="01 · GETAH", title="Sangat *kuat*",
         items=[("Buka saja", 7.22), ("Terus melekat", 9.02)]),
    dict(kind="check", start=9.42, end=19.86, kicker="02 · CARA GUNA", title="Letak di *laluan tikus*",
         items=[("Laluan tikus", 12.44), ("Belakang rumah", 14.30), ("Tikus pijak, melekat", 19.36)]),
    dict(kind="check", start=19.86, end=23.48, kicker="03 · BANYAK PIECES", title="Harga *murah*",
         items=[("Sekali beli, banyak pieces", 21.14), ("Harga sangat murah", 23.04)]),
]
RAIL = dict(start=6.68, end=23.48, steps=[(6.68, "Getah"), (9.42, "Cara guna"), (19.86, "Murah")])
CTA = dict(start=23.48, button_at=25.54, button="Tekan *beg kuning*",
           items=["Tanpa racun & bahan kimia", "Getah sangat kuat", "Letak di laluan tikus", "Banyak pieces, murah"])
