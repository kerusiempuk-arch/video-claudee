# Adjustable Stand – pelapik beroda boleh laras (Drive 1sIFlycNfyu8LMWC3GvA2Nioj7t5CSs29)
REMOVE = [
    (8.92, 9.46),    # jeda + "nah" sebelum "kita tinggikan"
    (13.99, 14.95),  # "okey" + jeda selepas "kat sini"
    (14.90, 15.32),  # "haa" sebelum "sangat kuat"
    (19.565, 20.365),  # "un-[tuk nak kes… un]-tuk nak seimbangkan" (gagap; sambung di jeda)
    (24.13, 24.83),  # "okey" sebelum "Berminat"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
SRC_END = 29.05       # sebelum produk diangkat
PUNCH_Y = 0.25

# RAW untuk build + cover = raw_b.mp4 (logo peti sejuk di latar dibuang):
#   .venv-style1/bin/python -I styles/style-4/projects/stand_adjustable_blur.py raw.mp4 raw_b.mp4 check.jpg
# ---------- overlay – masa ikut video SELEPAS dipotong
END = 23.32
HEAD_Y = 132
LABEL_Y = 30
CAPTION_Y = 800       # dada kosong; produk di pinggang jangan ditutup
TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 34px rgba(0,0,0,.85)"   # dinding putih: SHADE nampak berjalur, guna bayang teks lebih kuat
PHOTO = dict(at=1.0, crop=(60, 960, 1000, 790))
G = lambda *p: list(p)
CAPTIONS = [  # tiada semasa hook (kad hook sudah sebut ayat sama)
    (3.55, [("Siap", 2.56, False), ("ada", 2.82, False), ("roda", 3.00, True)]),
    (4.65, [("empat", 3.64, False), ("penjuru", 3.82, True)]),
    (5.30, [("Boleh", 4.72, False), ("pusing", 4.88, False)]),
    (6.70, [("360", 5.36, True), ("darjah", 6.02, True)]),
    (8.10, [("Ini", 6.82, False), ("tapak", 6.98, False), ("kekal", 7.34, True)]),
    (9.30, [("kita", 8.20, False), ("tinggikan", 8.32, True)]),
    (10.86, [("Jadinya", 9.36, False), ("dia", 9.86, False), ("tak bergerak", 10.14, True)]),
    (12.15, [("Dia", 10.92, False), ("vacuum", 11.12, True), ("kat sini", 11.58, False)]),
    (13.12, [("Sangat", 12.30, False), ("kuat", 12.74, True)]),
    (13.94, [("Siap", 13.22, False), ("ada", 13.50, False)]),
    (15.65, [("bacaan", 13.96, False), ("balancing", 14.68, True), ("dia", 15.18, False)]),
    (16.56, [("Jadinya", 15.84, False), ("untuk", 16.08, False), ("nak", 16.38, False)]),
    (17.60, [("seimbangkan", 16.58, True)]),
    (18.50, [("kita", 17.66, False), ("boleh", 17.78, False), ("laras", 17.98, True)]),
    (19.65, [("Nak", 18.62, False), ("adjust", 18.78, True), ("kat bawah ni", 18.92, False)]),
]
HOOK = dict(end=2.50, x=40, y=640, kicker="Adjustable", title="Stand.", title_at=0.25,
            sub=[(G(("Boleh ", False), ("laras", True)), 1.74)])
LABELS = [
    (2.56, 6.70, "roda"),
    (6.80, 8.10, "tapak"),
    (13.25, 18.55, "balancing"),
]
HEADLINES = [
    (2.60, 3.60, G(("Ada ", False), ("roda.", True))),
    (3.64, 4.66, G(("4 ", True), ("penjuru.", False))),
    (4.72, 6.70, G(("Pusing ", False), ("360°.", True))),
    (6.84, 8.10, G(("Tapak ", False), ("kekal.", True))),
    (13.28, 15.70, G(("Ada ", False), ("bacaan.", True))),
    (15.84, 17.58, G(("Nak ", False), ("seimbang?", True))),
    (17.66, 18.55, G(("Boleh ", False), ("laras.", True))),
    (18.62, 19.65, G(("Adjust di ", False), ("bawah.", True))),
]
PANELS = [
    dict(start=8.15, end=13.15, label="tapak kekal", title=("Sangat", "kuat."),
         items=[(8.40, "01", G(("Boleh ", False), ("ditinggikan", True))),
                (10.14, "02", G(("Tak ", False), ("bergerak", True))),
                (11.12, "03", G(("Ada ", False), ("vacuum", True)))]),
]
SFX_QUIET = [(12.2, 13.1)]
CTA = dict(at=19.72, y=1150, kicker="RODA + TAPAK KEKAL", name=[G(("Adjustable", False)), G(("Stand", True))],
           desc=G(("Boleh laras. Roda ", False), ("pusing 360°", True), (".", False)),
           button="Tekan beg kuning", button_at=20.60)
COVERS = [  # at = masa ASAL; teks di dada supaya seluruh produk nampak
    dict(at=0.9, y=600, label="boleh laras", kicker="Roda + tapak kekal", name=[G(("Adjustable", False)), G(("Stand", True))],
         points=[G(("Ada bacaan ", False), ("balancing", True))]),
    dict(at=8.2, y=580, label="4 roda", kicker="Boleh laras", name=[G(("Adjustable", False)), G(("Stand", True))],
         points=[G(("Roda pusing ", False), ("360°", True))]),
]
