# Gergaji lipat Damascus (Drive 1Qt6QEtm1ZwTwiV2eVaxbwyLhWs7X7zF1) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-2/projects/boxer.py
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)

# --- potongan (build.py), masa ikut video ASAL. Senyap > 0.3 s dipotong automatik.
REMOVE = [
    (0.00, 1.12),    # "aaa"
    (4.48, 5.30),    # ulangan "boleh buka"
    (17.62, 18.30),  # "okay" + bunyi "k" sebelumnya (owner: buang "k" saat 12)
    (22.70, 23.10),  # "okay"
    (25.05, 25.35),  # "okay"
    (13.25, 13.43),  # "okay" sebelum "sangat kuat"
    (24.66, 24.86),  # "okay" sebelum "pemegang"
    (32.45, 32.67),  # "okay" selepas "sangat tajam"
    (41.25, 42.20),  # cubaan pertama "berminat dengan"
    (44.15, 45.50),  # cubaan pertama "gergaji" (tergagap)
    (27.15, 28.65),  # "Dekat" (owner: buang)
    (36.08, 36.40),  # bunyi "k" selepas "simpan" (owner: buang "k" saat 27)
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
END = 34.23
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
    (12.75, [("Gergaji", 11.76, ""), ("tangan.", 12.10, "box")]),
    (13.85, [("Nak", 12.75, ""), ("cuci", 12.89, ""), ("kebun,", 13.23, "box")]),
    (14.67, [("nak", 13.85, ""), ("gotong-royong", 14.05, "box")]),
    (16.25, [("sekitar", 14.67, ""), ("perumahan.", 15.05, "serif")]),
    (17.09, [("Sangat", 16.25, ""), ("sesuai.", 16.39, "serif")]),
    (18.55, [("Siap", 17.09, ""), ("bagi", 17.27, ""), ("sarung", 17.57, "box"), ("lagi.", 17.99, "")]),
    (19.23, [("Pemegang", 18.55, "box"), ("pun", 18.99, "")]),
    (20.54, [("sangat", 19.23, ""), ("selesa.", 19.67, "serif")]),
    (21.78, [("Tengok", 20.54, ""), ("mata", 20.88, "box"), ("dia,", 21.30, "")]),
    (22.68, [("lain pada lain.", 21.78, "serif")]),
    (23.84, [("Sangat", 22.68, ""), ("tajam.", 23.04, "box")]),
    (24.64, [("Sarung", 23.84, "box"), ("ni,", 24.28, "")]),
    (25.56, [("lepas", 24.64, ""), ("guna,", 24.98, "")]),
    (26.76, [("kita", 25.56, ""), ("boleh", 25.72, ""), ("simpan.", 25.92, "box")]),
    (27.26, [("Selamat.", 26.76, "serif")]),
    (28.42, [("Siap", 27.26, ""), ("ada", 27.56, ""), ("safety lock", 27.80, "box")]),
    (29.12, [("lagi", 28.42, ""), ("kat", 28.68, ""), ("sini.", 28.86, "")]),
    (30.14, [("Berminat", 29.12, ""), ("dengan", 29.66, "")]),
    (31.62, [("gergaji", 30.14, ""), ("Damascus", 30.92, "box")]),
    (32.50, [("stainless", 31.62, ""), ("steel", 31.88, ""), ("ni,", 32.18, "")]),
    (33.06, [("dapatkan", 32.50, ""), ("di", 32.88, "")]),
    (34.23, [("beg kuning.", 32.98, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **gergaji lipat**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.10, end=8.04, kicker="01 · LIPAT", title="Boleh *lipat*",
         items=[("Senang simpan", 3.74), ("Boleh lipat", 5.56), ("Pasang balik", 6.40)]),
    dict(kind="icon", start=8.04, end=12.75, kicker="02 · DAMASCUS", title="Sangat *kuat*", icon="bolt"),
    dict(kind="check", start=12.75, end=17.09, kicker="03 · SESUAI", title="Sangat *sesuai*",
         items=[("Cuci kebun", 12.89), ("Gotong-royong", 14.05), ("Sekitar perumahan", 15.05)]),
    dict(kind="icon", start=17.09, end=18.55, kicker="04 · SARUNG", title="Siap *sarung*", icon="shield"),
    dict(kind="icon", start=18.55, end=20.24, kicker="05 · PEMEGANG", title="Pegang *selesa*", icon="heart"),
    dict(kind="icon", start=20.24, end=23.84, kicker="06 · MATA", title="Sangat *tajam*", icon="star"),
    dict(kind="check", start=23.84, end=29.12, kicker="07 · SELAMAT", title="Simpan *selamat*",
         items=[("Simpan dalam sarung", 25.92), ("Safety lock", 27.80)]),
]
RAIL = dict(start=3.10, end=29.12, steps=[(3.10, "Lipat"), (8.04, "Kuat"), (12.75, "Sesuai"), (17.09, "Sarung"),
                                         (18.55, "Pemegang"), (20.24, "Tajam"), (23.84, "Selamat")])
CTA = dict(start=29.12, button_at=32.50, button="Tekan *beg kuning*",
           items=["Boleh lipat, senang simpan", "Damascus, sangat tajam", "Siap sarung & safety lock", "Pemegang selesa"])
