# Pelapik / stand mesin basuh beroda boleh laras (Drive 15qYOxzg_T-V5FZ4kbrYESkDzfKbBTGiU) — Style 3 (produk sama pernah: stand_peti.py)
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/stand_mesin.py work/v1/hf

REMOVE = [
    (6.36, 10.22),   # "Okay, aa, spesial pelapik ni, ni" → buka terus pada "Saiz dia…"
    (17.00, 18.07),  # "aa, belah ba…" (cubaan pertama) sebelum "belah belakang dia" — owner minta buang
    (18.94, 19.61),  # "dia" kedua ("belakang dia, dia ada roda")
    (23.75, 24.13),  # "aa" sebelum "ada juga"
    (24.52, 25.46),  # "aa" sebelum "tapak dia yang kekal"
    (28.36, 28.82),  # "okay" sebelum "dia sangat kuat"
]
SRC_END = 37.85
TAIL = 0.1

# Kepala di bahagian atas frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 27.69
HEADS = [
    dict(start=0.0, end=2.6, kicker="Pelapik", title="Mesin basuh."),
    dict(start=2.6, end=6.32, kicker="Ataupun", title="Peti sejuk."),
    dict(start=6.32, end=12.56, kicker="Saiz dia", title="Boleh laras.",
         pills=[(8.18, "Panjang"), (9.03, "Pendek"), (9.71, "Lebar"), (10.59, "Ikut barang")]),
    dict(start=12.56, end=17.73, kicker="Belah belakang", title="Ada roda.",
         pills=[(14.29, "4 penjuru"), (15.84, "Pusing 360°")]),
    dict(start=17.73, end=19.95, kicker="Ada juga", title="Tapak kekal."),
    dict(start=19.95, end=21.55, kicker="Sangat", title="Kuat."),
    dict(start=21.55, end=23.33, kicker="Tampung beban", big=[(21.55, "500 kg")], sub="sampai lima ratus kilo."),
    dict(start=23.33, end=24.48, kicker="Harga", title="Sangat murah."),
]
IMAGES = []   # tiada gambar listing diberi
CTA = dict(start=24.48, text="Beli di beg kuning")
# Cover: python3 -I tools/cover/make_cover.py work/v1/raw.mp4 37.3 work/v1/cover.png --style 3 --title "Pelapik Mesin." \
#   --kicker "Mesin basuh · Peti sejuk" --pills "Boleh laras,Roda 360°,Tampung 500 kg" --pos bottom --y 520
