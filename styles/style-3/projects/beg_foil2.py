# Beg Aluminium Foil – simpan lauk dalam peti (Drive 1kjX4NSihsCdGvh_AC1qpbvs-RGc7pVES) — Style 3
# Produk sama dengan projects/beg_foil.py (video lain).
# Bina: python3 -I styles/style-3/build.py work/v1kjX/raw.mp4 styles/style-3/projects/beg_foil2.py work/v1kjX/hf

REMOVE = [
    (0.00, 1.17),    # "Aa, tengok. Aa" → buka terus pada "Ini bag aluminium foil"
    (4.70, 5.05),    # "tak" gagap sebelum "ayam"
    (10.89, 11.29),  # "aa" sebelum "dengan kita asingkan"
    (17.50, 18.13),  # "okay. Aa" selepas "sangat murah"
    (20.10, 21.57),  # "dia macam tu. Okey" selepas "penutup dia zip dia"
    (23.70, 25.08),  # "Dan dia ada label," ulangan pertama + hujung "-bel" (owner: "bel" saat 19; "simpan" mesti habis)
]
SRC_END = 33.43      # audio tamat pada "…beg kuning ni"
TAIL = 0.1

# Kepala di atas frame (y ~5–25 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 26.81
HEADS = [
    dict(start=0.0, end=3.53, kicker="Simpan lauk", title="Beg foil.",
         pills=[(1.0, "Aluminium foil")]),
    dict(start=3.53, end=9.37, kicker="Satu bag", title="Satu lauk.",
         pills=[(3.58, "Ayam"), (5.0, "Ikan"), (7.0, "Udang")]),
    dict(start=9.37, end=13.86, kicker="Ikut jenis", title="Asingkan.",
         pills=[(11.33, "Lebih bersih · selamat")]),
    dict(start=13.86, end=15.12, kicker="Harga", title="Sangat murah."),
    dict(start=15.12, end=19.22, kicker="Penutup dia", title="Senang.",
         pills=[(17.09, "Senang buka"), (17.8, "Senang simpan")]),
    dict(start=19.22, end=24.40, kicker="Ada label", title="Boleh tulis.",
         pills=[(20.46, "Tulis isi dalam"), (22.6, "Tarikh pembelian")]),
]
IMAGES = [  # screenshot listing owner (crop-listing.py); 2 kad pendek
    dict(src="work/v1kjX/img/l1.jpg", start=2.0, end=3.4),     # 1/9 Reusable Food Storage Bags — "bag aluminium foil, nak letak lauk"
    dict(src="work/v1kjX/img/l4c.jpg", start=22.6, end=24.0),  # 4/9 tulis pada label (bulatan Sealing/Thickened/Leak-proof dipotong) — "tarikh pembelian"
]
CTA = dict(start=24.40, text="Beli di beg kuning")   # "berminat, dapatkan di beg kuning"
# Cover: python3 -I tools/cover/make_cover.py work/v1kjX/raw.mp4 32.0 work/v1kjX/cover.png --style 3 --title "Beg Foil." \
#   --kicker "Simpan lauk · Ada label" --pills "Ayam · Ikan · Udang,Senang buka · simpan,Tulis tarikh" --pos bottom --y 700
