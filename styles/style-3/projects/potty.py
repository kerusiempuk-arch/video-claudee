# Potty toilet / kerusi tandas mudah alih (Drive 176nTAnz3XZuBRK0JaiZScJMrfdARl93G) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/potty.py work/v1/hf

REMOVE = [
    (0.98, 1.42),    # "okey"
    (6.80, 7.22),    # "aa"
    (9.32, 10.05),   # "okey"
    (12.20, 13.76),  # "nak guna, nak," (ulangan / tak habis)
    (16.55, 19.49),  # "okey" + "aa, nah"
    (21.76, 22.04),  # "tempat" (gagap: "dan tempat, tempat letak tisu")
    (23.68, 23.96),  # "aa"
    (25.30, 26.42),  # "susah nak," (ulangan pertama)
]
SRC_END = 33.35
TAIL = 0.1

# Kepala di bahagian atas frame (y ~5–25 %), produk di paras pinggang → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 24.22
HEADS = [
    dict(start=0.0, end=6.32, kicker="Potty toilet", title="Untuk siapa.",
         pills=[(1.68, "Orang uzur"), (2.86, "Orang tua"), (3.60, "Sakit lutut"),
                (4.39, "Ibu mengandung"), (5.47, "Baru bersalin")]),
    dict(start=6.32, end=8.73, kicker="Dalam ni", title="Ada baldi."),
    dict(start=8.73, end=13.16, kicker="Baldi", title="Ikut suka.",
         pills=[(9.05, "Nak guna · boleh"), (9.92, "Tak guna · boleh"), (11.89, "Sarung plastik · senang")]),
    dict(start=13.16, end=17.08, kicker="Dia ada", title="Lengkap.",
         pills=[(13.52, "Tempat tangan"), (14.72, "Tempat sandar"), (15.62, "Tempat letak tisu")]),
    dict(start=17.08, end=19.92, kicker="Selamat", title="Anti-slip.", pills=[(18.30, "Susah licin")]),
]
IMAGES = []   # tiada gambar produk diberi
# CTA mula pada "boleh bawa ke mana-mana" supaya butang >= 2 s (footage tamat terus selepas "beg kuning ni")
CTA = dict(start=19.92, text="Beli di beg kuning")
