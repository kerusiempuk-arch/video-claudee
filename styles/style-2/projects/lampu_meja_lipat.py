# Lampu meja lipat (Drive 1_WJgMpJ_3vNpibQ1kqtoZ2FtL5vgx0x6) — Style 2
REMOVE = [
    (0.0, 0.43),      # senyap di mula
    (8.36, 9.83),     # "okey" + "nak" pertama (ulangan: "nak… nak tunduk")
    (17.05, 18.47),   # "okey, ah"
    (30.81, 31.42),   # "okey" sebelum "untuk nak belajar"
]
SRC_END = 39.34
TAIL = 1.2
END = 32.81
CAPTION_Y = 655
CAPTION_YS = [(0, 760), (1.56, 655), (9.45, 720), (14.76, 592), (25.62, 655)]  # ikut dagu; masa lampu menyala caption atas lampu
CAPTIONS = [
    (1.50, [("Aku", 0.17, ""), ("dapat", 0.36, ""), ("benda", 0.73, ""), ("ni,", 1.15, "")]),
    (2.78, [("aku", 1.56, ""), ("nak", 1.75, ""), ("bagi", 1.97, ""), ("ke", 2.19, ""), ("anak", 2.31, "box"), ("aku", 2.56, "")]),
    (4.13, [("untuk", 2.80, ""), ("dia", 3.13, ""), ("nak", 3.33, ""), ("belajar", 3.53, "serif")]),
    (5.12, [("waktu", 4.14, ""), ("malam,", 4.61, "box")]),
    (6.10, [("sangat", 5.14, ""), ("sesuai.", 5.57, "serif")]),
    (7.90, [("Lampu", 6.19, ""), ("meja", 6.50, ""), ("boleh", 6.85, ""), ("lipat.", 7.20, "box")]),
    (9.35, [("Nak", 7.96, ""), ("tunduk,", 8.24, "serif"), ("nak", 8.65, ""), ("dongak.", 8.84, "serif")]),
    (11.00, [("Ini", 9.45, ""), ("batang", 9.62, ""), ("dia", 10.06, ""), ("pun", 10.32, ""), ("sama.", 10.58, "")]),
    (12.36, [("Kalau", 11.07, ""), ("nak", 11.49, ""), ("simpan,", 11.74, "box")]),
    (13.50, [("kita", 12.40, ""), ("lipat", 12.80, "serif"), ("sahaja", 13.10, "")]),
    (14.60, [("dan", 13.63, ""), ("kita", 13.89, ""), ("simpan.", 14.16, "serif")]),
    (16.60, [("Kita", 14.76, ""), ("tengok", 15.14, ""), ("cahaya", 15.75, "box"), ("dia.", 16.18, "")]),
    (17.95, [("Ini", 16.70, ""), ("sentuh", 16.95, "serif"), ("saja.", 17.42, "")]),
    (19.86, [("Sentuh,", 18.02, ""), ("cahaya", 18.58, ""), ("warna", 18.95, ""), ("putih.", 19.36, "box")]),
    (21.85, [("Sentuh", 19.93, ""), ("lagi,", 20.35, ""), ("warna", 21.12, ""), ("kuning.", 21.42, "box")]),
    (23.85, [("Sentuh", 21.96, ""), ("lagi,", 22.40, ""), ("kuning", 22.88, "box"), ("campur", 23.16, ""), ("putih.", 23.48, "box")]),
    (25.52, [("Sentuh", 23.95, ""), ("lagi,", 24.31, ""), ("dia", 24.83, ""), ("padam.", 25.05, "serif")]),
    (26.66, [("Untuk", 25.64, ""), ("nak", 25.90, ""), ("belajar,", 26.08, "box")]),
    (27.62, [("untuk", 26.72, ""), ("nak", 27.05, ""), ("letak", 27.25, "")]),
    (29.30, [("buat", 27.66, ""), ("tidur,", 27.96, "box"), ("sangat", 28.31, ""), ("sesuai.", 28.75, "serif")]),
    (30.44, [("Berminat", 29.38, ""), ("dengan", 30.11, "")]),
    (31.66, [("lampu", 30.48, ""), ("lipat", 30.88, ""), ("ni,", 31.30, "")]),
    (32.81, [("dapatkan", 31.68, ""), ("di", 31.95, ""), ("beg", 32.08, "box"), ("kuning.", 32.30, "box")]),
]
HOOK = dict(start=0.15, end=2.75, text="review **lampu meja lipat**", x=44, y=330)
CARDS = [
    dict(kind="check", start=2.80, end=6.19, kicker="01 · BELAJAR", title="Untuk *belajar*",
         items=[("Bagi anak belajar", 3.53), ("Waktu malam", 4.61), ("Sangat sesuai", 5.57)]),
    dict(kind="check", start=6.19, end=9.45, kicker="02 · LARAS", title="Boleh *lipat*",
         items=[("Boleh lipat", 7.20), ("Nak tunduk", 8.24), ("Nak dongak", 8.84)]),
    dict(kind="check", start=9.45, end=14.76, kicker="03 · SIMPAN", title="Lipat & *simpan*",
         items=[("Batang pun sama", 10.58), ("Lipat sahaja", 12.80), ("Terus simpan", 14.16)]),
    dict(kind="icon", start=14.76, end=18.02, kicker="04 · SENTUH", title="Sentuh *sahaja*", icon="bolt"),
    dict(kind="check", start=18.02, end=23.95, kicker="05 · CAHAYA", title="Pilihan *cahaya*",
         items=[("Warna putih", 19.36), ("Warna kuning", 21.42), ("Kuning campur putih", 23.16)]),
    dict(kind="icon", start=23.95, end=25.62, kicker="SENTUH LAGI", title="Dia *padam*", icon="bolt"),
    dict(kind="check", start=25.62, end=29.36, kicker="06 · SESUAI", title="Sangat *sesuai*",
         items=[("Nak belajar", 26.08), ("Buat tidur", 27.96)]),
]
RAIL = dict(start=2.80, end=29.36, steps=[(2.80, "Belajar"), (6.19, "Lipat"), (9.45, "Simpan"), (14.76, "Sentuh"), (18.02, "Cahaya"), (25.62, "Sesuai")])
CTA = dict(start=29.36, button_at=30.60, button="Tekan *beg kuning*",
           items=["Boleh lipat", "Sentuh sahaja", "Putih, kuning, campur"])
# COVER: t=38.2, --y 560, 2 pil, --kicker "putih · kuning · campur" --title "Lampu meja *lipat*" --pills "Boleh lipat,Sentuh sahaja"
