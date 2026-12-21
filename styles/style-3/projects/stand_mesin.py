# Pelapik / stand mesin basuh beroda boleh laras (Drive 15qYOxzg_T-V5FZ4kbrYESkDzfKbBTGiU) — Style 3 (produk sama pernah: stand_peti.py)
# Bina: python3 -I styles/style-3/build.py work/v1/raw.mp4 styles/style-3/projects/stand_mesin.py work/v1/hf

REMOVE = [
    (6.36, 10.22),   # "Okay, aa, spesial pelapik ni, ni" → buka terus pada "Saiz dia…"
    (17.00, 17.52),  # "aa" sebelum "belah belakang"
    (18.94, 19.61),  # "dia" kedua ("belakang dia, dia ada roda")
    (23.75, 24.13),  # "aa" sebelum "ada juga"
    (24.52, 25.46),  # "aa" sebelum "tapak dia yang kekal"
    (28.36, 28.82),  # "okay" sebelum "dia sangat kuat"
]
SRC_END = 37.85
TAIL = 0.1

# Kepala di bahagian atas frame → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 28.24
HEADS = [
    dict(start=0.0, end=2.6, kicker="Pelapik", title="Mesin basuh."),
    dict(start=2.6, end=6.32, kicker="Ataupun", title="Peti sejuk."),
    dict(start=6.32, end=12.56, kicker="Saiz dia", title="Boleh laras.",
         pills=[(8.18, "Panjang"), (9.03, "Pendek"), (9.71, "Lebar"), (10.59, "Ikut barang")]),
    dict(start=12.56, end=17.78, kicker="Belah belakang", title="Ada roda.",
         pills=[(15.06, "4 penjuru"), (16.38, "Pusing 360°")]),
    dict(start=17.78, end=19.96, kicker="Ada juga", title="Tapak kekal."),
    dict(start=19.96, end=22.02, kicker="Sangat", title="Kuat."),
    dict(start=22.02, end=23.67, kicker="Tampung beban", big=[(22.02, "500 kg")], sub="sampai lima ratus kilo."),
    dict(start=23.67, end=24.96, kicker="Harga", title="Sangat murah."),
]
IMAGES = []   # tiada gambar listing diberi
CTA = dict(start=24.96, text="Beli di beg kuning")
