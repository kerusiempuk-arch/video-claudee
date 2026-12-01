# Lampu gantung LED boleh cas (Drive 1rISgrjxh12OBfXULaB374bJr9r9Y6MEg)
# Cover: make_cover.py raw.mp4 3.5 cover.png --style 2 --kicker "LAMPU · BOLEH CAS" --title "Lampu *gantung*" --pills "3 mod cahaya,Cas Type C,Tak pecah" --y 1250
REMOVE = [
    (10.14, 10.92),  # "okay?" selepas "wire kabel"
    (13.30, 17.60),  # "Mod pertama" pertama (diulang dalam gelap) + bunyi klik
    (19.66, 23.50),  # "Tutup semua ni" + tutup suis (owner: buang)
    (30.45, 36.68),  # gelap gelita, perkataan tak jelas + "Nak" (gagap)
    (41.29, 41.60),  # "Okay,"
    (42.38, 42.98),  # "okay?"
]
SRC_END = 51.8
TAIL = 1.2

END = 29.96
CAPTION_Y = 655

CAPTIONS = [
    (1.17, [("Lampu", 0.08, ""), ("gantung.", 0.40, "serif")]),
    (2.76, [("Abang-abang", 1.17, ""), ("berniaga", 2.08, "box")]),
    (3.76, [("burger,", 2.76, ""), ("abang-abang", 3.40, "")]),
    (4.66, [("pasar malam,", 3.76, "box")]),
    (5.92, [("sangat", 4.66, ""), ("sesuai", 4.96, "serif"), ("lampu", 5.29, ""), ("ni.", 5.58, "")]),
    (7.06, [("Tak", 5.92, ""), ("payah", 6.12, ""), ("nak", 6.45, ""), ("tarik", 6.73, "")]),
    (7.80, [("wire", 7.06, ""), ("kabel.", 7.25, "box")]),
    (9.54, [("Jika", 7.80, ""), ("kita", 8.00, ""), ("tekan", 8.25, "box"), ("kat sini", 8.57, "")]),
    (10.08, [("sahaja,", 9.02, ""), ("terus", 9.54, ""), ("hidup.", 9.81, "serif")]),
    (11.31, [("Kita", 10.08, ""), ("tengok", 10.40, ""), ("cahaya", 10.73, "box"), ("dia", 11.22, "")]),
    (12.08, [("dalam", 11.31, ""), ("gelap.", 11.62, "serif")]),
    (12.89, [("Mod", 12.08, ""), ("pertama,", 12.26, "box")]),
    (14.16, [("tengok,", 12.89, ""), ("sangat", 13.22, ""), ("terang.", 13.56, "serif")]),
    (15.10, [("Mod", 14.16, ""), ("kedua,", 14.32, "box"), ("dia", 14.68, "")]),
    (15.56, [("malap", 14.84, "serif"), ("sikit.", 15.10, "")]),
    (16.49, [("Mod", 15.56, ""), ("ketiga,", 15.77, "box"), ("dia", 16.36, "")]),
    (17.28, [("berkelip-kelip.", 16.49, "serif")]),
    (18.16, [("Nak", 17.28, ""), ("pasang,", 17.50, ""), ("cas,", 17.94, "box")]),
    (19.40, [("gantung", 18.16, ""), ("sahaja.", 18.67, "serif")]),
    (20.24, [("Habis", 19.40, ""), ("bateri,", 19.72, "box")]),
    (21.12, [("cas", 20.24, ""), ("kat sini.", 20.43, "")]),
    (21.70, [("Type C.", 21.12, "serif")]),
    (22.92, [("Dia", 21.70, ""), ("plastik,", 21.93, "box"), ("jatuh,", 22.43, "")]),
    (24.14, [("dia", 22.92, ""), ("tak", 23.14, ""), ("pecah.", 23.36, "serif")]),
    (25.83, [("Berbanding", 24.14, ""), ("model", 24.85, ""), ("yang", 25.18, ""), ("lama,", 25.38, "")]),
    (26.56, [("dia", 25.83, ""), ("kaca.", 26.05, "box")]),
    (27.97, [("Boleh", 26.56, ""), ("guna", 26.93, ""), ("banyak kali.", 27.22, "serif")]),
    (29.01, [("Berminat,", 27.97, ""), ("klik", 28.49, "")]),
    (30.00, [("beg kuning", 28.79, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **lampu gantung**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.17, end=5.92, kicker="01 · BERNIAGA", title="Sangat *sesuai*",
         items=[("Burger", 2.76), ("Pasar malam", 3.76)]),
    dict(kind="icon", start=5.92, end=10.08, kicker="02 · TANPA WAYAR", title="Tak perlu *kabel*", icon="bolt"),
    dict(kind="check", start=10.08, end=17.28, kicker="03 · DALAM GELAP", title="3 *mod* cahaya",
         items=[("Sangat terang", 13.22), ("Malap sikit", 14.84), ("Berkelip-kelip", 16.49)]),
    dict(kind="check", start=17.28, end=21.70, kicker="04 · BATERI", title="Boleh *cas*",
         items=[("Pasang & gantung", 18.16), ("Cas Type C", 21.12)]),
    dict(kind="vs", start=21.70, end=26.56, kicker="05 · TAK PECAH", old="Kaca", new="Plastik", new_at=21.93),
]
RAIL = dict(start=1.17, end=26.56, steps=[(1.17, "Niaga"), (5.92, "Tanpa kabel"), (10.08, "3 Mod"), (17.28, "Cas"), (21.70, "Plastik")])
CTA = dict(start=26.56, button_at=27.97, button="Tekan *beg kuning*",
           items=["Tak perlu tarik kabel", "3 mod cahaya", "Cas Type C", "Plastik, tak pecah", "Guna banyak kali"])
