# Extension socket / power socket (Drive 1vxoDiKEEutgBVY1pA2szCj_Nu_jvt3A_)
REMOVE = [
    (0.0, 1.42),     # bunyi kecil + senyap sebelum "Power socket"
    (9.78, 10.44),   # "okay"
    (15.95, 16.30),  # "okay" (selepas "mati" penuh – owner: "mati" terpotong)
]
SRC_END = 25.85
TAIL = 1.2
END = 18.36
CAPTION_Y = 655

CAPTIONS = [
    (0.96, [("Power", 0.09, ""), ("socket", 0.42, "box")]),
    (2.52, [("ataupun", 0.96, ""), ("extension", 1.41, ""), ("wire,", 2.00, "serif")]),
    (4.32, [("ataupun", 2.52, ""), ("extension", 3.12, ""), ("socket.", 3.78, "box")]),
    (5.55, [("Tiga", 4.32, ""), ("untuk", 5.04, ""), ("plug", 5.37, "")]),
    (6.36, [("tiga", 5.55, ""), ("pin,", 5.97, "box")]),
    (8.10, [("enam", 6.36, ""), ("untuk", 6.90, ""), ("port", 7.29, ""), ("USB.", 7.77, "serif")]),
    (9.16, [("Tekan", 8.10, ""), ("sekali,", 8.52, "box")]),
    (9.80, [("dia", 9.16, ""), ("hidup.", 9.40, "serif")]),
    (10.95, [("Dah", 9.80, ""), ("tekan", 9.98, ""), ("kali", 10.29, ""), ("kedua,", 10.56, "box")]),
    (11.97, [("dia", 10.95, ""), ("akan", 11.10, ""), ("mati.", 11.30, "serif")]),
    (12.68, [("Warna", 11.97, ""), ("putih", 12.24, "box")]),
    (13.73, [("dan", 12.68, ""), ("warna", 12.87, ""), ("hitam.", 13.28, "box")]),
    (14.77, [("Harga", 13.73, ""), ("memang", 14.26, ""), ("tengah", 14.53, "")]),
    (15.71, [("promo", 14.77, "serif"), ("sekarang", 15.25, ""), ("ni,", 15.44, "")]),
    (16.58, [("cepat-cepat", 15.71, ""), ("grab.", 16.19, "box")]),
    (17.19, [("Berminat,", 16.58, ""), ("klik", 16.99, "")]),
    (18.36, [("beg kuning", 17.19, "serif"), ("ni.", 17.59, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **extension socket**", x=350, y=860)

CARDS = [
    dict(kind="check", start=4.32, end=8.08, kicker="01 · SOCKET", title="Plug *3 pin*",
         items=[("3 socket plug 3 pin", 5.97), ("6 port USB", 7.77)]),
    dict(kind="check", start=8.08, end=11.91, kicker="02 · SUIS", title="Tekan *sekali*",
         items=[("Tekan sekali – hidup", 9.40), ("Kali kedua – mati", 11.30)]),
    dict(kind="check", start=11.91, end=13.73, kicker="03 · PILIHAN", title="Dua *warna*",
         items=[("Warna putih", 12.24), ("Warna hitam", 13.28)]),
]
RAIL = dict(start=4.32, end=13.73, steps=[(4.32, "Plug"), (8.08, "Suis"), (11.91, "Warna")])
CTA = dict(start=13.73, button_at=16.58, button="Tekan *beg kuning*",
           items=["3 socket plug 3 pin", "6 port USB", "Warna putih & hitam", "Harga promo sekarang"])
