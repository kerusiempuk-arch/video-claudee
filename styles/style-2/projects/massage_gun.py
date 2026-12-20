# Massage gun (Drive 1eb_qx9ORyN1PzYbIxT3LFR6_Ft_6ZPyi) — style 2
# Bina: python3 -I styles/style-2/build.py work/v1eb/raw.mp4 styles/style-2/projects/massage_gun.py work/v1eb/hf

# --- potongan, masa ikut video ASAL. Latar bising (hutan/angin, lantai bunyi ~-38 dB) → potongan senyap auto
# dimatikan (SILENCE_DB -60); jeda dipotong terus di sini ikut pulau suara (clean16.wav), ~0.12 s pad.
SILENCE_DB = -60
REMOVE = [
    (0.0, 0.62),      # senyap awal
    (1.62, 2.04),     # "aa"
    (4.45, 4.86),     # jeda + "okay"
    (5.82, 6.88), (7.5, 8.93), (9.58, 10.42),   # jeda panjang semasa kira kepala (tukar kepala)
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
END = 34.80
CAPTION_Y = 655
CAPTIONS = [
    (0.91, [("Massage", 0.12, "box"), ("gun,", 0.30, "")]),
    (2.24, [("warna", 0.91, ""), ("merah", 1.29, "serif"), ("pun", 1.74, ""), ("ada,", 1.95, "")]),
    (3.40, [("warna", 2.24, ""), ("hijau", 2.59, "serif"), ("pun", 3.00, ""), ("ada.", 3.18, "")]),
    (4.69, [("Kepala", 3.40, ""), ("dia", 3.95, ""), ("satu,", 4.23, "box")]),
    (6.00, [("dua,", 4.69, "box"), ("tiga,", 5.15, "box"), ("empat", 5.68, "box")]),
    (7.88, [("kepala,", 6.00, ""), ("ayam", 6.99, ""), ("cabang.", 7.19, "serif")]),
    (8.55, [("Balik", 7.88, ""), ("kerja,", 8.16, "")]),
    (9.60, [("lenguh-lenguh,", 8.55, "box")]),
    (10.12, [("penat-penat,", 9.60, "")]),
    (10.83, [("sakit", 10.12, ""), ("otot.", 10.43, "serif")]),
    (12.12, [("Buat", 10.83, ""), ("sendiri", 11.12, "box"), ("saja.", 11.73, "")]),
    (13.23, [("Tekan", 12.12, ""), ("kat", 12.65, ""), ("sini,", 12.78, "")]),
    (14.36, [("tekan", 13.23, ""), ("kat", 13.50, ""), ("bahu.", 13.75, "box")]),
    (15.40, [("Sangat", 14.36, ""), ("selesa.", 14.64, "serif")]),
    (16.59, [("Dia", 15.40, ""), ("ada", 15.59, ""), ("enam", 15.85, "box"), ("kelajuan.", 16.05, "")]),
    (18.24, [("Ini", 16.59, ""), ("baru", 16.78, ""), ("kelajuan", 17.14, ""), ("pertama.", 17.64, "serif")]),
    (19.34, [("Tengok,", 18.24, ""), ("dia", 18.60, ""), ("ada", 18.78, ""), ("vibrate", 18.96, "box")]),
    (20.16, [("dia", 19.34, ""), ("kat", 19.50, ""), ("sini.", 19.68, "")]),
    (21.00, [("Kelajuan", 20.16, ""), ("kedua,", 20.69, "box")]),
    (21.92, [("kelajuan", 21.00, ""), ("ketiga,", 21.42, "box")]),
    (22.72, [("kelajuan", 21.92, ""), ("keempat,", 22.40, "box")]),
    (23.75, [("kelajuan", 22.72, ""), ("kelima,", 23.20, "box")]),
    (24.60, [("kelajuan", 23.75, ""), ("keenam.", 24.16, "serif")]),
    (25.76, [("Lenguh-lenguh", 24.60, "box"), ("otot,", 25.50, "")]),
    (27.04, [("sakit-sakit", 25.76, ""), ("badan,", 26.47, "box")]),
    (28.10, [("sakit", 27.04, ""), ("leher,", 27.55, "serif")]),
    (29.04, [("lepas", 28.16, ""), ("drive", 28.45, ""), ("kereta", 28.70, "box")]),
    (29.90, [("jauh-jauh,", 29.04, "")]),
    (30.59, [("itu", 29.90, ""), ("penat-penat.", 30.10, "box")]),
    (31.55, [("Sangat", 30.59, ""), ("selesa.", 31.06, "serif")]),
    (32.42, [("Berminat", 31.55, ""), ("dengan", 32.08, "")]),
    (33.02, [("massage", 32.42, "box"), ("gun,", 32.67, "")]),
    (34.43, [("dapatkan", 33.02, ""), ("di", 33.50, ""), ("beg kuning.", 33.61, "serif")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **massage gun**", x=350, y=1250)  # bawah produk (dipegang paras dada)
CARDS = [
    dict(kind="check", start=0.91, end=3.40, kicker="PILIHAN", title="Dua *warna*",
         items=[("Warna merah", 1.29), ("Warna hijau", 2.59)]),
    dict(kind="icon", start=3.40, end=7.88, kicker="01 · KEPALA", title="4 *kepala*", icon="star"),
    dict(kind="check", start=7.88, end=12.12, kicker="02 · BALIK KERJA", title="Lenguh & *penat*",
         items=[("Lenguh-lenguh", 8.55), ("Penat-penat", 9.60), ("Sakit otot", 10.12)]),
    dict(kind="check", start=12.12, end=15.40, kicker="03 · BUAT SENDIRI", title="Tekan *sendiri*",
         items=[("Tekan kat sini", 12.12), ("Tekan kat bahu", 13.23), ("Sangat selesa", 14.36)]),
    dict(kind="check", start=15.40, end=24.60, kicker="04 · KELAJUAN", title="6 *kelajuan*",
         items=[("Enam kelajuan", 15.85), ("Ada vibrate", 18.96), ("Kelajuan 1 – 6", 24.16)]),
    dict(kind="check", start=24.60, end=28.10, kicker="05 · SESUAI", title="Pelbagai *sakit*",
         items=[("Lenguh otot", 24.60), ("Sakit-sakit badan", 25.76), ("Sakit leher", 27.04)]),
    dict(kind="icon", start=28.10, end=31.55, kicker="SELESA", title="Sangat *selesa*", icon="heart"),
]
RAIL = dict(start=3.40, end=28.10, steps=[(3.40, "4 kepala"), (7.88, "Lenguh"), (12.12, "Sendiri"),
                                         (15.40, "6 kelajuan"), (24.60, "Sakit")])
CTA = dict(start=31.55, button_at=32.67, button="Tekan *beg kuning*",
           items=["4 kepala urut", "6 kelajuan + vibrate", "Merah & hijau"])
