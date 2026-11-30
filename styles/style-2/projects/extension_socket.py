# Extension socket / power socket (Drive 1vxoDiKEEutgBVY1pA2szCj_Nu_jvt3A_)
REMOVE = [
    (0.0, 1.42),     # bunyi kecil + senyap sebelum "Power socket"
    (9.78, 10.44),   # "okay"
    (15.56, 16.30),  # "okay"
]
SRC_END = 25.85
TAIL = 1.2
END = 17.97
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
    (11.58, [("dia", 10.95, ""), ("akan", 11.10, ""), ("mati.", 11.30, "serif")]),
    (12.29, [("Warna", 11.58, ""), ("putih", 11.85, "box")]),
    (13.34, [("dan", 12.29, ""), ("warna", 12.48, ""), ("hitam.", 12.89, "box")]),
    (14.38, [("Harga", 13.34, ""), ("memang", 13.87, ""), ("tengah", 14.14, "")]),
    (15.32, [("promo", 14.38, "serif"), ("sekarang", 14.86, ""), ("ni,", 15.05, "")]),
    (16.19, [("cepat-cepat", 15.32, ""), ("grab.", 15.80, "box")]),
    (16.80, [("Berminat,", 16.19, ""), ("klik", 16.60, "")]),
    (17.97, [("beg kuning", 16.80, "serif"), ("ni.", 17.20, "")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **extension socket**", x=350, y=860)

CARDS = [
    dict(kind="check", start=4.32, end=8.08, kicker="01 · SOCKET", title="Plug *3 pin*",
         items=[("3 socket plug 3 pin", 5.97), ("6 port USB", 7.77)]),
    dict(kind="check", start=8.08, end=11.52, kicker="02 · SUIS", title="Tekan *sekali*",
         items=[("Tekan sekali – hidup", 9.40), ("Kali kedua – mati", 11.30)]),
    dict(kind="check", start=11.52, end=13.34, kicker="03 · PILIHAN", title="Dua *warna*",
         items=[("Warna putih", 11.85), ("Warna hitam", 12.89)]),
]
RAIL = dict(start=4.32, end=13.34, steps=[(4.32, "Plug"), (8.08, "Suis"), (11.52, "Warna")])
CTA = dict(start=13.34, button_at=16.19, button="Tekan *beg kuning*",
           items=["3 socket plug 3 pin", "6 port USB", "Warna putih & hitam", "Harga promo sekarang"])
