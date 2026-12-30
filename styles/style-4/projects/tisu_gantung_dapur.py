# Tisu Gantung – dapur (Drive 1SX-Ba9JyOjTZEWYJMoK8DkjOPoloKtqS)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 1.06),     # "ha"
    (11.04, 11.46),  # "okay"
    (12.92, 13.42),  # "okay"
    (20.80, 21.22),  # "okay" sebelum "gantung"
    (24.56, 25.20),  # "okay" sebelum "tisu ini"
    (27.40, 29.52),  # "berminat dengan tisu gantung" ambilan pertama (diulang)
]
SRC_END = 33.05
TAIL = 0.45
PAD = 0.12
MIN_SILENCE = 0.36
PUNCH_Y = 0.25
BRIGHTEN = None       # sudah dicerahkan dalam raw_b.mp4 = RAW untuk build + cover (dinding cerah YAVG 118 tapi muka gelap; 30 fps = render lebih laju):
# ffmpeg -i raw.mp4 -vf "fps=30,curves=all='0/0 0.1/0.16 0.3/0.40 0.6/0.67 1/1',eq=saturation=1.15" -c:v libx264 -crf 14 -g 15 -pix_fmt yuv420p -c:a copy raw_b.mp4
TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 26px rgba(0,0,0,.85)"   # tajuk hijau atas baju krim (SHADE kena dagu semasa hook)
CTA_DARK = True       # pek kuning cerah di belakang teks CTA

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.41
HEAD_Y = 720          # berdiri, kepala dekat atas → tajuk di dada, atas produk
LABEL_Y = 800         # pil di bawah tajuk (kepala di bucu kiri atas)
CAPTION_Y = 1640
SFX_QUIET = [(17.0, 18.1)]   # "sangat sesuai"
PHOTO = dict(at=30.5, crop=(0, 930, 900, 684))
G = lambda *p: list(p)
CAPTIONS = [
    (1.06, [("Tengok", 0.00, False), ("sekali", 0.38, False), ("dapat", 0.66, False)]),
    (2.05, [("6", 1.08, True), ("pek", 1.58, True)]),
    (2.90, [("satu", 2.10, False), ("kotak", 2.32, True)]),
    (3.80, [("Satu", 2.94, False), ("pek", 3.22, False), ("ni", 3.44, False)]),
    (5.30, [("1,500", 3.82, True), ("pieces", 4.42, False)]),
    (6.60, [("Letak", 5.50, False), ("dalam", 5.72, False), ("kereta", 5.90, True)]),
    (7.48, [("letak", 6.68, False), ("kat", 6.88, False), ("rumah", 7.00, True)]),
    (8.66, [("letak", 7.52, False), ("kat", 7.78, False), ("dapur", 7.94, True)]),
    (9.36, [("Semua", 8.72, False), ("boleh", 8.90, True)]),
    (10.76, [("dalam", 9.52, False), ("bilik", 9.74, True), ("tidur", 10.02, True)]),
    (11.80, [("Nak", 10.84, False), ("lap", 10.98, False), ("tangan", 11.08, True)]),
    (12.88, [("nak", 11.86, False), ("lap", 12.08, False), ("muka", 12.20, True)]),
    (13.94, [("nak", 12.94, False), ("lap", 13.14, False), ("meja", 13.30, True)]),
    (15.02, [("ataupun", 13.96, False), ("apa-apa", 14.50, False)]),
    (15.80, [("yang", 15.02, False), ("berdebu", 15.20, True)]),
    (17.12, [("yang", 15.82, False), ("dah", 16.10, False), ("berhabuk", 16.32, True), ("tu", 16.86, False)]),
    (18.10, [("sangat", 17.14, False), ("sesuai", 17.44, True)]),
    (19.66, [("Gantung", 18.10, True), ("saja", 18.58, False), ("lubang", 19.02, False), ("dia", 19.42, False)]),
    (20.64, [("Kita", 19.70, False), ("tarik", 19.88, True), ("saja", 20.36, False)]),
    (21.45, [("kat", 20.64, False), ("bawah", 20.84, True), ("ni", 21.18, False)]),
    (22.08, [("Tisu", 21.50, False), ("ni", 21.74, False)]),
    (23.10, [("pelbagai", 22.10, False), ("guna", 22.58, True)]),
]
HOOK = dict(end=2.85, x=40, y=890, kicker="Tengok sekali", title="Tisu gantung.", title_at=0.20,
            sub=[(G(("Dapat ", False), ("6 pek", True)), 1.08), (G((" · satu ", False), ("kotak", True)), 2.10)])
LABELS = [
    (2.94, 5.35, "satu pek"),
    (5.50, 10.70, "boleh letak"),
    (10.84, 13.92, "boleh lap"),
    (18.20, 21.40, "cara guna"),
]
HEADLINES = [
    (3.82, 5.35, G(("1,500", True), (" pieces.", False))),
    (5.72, 6.62, G(("Dalam ", False), ("kereta", True), (" ✓", False))),
    (6.70, 7.50, G(("Kat ", False), ("rumah", True), (" ✓", False))),
    (7.54, 8.68, G(("Kat ", False), ("dapur", True), (" ✓", False))),
    (8.72, 9.46, G(("Semua ", False), ("boleh.", True))),
    (9.52, 10.74, G(("Bilik ", False), ("tidur", True), (" ✓", False))),
    (10.98, 11.82, G(("Lap ", False), ("tangan", True), (" ✓", False))),
    (11.88, 12.90, G(("Lap ", False), ("muka", True), (" ✓", False))),
    (12.96, 13.94, G(("Lap ", False), ("meja", True), (" ✓", False))),
    (22.10, 23.12, G(("Pelbagai ", False), ("guna.", True))),
]
PANELS = [
    dict(start=13.96, end=18.06, label="tisu gantung", title=("Pelbagai", "guna."),
         items=[(15.10, "01", G(("Apa-apa yang ", False), ("berdebu", True))),
                (16.10, "02", G(("Yang dah ", False), ("berhabuk", True))),
                (17.14, "03", G(("Sangat ", False), ("sesuai", True)))]),
]
CTA = dict(at=23.16, y=1150, kicker="PELBAGAI GUNA", name=[G(("Tisu", False)), G(("Gantung", True))],
           desc=G(("Satu kotak 6 pek. ", False), ("1,500 pieces", True), (" sepek.", False)),
           button="Tekan beg kuning", button_at=23.70)
COVERS = [  # at = masa video ASAL
    dict(at=32.5, y=500, label="satu kotak 6 pek", kicker="Pelbagai guna", name=[G(("Tisu", False)), G(("Gantung", True))],
         points=[G(("Satu pek ", False), ("1,500 pieces", True))]),
    dict(at=26.0, y=500, label="gantung & tarik", kicker="Senang guna", name=[G(("Tisu", False)), G(("Gantung", True))],
         points=[G(("Kereta · rumah · ", False), ("dapur", True))]),
]
