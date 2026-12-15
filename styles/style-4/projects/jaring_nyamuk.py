# Jaring Nyamuk tingkap (Drive 1Ut0Iuxp6nmbPwC12qor31rDhSHIlywYw)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.00, 0.66),    # senyap awal
    (2.90, 3.58),    # "okey"
    (8.76, 9.94),    # "okey" + jeda (bunyi jaring)
    (10.32, 10.56),  # jeda "Bagi … sekeping"
    (11.66, 12.38),  # "okey"
    (14.22, 15.28),  # "okey" + jeda
    (16.14, 16.46),  # jeda dalam "pasang … tingkap"
    (20.16, 20.58),  # jeda "Sekarang ni … nak ukur"
    (23.32, 23.54),  # jeda "supaya … dia"
    (24.92, 25.64),  # "okey"
]
TAIL = 0.0            # ekor (bunyi jaring) dikekalkan supaya butang CTA ≥ 2 s
PUNCH_Y = 0.25
SILENCE_DB = -36      # bunyi jaring berdesir → jeda tak senyap

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 21.86
HEAD_Y = 165          # ada ruang atas kepala (berdiri depan tingkap)
LABEL_Y = 46
PHOTO = dict(at=6.0, crop=(40, 700, 1000, 760))   # jaring dibentang
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (0.98, [("Jaring", 0.00, False), ("tingkap", 0.46, True)]),
    (2.20, [("ataupun", 1.00, False), ("jaring", 1.40, False), ("nyamuk", 1.68, True)]),
    (3.02, [("Fungsi", 2.22, False), ("benda", 2.60, False), ("ni", 2.80, False)]),
    (3.86, [("nak", 3.04, False), ("halang", 3.28, True)]),
    (4.86, [("serangga", 3.88, True), ("ataupun", 4.48, False)]),
    (5.62, [("nyamuk", 4.88, True), ("masuk", 5.24, False)]),
    (6.24, [("ke", 5.64, False), ("dalam", 5.84, False)]),
    (7.36, [("ruangan", 6.26, False), ("rumah", 6.66, True), ("kita", 6.96, False)]),
    (8.42, [("Bagi", 7.42, False), ("sekeping", 7.86, True)]),
    (8.86, [("macam", 8.44, False), ("ni", 8.74, False)]),
    (9.72, [("Dia", 8.88, False), ("sangat", 9.02, False), ("kuat", 9.38, True)]),
    (10.70, [("tapi", 9.74, False), ("dia", 10.02, False), ("lembut", 10.20, True)]),
    (11.62, [("Aku", 10.82, False), ("nak", 10.90, False), ("pasang", 11.04, True)]),
    (12.46, [("tingkap", 11.64, True)]),
    (13.42, [("kat", 12.48, False), ("rumah", 12.66, False), ("aku", 12.90, False)]),
    # "telah luah" (13.48–14.18) tak jelas → tiada kapsyen
    (15.40, [("Sekarang", 14.48, False), ("ni", 14.94, False)]),
    (16.32, [("aku", 15.50, False), ("nak", 15.70, False)]),
    (17.14, [("ukur", 16.34, True), ("dulu", 16.80, False)]),
    (18.84, [("supaya", 17.16, False), ("dia", 18.04, False)]),
    (19.45, [("ngam", 18.86, True)]),
]
HOOK = dict(end=3.25, x=40, y=110, kicker="Halang nyamuk masuk", title="Jaring.", title_at=0.25,
            sub=[(G(("Jaring ", False), ("tingkap", True), (",", False)), 0.46),
                 (G(("jaring ", False), ("nyamuk", True), (".", False)), 1.40)])
LABELS = [  # (mula, tamat, teks)
    (3.28, 7.36, "fungsi dia"),
    (10.82, 19.45, "cara pasang"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.28, 4.86, G(("Halang ", False), ("serangga.", True))),
    (4.88, 7.36, G(("Halang ", False), ("nyamuk.", True))),
    (11.04, 16.30, G(("Pasang ", False), ("tingkap", True), (" ✓", False))),
    (16.34, 18.02, G(("Ukur ", False), ("dulu.", True))),
    (18.04, 19.45, G(("Biar ", False), ("ngam.", True))),
]
PANELS = [
    dict(start=7.42, end=10.78, label="jaring nyamuk", title=("Kuat tapi", "lembut."),
         items=[(7.86, "01", "Sekeping"), (9.38, "02", G(("Sangat ", False), ("kuat", True))), (10.20, "03", G(("Tapi ", False), ("lembut", True)))]),
]
CTA = dict(at=19.54, y=1150, kicker="HALANG NYAMUK", name=[G(("Jaring", False)), G(("Nyamuk", True))],
           desc=G(("Kuat tapi ", False), ("lembut", True), (". Untuk tingkap.", False)),
           button="Tekan beg kuning", button_at=19.70)
COVERS = [  # at = masa video ASAL
    dict(at=4.5, label="jaring tingkap", kicker="Halang nyamuk masuk", name=[G(("Jaring", False)), G(("Nyamuk", True))],
         points=[G(("Kuat tapi ", False), ("lembut", True))]),
    dict(at=15.0, label="pasang tingkap", kicker="Halang serangga", name=[G(("Jaring", False)), G(("Nyamuk", True))],
         points=[G(("Halang ", False), ("nyamuk", True), (" & serangga", False)), G(("Kuat tapi ", False), ("lembut", True))]),
]
