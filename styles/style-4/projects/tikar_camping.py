# Tikar Camping (Drive 1wVNyzt2ygCl9j3NlNm9ksjXYnrWQpAKM)
# Selepas build.py, jalankan projects/tikar_camping_post.sh <work_dir> (kapsyen berlatar gelap – kain hijau pucat)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 1.58),     # sebelum mula bercakap
    (5.56, 5.95),    # jeda
    (12.02, 12.28),  # jeda (bunyi luar rumah)
    (9.52, 10.12),   # "haa" sebelum "sangat senang"
    (13.18, 13.76),  # jeda
    (14.84, 15.27),  # jeda
    (16.54, 17.22),  # "haa" sebelum "nak buat"
    (24.64, 25.00),  # jeda "dengan … tikar"
]
SRC_END = 27.60
TAIL = 0.6
PUNCH_Y = 0.12       # kepala dekat atas: punch-in jangan naikkan kepala ke tajuk

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.14
HEAD_Y = 86
PHOTO = dict(at=16.0, crop=(0, 200, 1080, 820))   # owner + tikar terbentang (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (1.55, [("Tikar", 0.10, True), ("camping.", 0.88, True)]),
    (2.45, [("Tengok-tengok,", 1.60, False)]),
    (3.90, [("sangat", 2.46, False), ("besar", 2.66, True), ("saiz", 3.05, True), ("dia.", 3.46, False)]),
    (5.30, [("Hujung-hujung", 4.02, False), ("minggu", 4.88, True)]),
    (6.42, [("nak", 5.32, False), ("pergi", 5.50, False), ("camping", 5.80, True)]),
    (7.50, [("bersama", 6.46, False), ("keluarga,", 6.94, True)]),
    (8.30, [("sangat", 7.56, False), ("senang,", 7.88, True)]),
    (9.40, [("sangat", 8.32, False), ("memudahkan.", 8.60, True)]),
    (10.24, [("Dia", 9.48, False), ("waterproof.", 9.76, True)]),
    (11.36, [("Lantai", 10.30, False), ("bawah", 10.74, False), ("basah,", 11.06, True)]),
    (12.60, [("belah", 11.42, False), ("atas", 11.76, False), ("tak", 12.12, True), ("basah.", 12.28, True)]),
    (13.50, [("Nak", 12.66, False), ("buat", 12.82, False), ("hidangan", 13.00, True)]),
    (14.42, [("bersama", 13.52, False), ("keluarga,", 13.94, True)]),
    (15.92, [("anak-anak", 14.46, True), ("sangat", 15.04, False), ("sesuai.", 15.38, False)]),
    (17.45, [("Nak", 15.96, False), ("kemas", 16.18, True), ("pun", 16.54, False), ("senang.", 16.90, True)]),
    (18.98, [("Ada", 17.74, False), ("pelbagai", 17.94, False), ("warna.", 18.36, True)]),
]
HOOK = dict(end=3.92, x=40, y=640, kicker="Untuk camping", title="Tikar.", title_at=0.1,
            sub=[(G(("Sangat ", False), ("besar", True), (" saiz dia.", False)), 2.46)])
LABELS = [
    (12.66, 15.92, "sesuai"),
]
HEADLINES = [
    (4.02, 5.30, G(("Hujung ", False), ("minggu.", True))),
    (5.32, 6.44, G(("Pergi ", False), ("camping", True), (" ✓", False))),
    (6.46, 7.52, G(("Bawa ", False), ("keluarga", True), (" ✓", False))),
    (7.56, 9.36, G(("Sangat ", False), ("senang.", True))),
    (12.66, 14.42, G(("Hidangan", True), (" ✓", False))),
    (14.46, 15.92, G(("Anak-anak", True), (" ✓", False))),
    (15.96, 17.48, G(("Senang ", False), ("kemas", True), (" ✓", False))),
    (17.62, 18.98, G(("Pelbagai ", False), ("warna.", True))),
]
PANELS = [
    dict(start=9.42, end=12.64, label="kelebihan", title=("Dia", "waterproof."),
         items=[(9.76, "01", G(("Tikar ", False), ("waterproof", True))),
                (10.30, "02", G(("Lantai bawah ", False), ("basah", True))),
                (11.42, "03", G(("Belah atas ", False), ("tak basah", True)))]),
]
CTA = dict(at=19.02, y=1150, kicker="WATERPROOF", name=[G(("Tikar", False)), G(("Camping", True))],
           desc=G(("Saiz besar. ", False), ("Senang kemas", True), (".", False)),
           button="Tekan beg kuning", button_at=19.45)
COVERS = [  # masa ASAL
    dict(at=16.0, label="waterproof", kicker="Sangat besar", name=[G(("Tikar", False)), G(("Camping", True))],
         points=[G(("Belah atas ", False), ("tak basah", True)), G(("Senang ", False), ("kemas", True))]),
    dict(at=1.75, label="pelbagai warna", kicker="Untuk keluarga", name=[G(("Tikar", False)), G(("Camping", True))],
         points=[G(("Saiz ", False), ("besar", True))]),
]
