# Umpan tikus (Drive 1FwwRiUyNH3IuqYWcN_sOCxuuTMIsAxUI) — Style 4
# Bina: python3 -I styles/style-4/build.py work/v1/raw.mp4 styles/style-4/projects/umpan_tikus.py work/v1/hf
REMOVE = [
    (5.84, 6.40),    # "okay"
    (9.40, 9.94),    # "okay"
    (12.45, 14.40),  # "okay, aku tabur saja" (ulang; ayat disambung "dan nanti tikus…")
    (17.56, 18.42),  # "okay"
]
TAIL = 1.5            # video pendek – butang CTA ≥ 2 s
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.71
# berdiri, kepala di bucu atas frame (shot lebar + close-up) → tajuk paras dada
HEAD_Y = 720
# baju pemakai hijau lime (= warna aksen) → tajuk/CTA atas baju TANPA hijau; kapsyen turun ke paras seluar jeans
CAPTION_Y = 1500
LABEL_Y = 46
PHOTO = dict(at=20.5, crop=(80, 990, 440, 330))   # paket umpan dipegang dekat muka
G = lambda *p: list(p)
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.10, [("Umpan", 0.00, False), ("tikus", 0.44, True)]),
    (2.30, [("kalau", 1.50, False), ("sekitar", 1.66, False), ("rumah", 2.02, False)]),
    (3.70, [("banyak", 2.30, False), ("sangat", 2.70, False), ("tikus", 2.96, True)]),
    (5.26, [("nak", 3.76, False), ("tangkap", 3.84, True), ("memang", 4.28, False), ("susah", 4.52, True)]),
    (6.06, [("Cara", 5.26, False), ("dia", 5.68, False)]),
    (8.02, [("bagi", 6.08, False), ("umpan", 6.94, True), ("saja", 7.42, False), ("kat dia", 7.66, False)]),
    (9.20, [("Aku", 8.08, False), ("tabur", 8.12, True), ("saja", 8.58, False), ("kat sini", 8.74, False)]),
    (10.30, [("kat", 9.36, False), ("tepi", 9.36, False), ("rumah", 9.60, True), ("aku ni", 9.82, False)]),
    (11.40, [("dan", 10.46, False), ("nanti", 10.56, False), ("tikus", 10.94, True)]),
    (12.96, [("dia", 11.40, False), ("akan", 11.58, False), ("datang", 11.76, False), ("makan", 12.14, True), ("benda ni", 12.48, False)]),
    (14.00, [("Selamat", 12.96, True), ("rumah", 13.30, False), ("kita", 13.58, False)]),
]
HOOK = dict(end=3.72, x=40, y=560, kicker="Masalah sekitar rumah", title="Tikus.", title_at=0.30,
            sub=[(G(("Banyak sangat ", False), ("tikus", True), (".", False)), 2.30)])
LABELS = [  # (mula, tamat, teks)
    (5.26, 10.30, "cara guna"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (3.76, 5.24, G(("Susah ", False), ("tangkap", False), (" ✗", False))),
    (6.08, 8.04, G(("Bagi ", False), ("umpan", False), (" saja.", False))),
    (8.08, 10.30, G(("Tabur", False), (" tepi rumah.", False))),
]
PANELS = [
    dict(start=10.40, end=14.00, label="umpan tikus", title=("Rumah", "selamat."),
         items=[(10.56, "01", "Tabur saja"), (11.76, "02", G(("Tikus datang ", False), ("makan", True))), (12.96, "03", G(("Rumah ", False), ("selamat", True)))]),
]
CTA = dict(at=14.00, y=1150, kicker="RUMAH SELAMAT", name=[G(("Umpan", False)), G(("Tikus", False))],
           desc=G(("Tabur saja. ", False), ("Tikus datang makan", False), (".", False)),
           button="Tekan beg kuning", button_at=14.60)
COVERS = [  # at = masa video ASAL
    dict(at=20.5, label="umpan tikus", kicker="Banyak tikus?", name=[G(("Umpan", False)), G(("Tikus", True))],
         points=[G(("Tabur ", False), ("saja", True)), G(("Rumah ", False), ("selamat", True))]),
    dict(at=11.0, label="cara guna", kicker="Tabur tepi rumah", name=[G(("Umpan", False)), G(("Tikus", True))],
         points=[G(("Tikus datang ", False), ("makan", True))]),
]
