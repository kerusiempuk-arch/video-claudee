# Kerusi lipat serba guna – video 2, warna coklat (Drive 1WXw1dxQ-6c_cdjSEv8VXq9wRntasve12)
# RAW: 1) tools/prep_bright.sh raw.mp4 raw_b0.mp4   (muka gelap depan dinding cerah)
#      2) ffmpeg -i raw_b0.mp4 -c:v copy -af "volume=0:enable='gte(t,30.36)'" -c:a aac -b:a 192k raw_b.mp4   (bising selepas "beg kuning")
#      3) projects/kerusi_lipat_supertribe_assets/blur_kotak.py raw_b.mp4 raw_k.mp4   (kotak oren jenama lain di latar)
#      4) ffmpeg -i raw_k.mp4 -vf "eq=eval=frame:gamma='1+0.3*clip(min((t-4.3)/0.8,(9.6-t)/1.2),0,1)+0.32*clip(min((t-13.9)/0.6,(18.4-t)/1),0,1)+0.2*clip(min((t-20.6)/0.8,(25-t)/0.5),0,1)'" -c:v libx264 -crf 14 -g 15 -c:a copy raw_g.mp4
#         (kamera menggelap sendiri di beberapa bahagian) → build + cover guna raw_g.mp4
REMOVE = [
    (4.40, 4.68),    # "okay" sebelum "dia ada span"
    (9.98, 11.07),   # "aa" + jeda + "haa" sebelum "bawa"
    (16.86, 17.10),  # "aa" sebelum "boleh terlena"
    (21.66, 22.04),  # "haa" sebelum "dia ada level"
    (24.12, 24.42),  # "okay" sebelum "kanan dan kiri"
    (27.02, 27.50),  # "okay" sebelum "harga"
]
SRC_END = 31.03
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 0.72
PUNCH_Y = 0.25
BRIGHTEN = None

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 26.70
HEAD_Y = 1290         # teks atas kain kerusi (kepala dekat atas, dinding hijau cerah)
LABEL_Y = 1170
CAPTION_Y = 1510
SHADE = True
CTA_DARK = True
PHOTO = dict(at=30.0, crop=(0, 370, 1080, 820))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])
    (1.95, [("Kerusi", 0.00, False), ("lipat", 0.54, True), ("serba", 0.94, False), ("guna", 1.30, True)]),
    (3.20, [("Nak", 2.06, False), ("tutup", 2.24, False), ("senang,", 2.66, True)]),
    (4.15, [("nak", 3.26, False), ("buka", 3.34, False), ("senang", 3.68, True)]),
    (5.38, [("Dia", 4.26, False), ("ada", 4.44, False), ("span", 4.62, True), ("semua", 4.94, False)]),
    (6.60, [("daripada", 5.42, False), ("kepala,", 5.86, True)]),
    (7.36, [("belakang,", 6.70, True)]),
    (8.14, [("kanan", 7.48, True), ("dan", 7.66, False), ("kiri", 7.78, True)]),
    (9.16, [("dan", 8.16, False), ("tempat", 8.44, False), ("duduk", 8.68, True)]),
    (10.75, [("Bawa", 9.24, False), ("pergi", 9.52, False), ("memancing,", 9.94, True)]),
    (11.90, [("bawa", 10.90, False), ("pergi", 11.10, False), ("picnic", 11.40, True)]),
    (13.25, [("Santai-santai", 12.12, True), ("di", 12.64, False), ("rumah", 12.80, True)]),
    (14.10, [("Semua", 13.54, False), ("boleh", 13.82, True)]),
    (15.00, [("Boleh", 14.12, False), ("terlena", 14.50, True)]),
    (16.36, [("kalau", 15.04, False), ("lama-lama", 15.54, False), ("duduk", 16.10, True)]),
    (17.45, [("baring", 16.36, True), ("atas", 16.56, False), ("kerusi", 16.86, False), ("ni", 17.18, False)]),
    (18.54, [("Bahagian", 17.66, False), ("kaki", 17.88, True), ("dia,", 18.28, False)]),
    (19.46, [("dia", 18.56, False), ("ada", 18.70, False), ("level", 18.82, True), ("dia", 19.22, False)]),
    (20.40, [("untuk", 19.46, False), ("ketinggian", 19.74, True)]),
    (22.00, [("Kanan", 20.72, True), ("dan", 21.30, False), ("kiri,", 21.66, True)]),
    (23.20, [("kita", 22.04, False), ("boleh", 22.22, False), ("nak", 22.44, False), ("adjust", 22.66, True)]),
]
HOOK = dict(end=4.15, x=40, y=40, kicker="Kerusi lipat serba guna", title="Lipat.", title_at=0.50,
            sub=[(G(("Tutup ", False), ("senang,", True)), 2.24), (G(("buka ", False), ("senang.", True)), 3.34)])
LABELS = [  # (mula, tamat, teks)
    (9.24, 13.40, "sesuai untuk"),
    (17.66, 20.50, "bahagian kaki"),
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)])
    (9.52, 10.80, G(("Memancing", True), (" ✓", True))),
    (11.10, 11.98, G(("Picnic", True), (" ✓", True))),
    (12.12, 13.42, G(("Kat ", False), ("rumah", True), (" ✓", True))),
    (13.54, 14.10, G(("Semua ", False), ("boleh.", True))),
    (14.14, 15.50, G(("Boleh ", False), ("terlena.", True))),
    (20.72, 22.00, G(("Kanan & ", False), ("kiri", True))),
    (22.10, 23.35, G(("Boleh ", False), ("adjust.", True))),
]
PANELS = [
    dict(start=4.22, end=9.20, label="selesa", title=("Semua", "ada span."),
         items=[(5.86, "01", "Bahagian kepala"), (6.70, "02", "Bahagian belakang"),
                (7.48, "03", "Kanan & kiri"), (8.44, "04", G(("Tempat ", False), ("duduk", True)))]),
]
CTA = dict(at=23.42, y=1150, kicker="HARGA MURAH", name=[G(("Kerusi", False)), G(("Lipat", True))],
           desc=G(("Semua ada span. ", False), ("Kaki boleh adjust", True), (".", False)),
           button="Tekan beg kuning", button_at=24.50)
COVERS = [  # at = masa video ASAL
    dict(at=28.3, label="serba guna", kicker="Senang buka & tutup", name=[G(("Kerusi", False)), G(("Lipat", True))],
         points=[G(("Semua ", False), ("ada span", True)), G(("Kaki ", False), ("boleh adjust", True))]),
    dict(at=12.0, label="serba guna", kicker="Boleh terlena", name=[G(("Kerusi", False)), G(("Lipat", True))],
         points=[G(("Memancing · picnic · ", False), ("rumah", True))]),
]
