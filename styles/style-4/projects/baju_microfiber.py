# Baju-T microfiber (label QAYRAA) (Drive 1Rtr55yzH6yYydzt8eddARp52h4a8_ivl)
# RAW = raw_m.mp4, disediakan dari raw.mp4:
#   styles/style-4/tools/prep_bright.sh raw.mp4 raw_b.mp4          # muka gelap depan dinding kuning cerah
#   blur_label.py raw_b.mp4 raw_c.mp4 bchk.jpg --scene 0,2.30,0.5334:944,1150,64,80:922,1152,108,96   # botol jenama lain di rak
#   ffmpeg -i raw_c.mp4 -c:v copy -af "volume=0:enable='gte(t,19.03)'" -c:a aac -b:a 192k raw_m.mp4   # bunyi selepas "beg kuning ni"
# ---------- potongan – masa ikut video ASAL
REMOVE = [
    (0.0, 0.40),
    (3.34, 4.15),    # "okey" + "aa" sebelum "sangat"
    (9.45, 9.66),    # jeda dalam "untuk … jalan"
]
PAD = 0.12
MIN_SILENCE = 0.36
SRC_END = 19.54      # hujung fail (butang CTA ≥ 2 s)
TAIL = 0.52
PUNCH_Y = 0.25
BRIGHTEN = None      # dah dicerahkan dalam raw_b
G = lambda *p: list(p)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 17.44
# dinding kuning (hijau tak nampak) + baju dibentang dada–lutut → semua teks atas kain
HEAD_Y = 1330
LABEL_Y = 1225
CAPTION_Y = 1530
SHADE = True
CTA_DARK = True
PHOTO = dict(at=0.55, crop=(0, 880, 900, 690))
CAPTIONS = [
    (0.80, [("Baju", 0.02, False), ("t-shirt", 0.38, True)]),
    (1.78, [("microfiber", 0.80, True)]),
    (2.90, [("daripada", 1.78, False), ("Qayraa.", 2.32, False)]),
    (3.64, [("Sangat", 2.96, False), ("lembut", 3.30, True)]),
    (4.14, [("baju", 3.66, False), ("ni,", 4.02, False)]),
    (5.38, [("selesa", 4.16, True), ("dipakai.", 4.62, False)]),
    (6.28, [("Sejuk", 5.44, True), ("saja.", 5.84, False)]),
    (7.80, [("Untuk", 6.38, False), ("santai-santai,", 6.58, True)]),
    (9.06, [("untuk", 7.84, False), ("jalan", 8.24, True), ("bersama", 8.62, False)]),
    (9.86, [("kawan-kawan", 9.06, True)]),
    (10.96, [("sangat", 9.88, False), ("sesuai.", 10.22, True)]),
    (12.28, [("Harga", 10.98, False), ("sangat", 11.42, False), ("murah.", 11.78, True)]),
    (13.10, [("Barang", 12.32, False), ("tengah", 12.60, False), ("top", 12.98, True)]),
    (13.84, [("sekarang", 13.12, False), ("ni.", 13.54, False)]),
]
HOOK = dict(end=2.86, x=40, y=960, kicker="Baju santai", title="T-shirt.", title_at=0.30,
            sub=[(G(("Kain ", False), ("microfiber", True), (".", False)), 0.90)])
LABELS = [
    (6.40, 9.86, "sesuai untuk"),
]
HEADLINES = [
    (6.58, 7.80, G(("Santai-santai", True), (" ✓", True))),
    (8.24, 9.86, G(("Dengan ", False), ("kawan", True), (" ✓", True))),
    (9.90, 10.94, G(("Sangat ", False), ("sesuai.", True))),
    (11.00, 12.28, G(("Harga ", False), ("murah.", True))),
    (12.60, 13.80, G(("Tengah ", False), ("top.", True))),
]
PANELS = [
    dict(start=2.94, end=6.28, label="kelebihan", title=("Sangat", "lembut."),
         items=[(3.62, "01", G(("Kain ", False), ("microfiber", True))),
                (4.20, "02", G(("Selesa ", False), ("dipakai", True))),
                (5.44, "03", G(("Sejuk ", False), ("saja", True)))]),
]
SFX_QUIET = [(9.80, 10.10)]
# "Apa lagi? Sementara stok masih ada, dapatkan di beg kuning ni" – gambar di dinding kosong kanan kepala
CTA = dict(at=13.90, y=1200, kicker="STOK MASIH ADA", name=[G(("T-shirt", False)), G(("Microfiber", True))],
           desc=G(("Lembut, sejuk & ", False), ("selesa", True), (".", False)),
           button="Tekan beg kuning", button_at=14.85, photo_y=330)
COVERS = [  # masa ASAL
    dict(at=0.55, label="sejuk & lembut", kicker="Baju santai", name=[G(("T-shirt", False)), G(("Microfiber", True))],
         points=[G(("Selesa ", False), ("dipakai", True))], y=1290),
    dict(at=12.5, label="harga murah", kicker="Kain lembut", name=[G(("T-shirt", False)), G(("Microfiber", True))],
         points=[G(("Santai & ", False), ("jalan-jalan", True))], y=1290),
]
