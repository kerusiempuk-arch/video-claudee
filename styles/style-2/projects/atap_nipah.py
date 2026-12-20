# Atap nipah hiasan (Drive 1N-qUPN7O8mQuCPslohkloS0qJUxR5rlA) — Style 2. Produk sama pernah diedit: styles/style-3/projects/atapnipah.py
# Bina: python3 -I styles/style-2/build.py work/new1/raw.mp4 styles/style-2/projects/atap_nipah.py work/new1/hf

REMOVE = [
    (4.25, 4.60),    # "okay"
    (13.62, 14.12),  # "okay"
]
SRC_END = 22.4
TAIL = 1.2
AUDIO_END = 21.62

END = 19.95
CAPTION_Y = 655
CAPTIONS = [
    (1.23, [("Atap", 0.02, ""), ("nipah,", 0.51, "serif")]),
    (2.13, [("tengok", 1.23, ""), ("ni,", 1.78, "")]),
    (3.10, [("ni", 2.13, ""), ("aku", 2.33, ""), ("gantung", 2.53, ""), ("kat", 2.92, "")]),
    (3.75, [("pagar", 3.11, "box"), ("aku,", 3.45, "")]),
    (4.80, [("nak", 3.75, ""), ("buat", 3.97, ""), ("hiasan.", 4.26, "serif")]),
    (5.74, [("Atap", 4.80, ""), ("ni,", 5.14, ""), ("dia", 5.48, "")]),
    (6.81, [("tahan", 5.74, ""), ("panas,", 6.16, "box")]),
    (7.60, [("tahan", 6.81, ""), ("hujan,", 7.12, "box")]),
    (8.60, [("susah", 7.60, ""), ("nak", 7.92, ""), ("mereput.", 8.11, "serif")]),
    (9.24, [("Tengok,", 8.60, "")]),
    (10.30, [("aku", 9.24, ""), ("gantung", 9.48, ""), ("situ,", 9.85, "")]),
    (11.11, [("ni", 10.30, ""), ("aku", 10.61, ""), ("gantung", 10.67, "")]),
    (12.00, [("kat", 11.11, ""), ("sini", 11.33, ""), ("juga.", 11.63, "serif")]),
    (12.94, [("Panjang", 12.00, ""), ("dia,", 12.51, "")]),
    (13.81, [("3 meter,", 12.94, "box")]),
    (14.69, [("lebar", 13.81, ""), ("dia,", 14.32, "")]),
    (16.00, [("kosong", 14.69, ""), ("perpuluhan", 14.95, ""), ("5 meter.", 15.19, "box")]),
    (16.93, [("Berminat", 16.00, ""), ("dengan", 16.52, "")]),
    (17.77, [("atap", 16.93, ""), ("nipah", 17.22, "serif"), ("ni,", 17.51, "")]),
    (18.44, [("dapatkan", 17.77, ""), ("di", 18.32, "")]),
    (19.60, [("beg kuning", 18.44, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **atap nipah monoiqi**", x=350, y=860)
CARDS = [
    dict(kind="check", start=4.75, end=9.2, kicker="01 · TAHAN", title="Tahan *cuaca*",
         items=[("Tahan panas", 6.16), ("Tahan hujan", 7.12), ("Susah nak mereput", 8.11)]),
    dict(kind="check", start=9.2, end=11.95, kicker="02 · HIASAN", title="Gantung *mana-mana*",
         items=[("Gantung situ", 9.85), ("Gantung sini juga", 11.33)]),
    dict(kind="check", start=11.95, end=15.95, kicker="03 · SAIZ", title="3 m × *0.5 m*",
         items=[("Panjang 3 meter", 13.23), ("Lebar 0.5 meter", 15.45)]),
]
RAIL = dict(start=4.75, end=15.95, steps=[(4.75, "Tahan"), (9.2, "Hiasan"), (11.95, "Saiz")])
CTA = dict(start=15.95, button_at=17.75, button="Tekan *beg kuning*",
           items=["Tahan panas & hujan", "Panjang 3 meter"])
IMAGES = [  # screenshot listing owner → assets/products/atap_nipah/ (simpan untuk video akan datang)
    dict(src="assets/products/atap_nipah/p2_rumah.jpg", start=3.8, end=5.2),       # "nak buat hiasan"
    dict(src="assets/products/atap_nipah/p4_hujan.jpg", start=6.85, end=8.25),     # "tahan hujan"
    dict(src="assets/products/atap_nipah/p5_aplikasi.jpg", start=10.35, end=11.75),  # "gantung kat sini juga"
]
