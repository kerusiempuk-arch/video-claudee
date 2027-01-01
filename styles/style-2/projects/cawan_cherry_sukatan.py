# Cawan berpenutup CHERRY, ada sukatan (Drive 1CoXqKaOv3Mu2qjXOTRVEK5GZ5GCw0-58) – video lain utk produk sama: cawan_berpenutup.py
# Bina: python3 -I styles/style-2/build.py <raw.mp4> styles/style-2/projects/cawan_cherry_sukatan.py <work_dir>
# Cover: make_cover.py raw 27.3 --style 2 --y 1400 --bright 0.13 (2 pil)
REMOVE = [
    (0.0, 0.82),      # bunyi klik + senyap depan "cawan"
    (2.66, 3.08),     # "aa" selepas "sekali"
    (5.40, 6.37),     # "okay" + "aa" depan "untuk"
    (11.15, 12.25),   # "okay" + "aa" depan "terbalik"
    (13.82, 14.17),   # "aa" depan "ni penting"
    (16.10, 16.61),   # "okey" depan "dalam"
    (19.10, 19.71),   # "aa" depan "siap"
    (22.78, 23.57),   # "okey" depan "berminat"
]
SRC_END = 28.40
TAIL = 1.2
END = 21.98
# Demo tangan sahaja, cawan di tengah frame: caption di bawah cawan (ikut cawan_berpenutup.py)
CAPTION_Y = 1325
CAPTION_Y_CTA = "below"

CAPTIONS = [  # (tamat_kumpulan, [(perkataan, mula, gaya)])
    (2.08, [("Cawan", 0.08, "serif"), ("ada", 0.42, ""), ("penutup", 0.64, "box"), ("sekali", 1.38, "")]),
    (3.33, [("tengok", 2.08, ""), ("design", 2.5, "serif"), ("dia", 2.91, "")]),
    (4.14, [("sangat", 3.33, ""), ("menarik", 3.66, "serif")]),
    (5.57, [("Untuk", 4.14, ""), ("air", 4.55, ""), ("panas", 4.83, "box")]),
    (6.74, [("boleh", 5.57, ""), ("tahan", 5.94, ""), ("lama", 6.28, "serif")]),
    (7.88, [("Air", 6.74, ""), ("sejuk", 6.94, "box"), ("pun", 7.28, ""), ("sama", 7.5, "")]),
    (9.03, [("boleh", 7.88, ""), ("tahan", 8.29, ""), ("lama", 8.58, "serif")]),
    (9.75, [("Terbalik", 9.03, ""), ("dia", 9.48, "")]),
    (10.35, [("tak", 9.75, ""), ("tumpah", 9.91, "box")]),
    (10.9, [("Ni", 10.35, ""), ("penting", 10.5, "serif")]),
    (11.64, [("ada", 10.9, ""), ("penutup", 11.08, "box")]),
    (12.38, [("dia", 11.64, ""), ("macam", 11.78, ""), ("ni", 12.11, "")]),
    (13.05, [("Dalam", 12.38, ""), ("dia", 12.73, "")]),
    (14.1, [("stainless", 13.05, "serif"), ("steel", 13.69, "serif")]),
    (14.85, [("tak", 14.1, ""), ("berkarat", 14.28, "box")]),
    (16.31, [("Siap", 14.85, ""), ("ada", 15.2, ""), ("sukatan", 15.48, "box"), ("lagi", 15.97, "")]),
    (17.15, [("itu", 16.31, ""), ("bacaan", 16.51, "serif"), ("dia", 17.02, "")]),
    (17.93, [("kat", 17.15, ""), ("dalam", 17.36, ""), ("tu", 17.75, "")]),
    (19.08, [("Berminat", 17.93, ""), ("dengan", 18.52, "")]),
    (20.64, [("cawan", 19.08, ""), ("berpenutup", 19.56, ""), ("ni", 20.23, "")]),
    (21.98, [("klik", 20.64, ""), ("beg", 20.87, "box"), ("kuning", 21.12, "box")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **cawan CHERRY**", x=300, y=1225)
CARDS = [
    dict(kind="check", start=0.3, end=4.08, kicker="01 · DESIGN", title="Sangat *menarik*",
         items=[("Ada penutup sekali", 0.7), ("Design menarik", 3.66)]),
    dict(kind="check", start=4.14, end=8.95, kicker="02 · PANAS SEJUK", title="Boleh *tahan lama*",
         items=[("Air panas", 4.83), ("Air sejuk", 6.94)]),
    dict(kind="check", start=9.01, end=12.30, kicker="03 · PENUTUP", title="Tak *tumpah*",
         items=[("Terbalik tak tumpah", 9.91), ("Ada penutup", 11.08)]),
    dict(kind="check", start=12.36, end=14.79, kicker="04 · MATERIAL", title="Stainless *steel*",
         items=[("Dalam stainless steel", 13.05), ("Tak berkarat", 14.1)]),
    dict(kind="check", start=14.85, end=17.85, kicker="05 · SUKATAN", title="Siap ada *bacaan*",
         items=[("Ada sukatan", 15.48), ("Bacaan kat dalam", 16.51)]),
]
RAIL = dict(start=0.3, end=17.89, steps=[
    (0.3, "Design"), (4.14, "Panas sejuk"), (9.01, "Penutup"), (12.36, "Material"), (14.85, "Sukatan")])
CTA = dict(start=17.91, button_at=19.1, button="Tekan *beg kuning*",
           items=["Panas & sejuk tahan lama", "Stainless steel", "Siap ada sukatan"])
