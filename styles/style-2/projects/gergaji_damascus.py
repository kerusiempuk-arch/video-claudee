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
    (44.15, 45.50),
    (16.25, 17.70),  # "Gergaji tangan" (owner: buang saat 12)
    (27.15, 28.65),  # "Dekat" (owner: buang)
    (36.70, 37.70),  # "Selamat" (owner: buang saat 27)  # cubaan pertama "gergaji" (tergagap)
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
END = 32.63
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
    (11.67, [("stainless", 10.50, ""), ("steel.", 10.88, "serif")]),
    (12.77, [("Nak", 11.67, ""), ("cuci", 11.81, ""), ("kebun,", 12.15, "box")]),
    (13.59, [("nak", 12.77, ""), ("gotong-royong", 12.97, "box")]),
    (15.17, [("sekitar", 13.59, ""), ("perumahan.", 13.97, "serif")]),
    (16.01, [("Sangat", 15.17, ""), ("sesuai.", 15.31, "serif")]),
    (17.47, [("Siap", 16.01, ""), ("bagi", 16.19, ""), ("sarung", 16.49, "box"), ("lagi.", 16.91, "")]),
    (18.15, [("Pemegang", 17.47, "box"), ("pun", 17.91, "")]),
    (19.46, [("sangat", 18.15, ""), ("selesa.", 18.59, "serif")]),
    (20.70, [("Tengok", 19.46, ""), ("mata", 19.80, "box"), ("dia,", 20.22, "")]),
    (21.60, [("lain pada lain.", 20.70, "serif")]),
    (22.76, [("Sangat", 21.60, ""), ("tajam.", 21.96, "box")]),
    (23.56, [("Sarung", 22.76, "box"), ("ni,", 23.20, "")]),
    (24.48, [("lepas", 23.56, ""), ("guna,", 23.90, "")]),
    (25.62, [("kita", 24.48, ""), ("boleh", 24.64, ""), ("simpan.", 24.84, "box")]),
    (26.82, [("Siap", 25.66, ""), ("ada", 25.96, ""), ("safety lock", 26.20, "box")]),
    (27.52, [("lagi", 26.82, ""), ("kat", 27.08, ""), ("sini.", 27.26, "")]),
    (28.54, [("Berminat", 27.52, ""), ("dengan", 28.06, "")]),
    (30.02, [("gergaji", 28.54, ""), ("Damascus", 29.32, "box")]),
    (30.90, [("stainless", 30.02, ""), ("steel", 30.28, ""), ("ni,", 30.58, "")]),
    (31.46, [("dapatkan", 30.90, ""), ("di", 31.28, "")]),
    (32.63, [("beg kuning.", 31.38, "serif")]),
]

HOOK = dict(start=0.15, end=3.0, text="review **gergaji lipat**", x=350, y=860)

CARDS = [
    dict(kind="check", start=3.10, end=8.04, kicker="01 · LIPAT", title="Boleh *lipat*",
         items=[("Senang simpan", 3.74), ("Boleh lipat", 5.56), ("Pasang balik", 6.40)]),
    dict(kind="icon", start=8.04, end=11.67, kicker="02 · DAMASCUS", title="Sangat *kuat*", icon="bolt"),
    dict(kind="check", start=11.67, end=16.01, kicker="03 · SESUAI", title="Sangat *sesuai*",
         items=[("Cuci kebun", 11.81), ("Gotong-royong", 12.97), ("Sekitar perumahan", 13.97)]),
    dict(kind="icon", start=16.01, end=17.47, kicker="04 · SARUNG", title="Siap *sarung*", icon="shield"),
    dict(kind="icon", start=17.47, end=19.16, kicker="05 · PEMEGANG", title="Pegang *selesa*", icon="heart"),
    dict(kind="icon", start=19.16, end=22.76, kicker="06 · MATA", title="Sangat *tajam*", icon="star"),
    dict(kind="check", start=22.76, end=27.52, kicker="07 · SIMPAN", title="Safety *lock*",
         items=[("Simpan dalam sarung", 24.84), ("Safety lock", 26.20)]),
]
RAIL = dict(start=3.10, end=27.52, steps=[(3.10, "Lipat"), (8.04, "Kuat"), (11.67, "Sesuai"), (16.01, "Sarung"),
                                         (17.47, "Pemegang"), (19.16, "Tajam"), (22.76, "Lock")])
CTA = dict(start=27.52, button_at=30.90, button="Tekan *beg kuning*",
           items=["Boleh lipat, senang simpan", "Damascus, sangat tajam", "Siap sarung & safety lock", "Pemegang selesa"])
