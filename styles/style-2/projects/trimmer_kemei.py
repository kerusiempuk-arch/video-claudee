# Mesin rambut / hair trimmer Kemei KM-J03, unboxing TANPA SUARA (Drive 1QYMOIjYhvzqnJMVHXE35QkPcus4kQby4)
# Owner: "Edit video tanpa suara" – suara asal tak jelas, dibisukan penuh; teks ikut apa yang NAMPAK sahaja
# (KM-J03 + 1200mAh tercetak pada kotak/manual). Potongan ikut gambar, bukan ikut senyap.
MIN_SILENCE = 999     # jangan potong ikut senyap
AUDIO_END = 0.0       # bisu semua suara asal
REMOVE = [
    (0.0, 0.30),
    (2.10, 4.90),     # keluarkan kotak dalam
    (6.30, 14.40),    # pusing kotak, buka penutup
    (16.20, 25.95),   # buka bekas + plastik
    (28.75, 30.60),   # ambil manual
    (32.40, 34.20),   # letak manual, ambil kabel
    (36.00, 39.00),   # letak kabel, ambil kotak
    (44.00, 44.90),
]
SRC_END = 50.75
TAIL = 1.2

# --- overlay, masa ikut video SELEPAS dipotong
END = 22.25
CAPTION_Y = 1325      # bawah produk, atas kad

CAPTIONS = [
    (1.75, [("Jom", 0.30, ""), ("unboxing!", 0.60, "box")]),
    (3.15, [("Kotak", 1.90, ""), ("Kemei", 2.25, "serif")]),
    (4.95, [("Apa", 3.30, ""), ("ada", 3.55, ""), ("di dalam?", 3.80, "box")]),
    (6.40, [("Ini", 5.10, ""), ("mesin", 5.35, ""), ("dia", 5.65, "serif")]),
    (7.75, [("Hitam", 6.50, "box"), ("berkilat", 6.85, "")]),
    (9.55, [("Ada", 7.95, ""), ("buku", 8.20, ""), ("manual", 8.45, "box")]),
    (11.35, [("Kabel", 9.75, ""), ("USB", 10.05, "box"), ("sekali", 10.40, "")]),
    (12.95, [("Siap", 11.55, ""), ("dengan", 11.80, ""), ("sikat", 12.10, "box")]),
    (14.45, [("Ada", 13.05, ""), ("berus", 13.30, "box")]),
    (16.35, [("Minyak", 14.55, "box"), ("pun ada", 14.90, "")]),
    (17.85, [("Lengkap", 16.55, ""), ("satu set", 16.95, "serif")]),
    (19.80, [("Berminat?", 18.10, ""), ("Dapatkan di", 18.60, "")]),
    (22.25, [("beg kuning", 19.90, "serif")]),
]

HOOK = dict(start=0.15, end=1.80, text="unboxing **mesin rambut Kemei**", x=230, y=1225)

CARDS = [
    dict(kind="check", start=1.80, end=5.00, kicker="01 · MODEL", title="Kemei *KM-J03*",
         items=[("Hair trimmer", 2.40), ("Bateri 1200mAh", 3.10)]),
    dict(kind="icon", start=5.00, end=7.80, kicker="02 · DESIGN", title="Hitam *berkilat*", icon="star"),
    dict(kind="check", start=7.80, end=11.40, kicker="03 · DAPAT SEKALI", title="Manual & *kabel*",
         items=[("Buku manual", 8.45), ("Kabel USB", 10.05)]),
    dict(kind="check", start=11.40, end=17.90, kicker="04 · AKSESORI", title="Lengkap *satu set*",
         items=[("Sikat", 12.10), ("Berus", 13.30), ("Minyak", 14.55)]),
]
RAIL = dict(start=1.80, end=17.90, steps=[(1.80, "Model"), (5.00, "Design"), (7.80, "Dapat sekali"), (11.40, "Aksesori")])
CTA = dict(start=17.90, button_at=19.60, button="Tekan *beg kuning*",
           items=["Kemei KM-J03", "Bateri 1200mAh", "Manual & kabel USB", "Sikat, berus & minyak"])
