# Travel Adapter fast charging, pin bumi boleh lipat + kabel (Drive 1yvk8zpM-Pu-sSSksVKNFoiJC6Kh2bqZA)
# RAW = raw_b.mp4 (muka gelap depan dinding cerah): styles/style-4/tools/prep_bright.sh raw.mp4 raw_b.mp4
# Final dihantar (−14 LUFS): 16.3 s
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (0.0, 0.72),     # bunyi pendek sebelum "fast" (mula "f" pada 0.76)
    (8.74, 9.38),    # "okay" selepas "masa"
    (10.46, 11.52),  # "apa ni" sebelum "bahagian bumi"
    (15.16, 17.22),  # "lebih… apa ni" → simpan "lebih memudahkan"
]
PAD = 0.12
MIN_SILENCE = 0.36
TAIL = 1.0
PUNCH_Y = 0.25
BRIGHTEN = None
G = lambda *p: list(p)

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 16.30
# kepala di bucu atas, dada kosong, adapter + kabel di pinggang (y ≥ ~1280) → semua teks di dada, atas produk
HEAD_Y = 780
LABEL_Y = 880
CAPTION_Y = 1130
TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 26px rgba(0,0,0,.85)"   # baju biru cerah
PHOTO = dict(at=13.33, crop=(380, 330, 700, 532))   # adapter dekat, pin bumi dibuka
CAPTIONS = [   # atas baju biru → putih sahaja; hijau hanya dalam panel
    (1.12, [("Fast", 0.04, False), ("charging", 0.46, False)]),
    (2.40, [("travel", 1.14, False), ("adapter.", 1.60, False)]),
    (4.12, [("Untuk", 2.84, False), ("cas", 3.31, False), ("telefon,", 3.56, False)]),
    (5.28, [("lagi", 4.27, False), ("cepat,", 4.62, False)]),
    (6.80, [("lagi", 5.36, False), ("menjimatkan", 5.62, False), ("masa.", 6.37, False)]),
    (7.90, [("Dia", 6.90, False), ("punya", 7.28, False)]),
    (8.76, [("bahagian", 8.02, False), ("bumi", 8.40, False)]),
    (9.46, [("dia", 8.77, False), ("boleh", 8.90, False), ("buka,", 9.08, False)]),
    (10.24, [("boleh", 9.56, False), ("tutup.", 9.76, True)]),
    (11.50, [("Menjimatkan", 10.32, False), ("ruang,", 11.08, True)]),
    (12.76, [("lebih", 11.66, False), ("memudahkan.", 11.91, True)]),
]
HOOK = dict(end=2.72, x=40, y=690, kicker="Untuk cas telefon", title="Adapter.", title_at=0.1,
            sub=[(G(("Fast charging", True)), 0.46), (G(("· untuk travel", False)), 1.14)])
LABELS = [
    (4.27, 6.80, "fast charging"),
    (8.02, 9.48, "pin bumi"),
]
HEADLINES = [   # baju biru/hijau muda → hijau lemah, putih sahaja
    (2.86, 4.14, G(("Cas telefon.", False))),
    (4.27, 5.30, G(("Lagi cepat ", False), ("✓", True))),
    (5.40, 6.82, G(("Jimat masa ", False), ("✓", True))),
]
PANELS = [   # mula selepas pin bumi ditunjuk dibuka (8.0–9.5 = footage penuh)
    dict(start=9.50, end=12.80, label="kelebihan", title=("Pin", "bumi."),
         items=[(9.60, "01", G(("Boleh ", False), ("buka, tutup", True))),
                (10.32, "02", G(("Jimat ", False), ("ruang", True))),
                (11.66, "03", G(("Lebih ", False), ("memudahkan", True)))]),
]
CTA = dict(at=12.80, y=840, kicker="FAST CHARGING", name=[G(("Travel", False)), G(("Adapter", True))],
           desc=G(("Cas cepat. Jimat ruang.", False)),
           button="Tekan beg kuning", button_at=13.70, photo_y=790)
COVERS = [  # masa ASAL
    dict(at=0.33, y=690, label="fast charging", kicker="Cas lagi cepat", name=[G(("Travel", False)), G(("Adapter", True))], points=[]),
    dict(at=13.33, y=1130, label="jimat ruang", kicker="Pin bumi boleh tutup", name=[G(("Travel", False)), G(("Adapter", True))], points=[]),
]
