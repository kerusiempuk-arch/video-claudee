# Stevia drop (Drive 1kmq2bhi7J_SyJPdpXqxyVpFHZeIR_Q8R)
# Bina: python3 -I styles/style-2/build.py work/stevia_drop/raw.mp4 styles/style-2/projects/stevia_drop.py work/stevia_drop/hf

# --- potongan (masa ASAL)
REMOVE = [
    (5.78, 7.72),    # "okey, aa" + ambil gelas
    (12.95, 16.38),  # minum (senyap) + "hmm"
    (17.66, 17.95),  # "okey"
    (21.60, 22.15),  # "okey"
    (28.42, 31.70),  # "okey" + senyap
]
SRC_END = 37.40
TAIL = 1.2
AUDIO_END = 36.50    # selepas "beg kuning", sebelum "oh manis..."
VOICE_BOOST = [(7.84, 7.97, 8)]  # "a-" dalam "aku" perlahan

# --- overlay (masa SELEPAS dipotong)
END = 26.40
# chin turun masa 1.5-3.3; gelas dipegang bawah dagu masa goncang (7.0-10.6) -> caption bawah gelas
CAPTION_YS = [(0, 655), (1.25, 740), (3.30, 655), (7.00, 900), (10.64, 655)]

CAPTIONS = [
    (1.25, [("Stevia", 0.36, ""), ("drop,", 0.79, "serif")]),
    (2.30, [("cara", 1.27, ""), ("nak", 1.52, ""), ("guna", 1.72, "box")]),
    (3.30, [("kita", 2.33, ""), ("titis", 2.60, "box"), ("sahaja", 2.95, "")]),
    (4.60, [("dalam", 3.33, ""), ("air", 3.72, "box"), ("yang", 4.14, ""), ("kita", 4.38, "")]),
    (5.90, [("letak", 4.60, ""), ("dalam", 4.72, ""), ("cawan", 4.90, ""), ("macam ni,", 5.35, "")]),
    (7.00, [("aku", 5.92, ""), ("cuba", 6.10, ""), ("minum,", 6.45, "serif")]),
    (7.62, [("sebelum", 7.04, ""), ("tu", 7.28, ""), ("kita", 7.40, "")]),
    (8.50, [("goncang-goncang", 7.64, "box"), ("dulu", 8.12, "")]),
    (9.76, [("supaya", 8.52, ""), ("dia", 9.02, ""), ("sebati", 9.15, "serif")]),
    (10.64, [("dengan", 9.80, ""), ("air.", 10.20, "")]),
    (11.90, [("Memang", 10.68, ""), ("sangat", 11.00, ""), ("manis.", 11.35, "box")]),
    (12.58, [("Mana", 11.95, ""), ("yang", 12.28, "")]),
    (13.48, [("nak", 12.60, ""), ("jaga", 12.85, ""), ("badan,", 13.12, "")]),
    (14.33, [("nak", 13.50, ""), ("diet", 13.68, "box"), ("tu,", 14.00, "")]),
    (15.50, [("sangat", 14.37, ""), ("sesuai.", 14.90, "serif")]),
    (17.05, [("Satu", 15.58, ""), ("botol", 16.12, "box"), ("ni,", 16.60, "")]),
    (18.60, [("kita", 17.15, ""), ("boleh", 17.38, ""), ("guna", 17.70, ""), ("sampai", 18.05, "")]),
    (19.95, [("300", 18.66, "box"), ("gelas", 19.38, "")]),
    (20.95, [("lebih", 20.00, ""), ("kurang.", 20.45, "")]),
    (22.42, [("Ada", 21.04, ""), ("pelbagai", 21.25, ""), ("perisa.", 21.78, "box")]),
    (23.90, [("Harga", 22.50, ""), ("memang", 22.78, ""), ("sangat", 23.08, ""), ("murah.", 23.40, "box")]),
    (24.92, [("Berminat?", 23.95, ""), ("Dapatkan", 24.40, ""), ("di", 24.80, "")]),
    (26.40, [("beg kuning", 24.95, "serif")]),
]

HOOK = dict(start=0.15, end=2.30, text="review **stevia drop**", x=350, y=860)

CARDS = [
    dict(kind="check", start=2.30, end=6.95, kicker="01 · CARA GUNA", title="Kita *titis sahaja*",
         items=[("Titis sahaja", 2.60), ("Dalam air", 3.72)]),
    dict(kind="check", start=6.95, end=10.58, kicker="02 · GONCANG", title="Goncang *dulu*",
         items=[("Goncang-goncang dulu", 7.64), ("Sebati dengan air", 9.15)]),
    dict(kind="icon", start=10.58, end=12.15, kicker="03 · RASA", title="Sangat *manis*", icon="star"),
    dict(kind="check", start=12.15, end=15.50, kicker="04 · SESUAI", title="Sangat *sesuai*",
         items=[("Nak jaga badan", 12.85), ("Nak diet", 13.68)]),
    dict(kind="check", start=15.50, end=20.92, kicker="05 · SATU BOTOL", title="Sampai *300 gelas*",
         items=[("Satu botol", 16.12), ("300 gelas lebih kurang", 18.66)]),
    dict(kind="icon", start=20.92, end=22.42, kicker="06 · PILIHAN", title="Pelbagai *perisa*", icon="heart"),
]
RAIL = dict(side="right", start=2.30, end=22.42, steps=[(2.30, "Cara guna"), (6.95, "Goncang"), (10.58, "Manis"),
            (12.15, "Sesuai"), (15.50, "300 gelas"), (20.92, "Perisa")])
CTA = dict(start=22.42, button_at=23.95, button="Tekan *beg kuning*",
           items=["Titis sahaja", "Sangat manis", "Pelbagai perisa", "Harga sangat murah"])
# Cover: tools/cover/make_cover.py raw.mp4 35.2 --style 2 --kicker "titis · manis" --title "Stevia *drop*" --pills "Titis sahaja,Sangat manis,Pelbagai perisa" --y 1350
