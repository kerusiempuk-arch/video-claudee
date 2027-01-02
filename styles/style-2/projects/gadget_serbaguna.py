# Gadget serba guna / multi-tool lipat (Drive 1EaIOKEQzVaaUYxlfpeikUqNtXvJh7sDz)
# Cover: make_cover.py t=14.9 --y 760 (kad di dada), pil "Allen key,Mata soket,Spanar laras"
REMOVE = [
    (0.00, 0.50),    # senyap sebelum perkataan pertama
    (3.36, 4.13),    # "okey, aa"
    (9.40, 9.97),    # "aa" melekat depan "mata"
    (12.90, 13.89),  # "okey, aa" melekat depan "letak"
    (19.98, 22.05),  # "okey" + "sangat ber-" (gagap, diulang)
]
SRC_END = 25.38      # video asal habis di sini
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 18.86
CAPTION_Y = 655
CAPTION_YS = [(0, 655), (1.14, 700), (2.90, 655), (9.97, 705), (12.72, 655)]  # kepala rendah: turun bawah dagu
BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08}  # saat 3.7–8.7 gelap, purata okey
CARD_TOP = 850       # produk di tangan paras pinggang (~1200-1700 px) – kad di dada supaya alat yang ditunjuk nampak

CAPTIONS = [
    (1.12, [("Gadget", 0.16, "box"), ("tools,", 0.74, "")]),
    (2.88, [("ataupun", 1.14, ""), ("alat", 1.74, ""), ("serba guna,", 2.05, "serif")]),
    (3.66, [("kat", 2.90, ""), ("sini", 3.08, "")]),
    (5.10, [("ada", 3.68, ""), ("skrudriver", 4.04, ""), ("bunga,", 4.50, "box")]),
    (6.20, [("untuk", 5.12, ""), ("Allen key,", 5.46, "box")]),
    (7.20, [("skrudriver", 6.22, ""), ("leper,", 6.88, "box")]),
    (8.78, [("mata", 7.22, ""), ("untuk", 7.52, ""), ("soket,", 7.83, "box")]),
    (9.95, [("spanar", 8.80, "box"), ("boleh", 9.10, ""), ("laras.", 9.42, "serif")]),
    (11.54, [("Letak", 9.97, ""), ("dalam", 10.32, ""), ("motor,", 10.66, "box")]),
    (12.70, [("ataupun", 11.56, ""), ("letak", 11.82, ""), ("dalam", 12.05, ""), ("beg,", 12.35, "box")]),
    (13.64, [("pergi", 12.72, ""), ("mana-mana,", 12.95, "")]),
    (14.78, [("ada", 13.66, ""), ("kecemasan,", 13.90, "box")]),
    (15.66, [("boleh", 14.80, ""), ("guna.", 15.10, "")]),
    (16.46, [("Sangat", 15.68, ""), ("bermanfaat.", 16.00, "serif")]),
    (17.46, [("Berminat,", 16.48, ""), ("dapatkan", 16.90, "")]),
    (18.86, [("di", 17.48, ""), ("beg kuning", 17.62, "serif")]),
]

HOOK = dict(start=0.15, end=3.66, text="review **gadget serba guna**", x=270, y=860)

CARDS = [
    dict(kind="check", start=3.68, end=7.20, kicker="01 · SKRUDRIVER", title="Bunga & *leper*",
         items=[("Skrudriver bunga", 4.50), ("Allen key", 5.46), ("Skrudriver leper", 6.88)]),
    dict(kind="check", start=7.22, end=9.95, kicker="02 · SPANAR", title="Boleh *laras*",
         items=[("Mata untuk soket", 7.83), ("Spanar boleh laras", 9.10)]),
    dict(kind="check", start=9.97, end=12.70, kicker="03 · SIMPAN", title="Motor & *beg*",
         items=[("Letak dalam motor", 10.66), ("Letak dalam beg", 12.20)]),
    dict(kind="icon", start=12.72, end=15.66, kicker="04 · KECEMASAN", title="Boleh *guna*", icon="shield"),
]
RAIL = dict(side="right", start=3.68, end=15.66,
            steps=[(3.68, "Skrudriver"), (7.22, "Spanar"), (9.97, "Simpan"), (12.72, "Kecemasan")])
CTA = dict(start=15.68, button_at=16.66, button="Tekan *beg kuning*",
           items=["Skrudriver & Allen key", "Soket & spanar laras", "Sangat bermanfaat"])
