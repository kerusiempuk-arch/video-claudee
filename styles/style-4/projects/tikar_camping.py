# Tikar Camping (Drive 1wVNyzt2ygCl9j3NlNm9ksjXYnrWQpAKM)
# Selepas build.py, jalankan projects/tikar_camping_post.sh <work_dir> (kapsyen berlatar gelap – kain hijau pucat)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 2.08),     # sebelum mula + "haa" sebelum "tikar"
    (3.02, 3.27),    # "haa" terputus sebelum "tengok" (owner)
    (3.56, 3.90),    # "tengok" kedua (ulangan)
    (5.26, 5.95),    # "okay?" selepas "saiz dia" + jeda
    (9.50, 10.12),   # "haa" sebelum "sangat senang"
    (12.02, 12.28),  # jeda
    (13.18, 13.76),  # jeda
    (16.54, 17.22),  # "haa" sebelum "nak buat"
    (20.48, 20.80),  # jeda
    (24.64, 25.00),  # jeda "dengan … tikar"
    (26.00, 26.13),  # jeda; "da-" dalam "dapatkan" mula 26.15
]
MIN_SILENCE = 0.6    # potongan automatik memotong suku kata ("ba-sah", "da-patkan") → semua jeda dibuang secara manual
SRC_END = 27.60
TAIL = 0.6
PUNCH_Y = 0.12       # kepala dekat atas: punch-in jangan naikkan kepala ke tajuk

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 21.23
HEAD_Y = 86
PHOTO = dict(at=16.0, crop=(0, 200, 1080, 820))   # owner + tikar terbentang (masa ASAL)
G = lambda *p: list(p)
CAPTIONS = [
    (0.94, [("Tikar", 0.00, True), ("camping.", 0.38, True)]),
    (1.36, [("Tengok,", 0.94, False)]),
    (2.59, [("sangat", 1.37, False), ("besar", 1.57, True), ("saiz", 1.96, True), ("dia.", 2.37, False)]),
    (3.91, [("Hujung-hujung", 2.63, False), ("minggu", 3.49, True)]),
    (5.03, [("nak", 3.93, False), ("pergi", 4.11, False), ("camping", 4.41, True)]),
    (6.11, [("bersama", 5.07, False), ("keluarga,", 5.55, True)]),
    (6.91, [("sangat", 6.17, False), ("senang,", 6.49, True)]),
    (8.01, [("sangat", 6.93, False), ("memudahkan.", 7.21, True)]),
    (8.85, [("Dia", 8.09, False), ("waterproof.", 8.37, True)]),
    (10.46, [("Lantai", 8.97, False), ("bawah", 9.41, False), ("basah,", 9.73, True)]),
    (11.70, [("belah", 10.52, False), ("atas", 10.86, False), ("tak", 11.22, True), ("basah.", 11.38, True)]),
    (12.60, [("Nak", 11.76, False), ("buat", 11.92, False), ("hidangan", 12.10, True)]),
    (13.52, [("bersama", 12.62, False), ("keluarga,", 13.04, True)]),
    (15.02, [("anak-anak", 13.56, True), ("sangat", 14.14, False), ("sesuai.", 14.48, False)]),
    (16.55, [("Nak", 15.06, False), ("kemas", 15.28, True), ("pun", 15.64, False), ("senang.", 16.00, True)]),
    (18.08, [("Ada", 16.84, False), ("pelbagai", 17.04, False), ("warna.", 17.46, True)]),
]
HOOK = dict(end=2.59, x=40, y=640, kicker="Untuk camping", title="Tikar.", title_at=0.05,
            sub=[(G(("Sangat ", False), ("besar", True), (" saiz dia.", False)), 1.37)])
LABELS = [
    (11.76, 14.60, "sesuai"),
]
HEADLINES = [
    (2.63, 3.91, G(("Hujung ", False), ("minggu.", True))),
    (3.93, 5.05, G(("Pergi ", False), ("camping", True), (" ✓", False))),
    (5.07, 6.13, G(("Bawa ", False), ("keluarga", True), (" ✓", False))),
    (6.17, 7.97, G(("Sangat ", False), ("senang.", True))),
    (11.76, 13.52, G(("Hidangan", True), (" ✓", False))),
    (13.56, 14.60, G(("Anak-anak", True), (" ✓", False))),
    (15.42, 16.66, G(("Senang ", False), ("kemas", True), (" ✓", False))),
    (16.72, 18.08, G(("Pelbagai ", False), ("warna.", True))),
]
PANELS = [
    dict(start=8.03, end=11.74, label="kelebihan", title=("Dia", "waterproof."),
         items=[(8.37, "01", G(("Tikar ", False), ("waterproof", True))),
                (8.97, "02", G(("Lantai bawah ", False), ("basah", True))),
                (10.52, "03", G(("Belah atas ", False), ("tak basah", True)))]),
]
CTA = dict(at=18.12, y=1150, kicker="WATERPROOF", name=[G(("Tikar", False)), G(("Camping", True))],
           desc=G(("Saiz besar. ", False), ("Senang kemas", True), (".", False)),
           button="Tekan beg kuning", button_at=18.55)
COVERS = [  # masa ASAL
    dict(at=16.0, label="waterproof", kicker="Sangat besar", name=[G(("Tikar", False)), G(("Camping", True))],
         points=[G(("Belah atas ", False), ("tak basah", True)), G(("Senang ", False), ("kemas", True))]),
    dict(at=1.75, label="pelbagai warna", kicker="Untuk keluarga", name=[G(("Tikar", False)), G(("Camping", True))],
         points=[G(("Saiz ", False), ("besar", True))]),
]
