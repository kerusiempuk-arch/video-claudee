# Massage gun (Drive 1eb_qx9ORyN1PzYbIxT3LFR6_Ft_6ZPyi) — style 2
# Cover: python3 -I tools/cover/make_cover.py work/v1eb/raw.mp4 44.2 work/v1eb/cover.png --style 2 --kicker "4 kepala · 6 kelajuan" --title "Massage *gun*" --pills "Ada vibrate,Merah & hijau,Sangat selesa" --y 1450
# Bina: python3 -I styles/style-2/build.py work/v1eb/raw.mp4 styles/style-2/projects/massage_gun.py work/v1eb/hf

# --- potongan, masa ikut video ASAL. Latar bising (hutan/angin, lantai bunyi ~-38 dB) → potongan senyap auto
# dimatikan (SILENCE_DB -60); jeda dipotong terus di sini ikut pulau suara (clean16.wav), ~0.12 s pad.
SILENCE_DB = -60
REMOVE = [
    (0.0, 0.62),      # senyap awal
    (1.62, 2.04),     # "aa"
    (4.45, 4.86),     # jeda + "okay"
    (6.18, 6.88), (7.5, 8.93), (9.58, 10.42),   # jeda panjang semasa kira kepala (tukar kepala)
    (12.45, 12.84),   # "okay"
    (16.1, 16.62),    # "aa, ni"
    (18.82, 20.45),   # "okay, aa"
    (21.18, 21.5),    # "kat" berulang
    (22.05, 23.1),    # "aa, tekan" (ulang)
    (24.08, 24.55),   # "okay"
    (29.3, 29.5),     # jeda
    (34.02, 35.17),   # "okay, aa"
    (37.58, 38.17),   # jeda
    (41.6, 42.12),    # "aa ni"
    (43.13, 43.36),   # jeda
]
SRC_END = 46.65
TAIL = 1.2
AUDIO_END = 46.08     # selepas "kuning" (tiada "ni" berasingan)

# --- overlay, masa ikut video SELEPAS dipotong (cutd.json, whisper -dtw)
END = 35.16
CAPTION_Y = 655
CAPTIONS = [
    (0.91, [("Massage", 0.12, "box"), ("gun,", 0.30, "")]),
    (2.24, [("warna", 0.91, ""), ("merah", 1.29, "serif"), ("pun", 1.74, ""), ("ada,", 1.95, "")]),
    (3.40, [("warna", 2.24, ""), ("hijau", 2.59, "serif"), ("pun", 3.00, ""), ("ada.", 3.18, "")]),
    (5.05, [("Kepala", 3.40, ""), ("dia", 3.95, ""), ("satu,", 4.23, "box")]),
    (6.36, [("dua,", 5.05, "box"), ("tiga,", 5.51, "box"), ("empat", 6.04, "box")]),
    (8.24, [("kepala,", 6.36, ""), ("ayam", 7.35, ""), ("cabang.", 7.55, "serif")]),
    (8.91, [("Balik", 8.24, ""), ("kerja,", 8.52, "")]),
    (9.96, [("lenguh-lenguh,", 8.91, "box")]),
    (10.48, [("penat-penat,", 9.96, "")]),
    (11.19, [("sakit", 10.48, ""), ("otot.", 10.79, "serif")]),
    (12.48, [("Buat", 11.19, ""), ("sendiri", 11.48, "box"), ("saja.", 12.09, "")]),
    (13.59, [("Tekan", 12.48, ""), ("kat", 13.01, ""), ("sini,", 13.14, "")]),
    (14.72, [("tekan", 13.59, ""), ("kat", 13.86, ""), ("bahu.", 14.11, "box")]),
    (15.76, [("Sangat", 14.72, ""), ("selesa.", 15.00, "serif")]),
    (16.95, [("Dia", 15.76, ""), ("ada", 15.95, ""), ("enam", 16.21, "box"), ("kelajuan.", 16.41, "")]),
    (18.60, [("Ini", 16.95, ""), ("baru", 17.14, ""), ("kelajuan", 17.50, ""), ("pertama.", 18.00, "serif")]),
    (19.70, [("Tengok,", 18.60, ""), ("dia", 18.96, ""), ("ada", 19.14, ""), ("vibrate", 19.32, "box")]),
    (20.52, [("dia", 19.70, ""), ("kat", 19.86, ""), ("sini.", 20.04, "")]),
    (21.36, [("Kelajuan", 20.52, ""), ("kedua,", 21.05, "box")]),
    (22.28, [("kelajuan", 21.36, ""), ("ketiga,", 21.78, "box")]),
    (23.08, [("kelajuan", 22.28, ""), ("keempat,", 22.76, "box")]),
    (24.11, [("kelajuan", 23.08, ""), ("kelima,", 23.56, "box")]),
    (24.96, [("kelajuan", 24.11, ""), ("keenam.", 24.52, "serif")]),
    (26.12, [("Lenguh-lenguh", 24.96, "box"), ("otot,", 25.86, "")]),
    (27.40, [("sakit-sakit", 26.12, ""), ("badan,", 26.83, "box")]),
    (28.46, [("sakit", 27.40, ""), ("leher,", 27.91, "serif")]),
    (29.40, [("lepas", 28.52, ""), ("drive", 28.81, ""), ("kereta", 29.06, "box")]),
    (30.26, [("jauh-jauh,", 29.40, "")]),
    (30.95, [("itu", 30.26, ""), ("penat-penat.", 30.46, "box")]),
    (31.91, [("Sangat", 30.95, ""), ("selesa.", 31.42, "serif")]),
    (32.78, [("Berminat", 31.91, ""), ("dengan", 32.44, "")]),
    (33.38, [("massage", 32.78, "box"), ("gun,", 33.03, "")]),
    (34.79, [("dapatkan", 33.38, ""), ("di", 33.86, ""), ("beg kuning.", 33.97, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **massage gun**", x=350, y=1250)  # bawah produk (dipegang paras dada)
CARDS = [
    dict(kind="check", start=0.91, end=3.40, kicker="PILIHAN", title="Dua *warna*",
         items=[("Warna merah", 1.29), ("Warna hijau", 2.59)]),
    dict(kind="icon", start=3.40, end=8.24, kicker="01 · KEPALA", title="4 *kepala*", icon="star"),
    dict(kind="check", start=8.24, end=12.48, kicker="02 · BALIK KERJA", title="Lenguh & *penat*",
         items=[("Lenguh-lenguh", 8.91), ("Penat-penat", 9.96), ("Sakit otot", 10.48)]),
    dict(kind="check", start=12.48, end=15.76, kicker="03 · BUAT SENDIRI", title="Tekan *sendiri*",
         items=[("Tekan kat sini", 12.48), ("Tekan kat bahu", 13.59), ("Sangat selesa", 14.72)]),
    dict(kind="check", start=15.76, end=24.96, kicker="04 · KELAJUAN", title="6 *kelajuan*",
         items=[("Enam kelajuan", 16.21), ("Ada vibrate", 19.32), ("Kelajuan 1 – 6", 24.52)]),
    dict(kind="check", start=24.96, end=28.46, kicker="05 · SESUAI", title="Pelbagai *sakit*",
         items=[("Lenguh otot", 24.96), ("Sakit-sakit badan", 26.12), ("Sakit leher", 27.40)]),
    dict(kind="icon", start=28.46, end=31.91, kicker="SELESA", title="Sangat *selesa*", icon="heart"),
]
RAIL = dict(start=3.40, end=28.46, steps=[(3.40, "4 kepala"), (8.24, "Lenguh"), (12.48, "Sendiri"),
                                         (15.76, "6 kelajuan"), (24.96, "Sakit")])
CTA = dict(start=31.91, button_at=33.03, button="Tekan *beg kuning*",
           items=["4 kepala urut", "6 kelajuan + vibrate", "Merah & hijau"])
