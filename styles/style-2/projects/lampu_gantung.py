# Lampu gantung LED boleh cas (Drive 1rISgrjxh12OBfXULaB374bJr9r9Y6MEg)
REMOVE = [
    (10.14, 10.92),  # "okay?" selepas "wire kabel"
    (13.30, 17.60),  # "Mod pertama" pertama (diulang dalam gelap) + bunyi klik
    (30.45, 36.68),  # gelap gelita, perkataan tak jelas + "Nak" (gagap)
    (41.29, 41.60),  # "Okay,"
    (42.38, 42.98),  # "okay?"
]
SRC_END = 51.8
TAIL = 1.2

END = 30.84
CAPTION_Y = 655

CAPTIONS = [
    (1.17, [("Lampu", 0.08, ""), ("gantung.", 0.40, "serif")]),
    (2.76, [("Abang-abang", 1.17, ""), ("berniaga", 2.08, "box")]),
    (3.76, [("bazar,", 2.76, ""), ("abang-abang", 3.40, "")]),
    (4.66, [("pasar malam,", 3.76, "box")]),
    (5.92, [("sangat", 4.66, ""), ("sesuai", 4.96, "serif"), ("lampu", 5.29, ""), ("ni.", 5.58, "")]),
    (7.06, [("Tak", 5.92, ""), ("payah", 6.12, ""), ("nak", 6.45, ""), ("tarik", 6.73, "")]),
    (7.80, [("wire", 7.06, ""), ("kabel.", 7.25, "box")]),
    (9.54, [("Jika", 7.80, ""), ("kita", 8.00, ""), ("tekan", 8.25, "box"), ("kat sini", 8.57, "")]),
    (10.08, [("sahaja,", 9.02, ""), ("terus", 9.54, ""), ("hidup.", 9.81, "serif")]),
    (11.31, [("Kita", 10.08, ""), ("tengok", 10.40, ""), ("cahaya", 10.73, "box"), ("dia", 11.22, "")]),
    (12.07, [("dalam", 11.31, ""), ("gelap.", 11.62, "serif")]),
    (12.92, [("Tutup", 12.07, ""), ("semua", 12.39, ""), ("ni.", 12.65, "")]),
    (13.73, [("Mod", 12.92, ""), ("pertama,", 13.10, "box")]),
    (15.00, [("tengok,", 13.73, ""), ("sangat", 14.06, ""), ("terang.", 14.40, "serif")]),
    (15.94, [("Mod", 15.00, ""), ("kedua,", 15.16, "box"), ("dia", 15.52, "")]),
    (16.40, [("malap", 15.68, "serif"), ("sikit.", 15.94, "")]),
    (17.33, [("Mod", 16.40, ""), ("ketiga,", 16.61, "box"), ("dia", 17.20, "")]),
    (18.12, [("berkelip-kelip.", 17.33, "serif")]),
    (19.00, [("Nak", 18.12, ""), ("pasang,", 18.34, ""), ("cas,", 18.78, "box")]),
    (20.24, [("gantung", 19.00, ""), ("sahaja.", 19.51, "serif")]),
    (21.08, [("Habis", 20.24, ""), ("bateri,", 20.56, "box")]),
    (21.96, [("cas", 21.08, ""), ("kat sini.", 21.27, "")]),
    (22.54, [("Type C.", 21.96, "serif")]),
    (23.76, [("Dia", 22.54, ""), ("plastik,", 22.77, "box"), ("jatuh,", 23.27, "")]),
    (24.98, [("dia", 23.76, ""), ("tak", 23.98, ""), ("pecah.", 24.20, "serif")]),
    (26.67, [("Berbanding", 24.98, ""), ("model", 25.69, ""), ("yang", 26.02, ""), ("lama,", 26.22, "")]),
    (27.40, [("dia", 26.67, ""), ("kaca.", 26.89, "box")]),
    (28.81, [("Boleh", 27.40, ""), ("guna", 27.77, ""), ("banyak kali.", 28.06, "serif")]),
    (29.85, [("Berminat,", 28.81, ""), ("klik", 29.33, "")]),
    (30.84, [("beg kuning", 29.63, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **lampu gantung**", x=350, y=860)

CARDS = [
    dict(kind="check", start=1.17, end=5.92, kicker="01 · BERNIAGA", title="Sangat *sesuai*",
         items=[("Bazar", 2.76), ("Pasar malam", 3.76)]),
    dict(kind="icon", start=5.92, end=10.08, kicker="02 · TANPA WAYAR", title="Tak perlu *kabel*", icon="bolt"),
    dict(kind="check", start=10.08, end=18.12, kicker="03 · DALAM GELAP", title="3 *mod* cahaya",
         items=[("Sangat terang", 14.06), ("Malap sikit", 15.68), ("Berkelip-kelip", 17.33)]),
    dict(kind="check", start=18.12, end=22.54, kicker="04 · BATERI", title="Boleh *cas*",
         items=[("Pasang & gantung", 19.00), ("Cas Type C", 21.96)]),
    dict(kind="vs", start=22.54, end=27.40, kicker="05 · TAK PECAH", old="Kaca", new="Plastik", new_at=22.77),
]
RAIL = dict(start=1.17, end=27.40, steps=[(1.17, "Niaga"), (5.92, "Tanpa kabel"), (10.08, "3 Mod"), (18.12, "Cas"), (22.54, "Plastik")])
CTA = dict(start=27.40, button_at=28.81, button="Tekan *beg kuning*",
           items=["Tak perlu tarik kabel", "3 mod cahaya", "Cas Type C", "Plastik, tak pecah", "Guna banyak kali"])
