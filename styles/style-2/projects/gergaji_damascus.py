# Gergaji lipat Damascus (Drive 1Qt6QEtm1ZwTwiV2eVaxbwyLhWs7X7zF1) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-2/projects/boxer.py
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)

# --- potongan (build.py), masa ikut video ASAL. Senyap > 0.3 s dipotong automatik.
REMOVE = [
    (0.00, 1.12),    # "aaa"
    (4.48, 5.30),    # ulangan "boleh buka"
    (17.85, 18.30),  # "okay"
    (22.70, 23.10),  # "okay"
    (25.05, 25.35),  # "okay"
    (13.25, 13.43),  # "okay" sebelum "sangat kuat"
    (24.66, 24.86),  # "okay" sebelum "pemegang"
    (32.45, 32.67),  # "okay" selepas "sangat tajam"
    (41.25, 42.20),  # cubaan pertama "berminat dengan"
    (44.15, 45.50),  # cubaan pertama "gergaji" (tergagap)
]
SRC_END = 49.9        # potong selepas ni (orang keluar frame / kamera jatuh). Biar ~0.6 s selepas perkataan terakhir
                      # supaya CTA kekal >= 2 s di skrin (TAIL sahaja tak panjangkan END) – semak hyperframes check (line_unread)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2 supaya senarai CTA >= 2 s)
# AUDIO_END = 32.62   # masa ASAL: bisukan suara selepas perkataan terakhir ("aduh", "ni"…) – video & CTA kekal (contoh projects/gergaji.py)
# PUNCH = 1.07        # punch-in pada segmen selang-seli (origin atas, kepala tak terpotong)
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
# VOICE_BOOST = [(15.22, 16.06, 10)]  # masa ASAL: kuatkan perkataan yang disebut perlahan (dB) – contoh projects/wire_rope.py
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

# --- overlay (build.py), masa ikut video SELEPAS dipotong
END = 35.17
CAPTION_Y = 655

CAPTIONS = [
    (1.94, [("Mata", 0.00, ""), ("dia", 0.56, ""), ("boleh", 0.76, ""), ("buka.", 0.96, "box")]),
    (3.10, [("Tengok", 1.94, ""), ("aku", 2.16, ""), ("buka.", 2.38, "serif")]),
    (4.44, [("Senang", 3.10, ""), ("nak", 3.52, ""), ("simpan", 3.74, "box")]),
    (5.22, [("ke apa", 4.44, ""), ("semua.", 4.58, "")]),
    (6.08, [("Dia", 5.22, ""), ("boleh", 5.36, ""), ("lipat,", 5.56, "box")]),
    (7.28, [("nak", 6.08, ""), ("pasang", 6.40, ""), ("balik,", 6.74, "serif")]),
    (8.04, [("macam", 7.28, ""), ("tu", 7.42, ""), ("saja.", 7.64, "")]),
    (8.88, [("Dia", 8.04, ""), ("ada", 8.18, ""), ("klik.", 8.30, "")]),
    (9.58, [("Sangat", 8.88, ""), ("kuat.", 9.14, "serif")]),
    (10.50, [("Ini", 9.58, ""), ("Damascus", 9.86, "box")]),
    (11.76, [("stainless", 10.50, ""), ("steel.", 10.88, "serif")]),
    (12.90, [("Gergaji", 11.76, ""), ("tangan.", 12.10, "box")]),
    (14.00, [("Nak", 12.90, ""), ("cuci", 13.04, ""), ("kebun,", 13.38, "box")]),
    (14.82, [("nak", 14.00, ""), ("gotong-royong", 14.20, "box")]),
    (16.40, [("sekitar", 14.82, ""), ("perumahan.", 15.20, "serif")]),
    (17.24, [("Sangat", 16.40, ""), ("sesuai.", 16.54, "serif")]),
    (18.70, [("Siap", 17.24, ""), ("bagi", 17.42, ""), ("sarung", 17.72, "box"), ("lagi.", 18.14, "")]),
    (19.38, [("Pemegang", 18.70, "box"), ("pun", 19.14, "")]),
    (20.68, [("sangat", 19.38, ""), ("selesa.", 19.82, "serif")]),
    (21.24, [("Dekat.", 20.68, "")]),
    (22.48, [("Tengok", 21.24, ""), ("mata", 21.58, "box"), ("dia,", 22.00, "")]),
    (23.38, [("lain pada lain.", 22.48, "serif")]),
    (24.54, [("Sangat", 23.38, ""), ("tajam.", 23.74, "box")]),
    (25.34, [("Sarung", 24.54, "box"), ("ni,", 24.98, "")]),
    (26.26, [("lepas", 25.34, ""), ("guna,", 25.68, "")]),
    (27.70, [("kita", 26.26, ""), ("boleh", 26.42, ""), ("simpan.", 26.62, "box")]),
    (28.20, [("Selamat.", 27.70, "serif")]),
    (29.36, [("Siap", 28.20, ""), ("ada", 28.50, ""), ("safety lock", 28.74, "box")]),
    (30.06, [("lagi", 29.36, ""), ("kat", 29.62, ""), ("sini.", 29.80, "")]),
    (31.08, [("Berminat", 30.06, ""), ("dengan", 30.60, "")]),
    (32.56, [("gergaji", 31.08, ""), ("Damascus", 31.86, "box")]),
    (33.44, [("stainless", 32.56, ""), ("steel", 32.82, ""), ("ni,", 33.12, "")]),
    (34.00, [("dapatkan", 33.44, ""), ("di", 33.82, "")]),
    (35.17, [("beg kuning.", 33.92, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **gergaji lipat**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.10, end=8.04, kicker="01 · LIPAT", title="Boleh *lipat*",
         items=[("Senang simpan", 3.74), ("Boleh lipat", 5.56), ("Pasang balik", 6.40)]),
    dict(kind="icon", start=8.04, end=12.90, kicker="02 · DAMASCUS", title="Sangat *kuat*", icon="bolt"),
    dict(kind="check", start=12.90, end=17.24, kicker="03 · SESUAI", title="Sangat *sesuai*",
         items=[("Cuci kebun", 13.04), ("Gotong-royong", 14.20), ("Sekitar perumahan", 15.20)]),
    dict(kind="icon", start=17.24, end=18.70, kicker="04 · SARUNG", title="Siap *sarung*", icon="shield"),
    dict(kind="icon", start=18.70, end=20.68, kicker="05 · PEMEGANG", title="Pegang *selesa*", icon="heart"),
    dict(kind="icon", start=20.68, end=24.54, kicker="06 · MATA", title="Sangat *tajam*", icon="star"),
    dict(kind="check", start=24.54, end=30.06, kicker="07 · SELAMAT", title="Simpan *selamat*",
         items=[("Simpan dalam sarung", 26.62), ("Safety lock", 28.74)]),
]
RAIL = dict(start=3.10, end=30.06, steps=[(3.10, "Lipat"), (8.04, "Kuat"), (12.90, "Sesuai"), (17.24, "Sarung"),
                                         (18.70, "Pemegang"), (20.68, "Tajam"), (24.54, "Selamat")])
CTA = dict(start=30.06, button_at=33.44, button="Tekan *beg kuning*",
           items=["Boleh lipat, senang simpan", "Damascus, sangat tajam", "Siap sarung & safety lock", "Pemegang selesa"])
