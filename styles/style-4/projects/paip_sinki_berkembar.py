# Paip Sinki Berkembar / double (Drive 1O2TNeuLzWNwZ3-tcFkEkF2hoO2ijsCXp)
# RAW = raw_c.mp4 (label jenama botol sabun dikaburkan + muka gelap dicerahkan sedikit; prep_bright.sh terlalu pudar pada dinding putih):
#   .venv-style1/bin/python styles/style-4/projects/paip_sinki_berkembar_assets/blur_green.py raw.mp4 raw_b.mp4
#   ffmpeg -i raw_b.mp4 -vf "curves=all='0/0 0.1/0.135 0.3/0.36 0.6/0.62 1/0.98',eq=saturation=1.06" -c:v libx264 -crf 14 -g 15 -pix_fmt yuv420p -c:a copy raw_c.mp4
REMOVE = [
    (0.00, 0.24),
    (6.85, 7.50),    # "okay"
    (10.84, 11.48),  # "okay"
    (16.50, 18.26),  # "okay" + "buka" tergantung (diulang "bukaan air")
    (23.06, 23.28),  # "okay" sebelum "tengok"
    (24.06, 25.53),  # bunyi air + "aa, okay"
    (29.50, 30.88),  # "okay" + tutup air
    (33.25, 33.92),  # jeda "dengan … paip"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.6
PUNCH_Y = 0.4
BRIGHTEN = None

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 29.93
HEAD_Y = 1400         # muka di kiri atas, paip di tengah → semua teks di bawah (atas sinki/kaunter)
LABEL_Y = 1290
CAPTION_Y = 1580
SHADE = True          # pinggan putih di belakang teks
PHOTO = dict(at=10.0, crop=(340, 770, 740, 560))
G = lambda *p: list(p)
def C_(end, *ws):  # ("perkataan", mula) ; awalan * = hijau
    return (end, [(w.lstrip("*"), t, w.startswith("*")) for w, t in ws])
CAPTIONS = [
    C_(1.70, ("Paip", 0.05), ("*sinki", 0.52), ("dapur,", 1.00)),
    C_(2.70, ("*double,", 1.80)),
    C_(3.80, ("dua", 2.88), ("macam", 3.10), ("ni.", 3.42)),
    C_(4.70, ("Mana", 3.92), ("*rumah", 4.20)),
    C_(5.52, ("ada", 4.90), ("*sinki", 5.08)),
    C_(6.60, ("dua", 5.52), ("macam", 5.82), ("ni.", 6.16)),
    C_(7.80, ("Pakaian", 6.55), ("ni", 7.05), ("*senang.", 7.20)),
    C_(8.70, ("Satu", 7.92), ("*sebelah", 8.10), ("sini,", 8.30)),
    C_(9.70, ("satu", 8.78), ("*sebelah", 9.06), ("sini.", 9.32)),
    C_(10.58, ("Ini", 9.80), ("kita", 10.14)),
    C_(11.60, ("boleh", 10.58), ("nak", 10.80), ("*ubah.", 10.94)),
    C_(12.52, ("Nak", 11.88), ("*bengkok,", 12.00)),
    C_(13.30, ("nak", 12.56), ("*mana-mana.", 12.66)),
    C_(14.66, ("*360", 13.50), ("darjah.", 14.06)),
    C_(15.66, ("*Bukaan", 14.70), ("air", 15.20)),
    C_(16.74, ("ada", 15.74), ("*dua", 15.90), ("jenis.", 16.14)),
    C_(17.24, ("Air", 16.80), ("keluar", 17.00)),
    C_(17.80, ("lubang", 17.26), ("*tengah", 17.50)),
    C_(19.40, ("dan", 17.82), ("*keseluruhan", 18.14), ("lubang.", 18.76)),
    C_(20.24, ("Tengok", 19.46), ("aku", 19.68), ("buat.", 19.94)),
    C_(22.16, ("Ini", 20.36), ("*keseluruhan", 20.66), ("lubang.", 21.26)),
    C_(23.60, ("Ini", 22.24), ("lubang", 22.66), ("*tengah.", 23.02)),
    C_(24.34, ("Boleh", 23.68), ("*pilih.", 23.92)),
]
HOOK = dict(end=3.80, x=430, y=36, kicker="Untuk sinki berkembar", title="Paip sinki.", title_at=0.10,
            sub=[(G(("Jenis ", False), ("double", True), (" ·", False)), 1.80), (G(("dua", True), (" kepala", False)), 2.88)])
LABELS = [
    (3.92, 6.60, "sesuai untuk"),
    (6.65, 9.70, "cara guna"),
    (9.80, 14.62, "boleh laras"),
    (19.46, 24.34, "cara air keluar"),
]
HEADLINES = [
    (5.08, 6.60, G(("Sinki ", False), ("double", True), (" ✓", False))),
    (6.65, 7.80, G(("Senang ", False), ("pakai.", True))),
    (7.92, 9.70, G(("Dua ", False), ("sebelah", True), (" ✓", False))),
    (10.58, 11.60, G(("Boleh ", False), ("ubah", True), (" ✓", False))),
    (11.88, 13.30, G(("Nak ", False), ("bengkok", True), (" ✓", False))),
    (13.50, 14.62, G(("360", True), (" darjah.", False))),
    (20.66, 22.16, G(("Seluruh ", False), ("lubang", True), (" ✓", False))),
    (22.66, 23.62, G(("Lubang ", False), ("tengah", True), (" ✓", False))),
    (23.68, 24.34, G(("Boleh ", False), ("pilih.", True))),
]
PANELS = [
    dict(start=14.66, end=19.42, label="paip sinki double", title=("Bukaan", "air."),
         items=[(15.74, "01", G(("Ada ", False), ("dua jenis", True))),
                (17.26, "02", G(("Lubang ", False), ("tengah", True))),
                (18.14, "03", G(("Keseluruhan ", False), ("lubang", True)))]),
]
CTA = dict(at=24.42, y=1200, kicker="HARGA SANGAT MURAH", name=[G(("Paip Sinki", False)), G(("Berkembar", True))],
           desc=G(("Pusing 360 darjah. ", False), ("Dua jenis air", True), (".", False)),
           button="Tekan beg kuning", button_at=25.60, photo_y=330)
CTA_DARK = True
COVERS = [  # at = masa video ASAL
    dict(at=6.2, y=1290, label="dua kepala", kicker="Untuk sinki berkembar", name=[G(("Paip Sinki", False)), G(("Berkembar", True))],
         points=[G(("Pusing ", False), ("360 darjah", True))]),
    dict(at=26.2, y=1230, label="dua jenis air", kicker="Harga sangat murah", name=[G(("Paip Sinki", False)), G(("Berkembar", True))],
         points=[G(("Lubang tengah · ", False), ("seluruh lubang", True))]),
]
