# Beg aluminium foil simpan lauk & sayur (Drive 100UFTtzPwf0_Wadv202mGpt2wxwAJByn) — Style 1. Contoh lengkap: styles/style-1/projects/boxer.py. Bina: python3 -I styles/style-1/build.py <raw.mp4> <fail ini> <work_dir>
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    (9.08, 9.85),    # "okay"
    (14.90, 15.28),  # "aa"
    (15.85, 19.25),  # "tak payah tunjuklah, dah tak ada" + "okay"
    (21.50, 21.80),  # "okay"
    (24.75, 25.48),  # "eee" (jenis… dipanjangkan)
]
SRC_END = 31.70        # potong TERUS selepas perkataan terakhir CTA ("… beg kuning") — owner tak mahu hujung senyap (atau orang keluar frame / kamera jatuh)
TAIL = 0.0            # tiada hujung senyap selepas "beg kuning" (owner, video sekop)
PUNCH_Y = 0.4         # punch-in fokus ke atas (muka); tiada muka (tangan + produk) → 0.5

# ---------- overlay (build.py) – masa ikut video SELEPAS dipotong
END = 25.20
CAPTION_Y = 740       # berdiri + kerap tunduk lihat produk (kapsyen 680 kena dagu)
CARD_Y = 1420       # kad hook rendah supaya produk tak tertutup
ZOOM = 0.04
# CAPTION_ACCENT = (255, 212, 59, 255)   # paksa warna; default auto: baju/latar biru → kuning
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#                     # bilik dinding kuning (auto pudar) -> {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}
#                     # malam + orang disuluh lampu (muka terlalu putih) -> {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}
# SFX_WHOOSH = "drop"  # ganti whoosh dengan titisan air (produk air / dapur / mesin basuh)
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

CAPTIONS = [
    (1.70, [("Nak", 0.00, False), ("simpan", 0.82, False), ("sayur", 1.10, True)]),
    (2.62, [("nak", 1.74, False), ("simpan", 1.84, False), ("lauk", 2.18, True)]),
    (4.40, [("supaya", 2.64, False), ("lebih", 3.64, False), ("lama", 3.94, True)]),
    (5.48, [("lebih", 4.90, False), ("selamat", 5.04, True)]),
    (6.30, [("lebih", 5.52, False), ("bersih", 5.68, True)]),
    (7.06, [("Saya", 6.48, False), ("pakai", 6.78, False)]),
    (7.54, [("beg", 7.08, False), ("ini", 7.24, False)]),
    (8.02, [("Ini", 7.56, False), ("beg", 7.82, False)]),
    (9.06, [("aluminium", 8.04, True), ("foil", 8.52, True)]),
    (9.88, [("Nah", 9.12, False), ("tengok", 9.34, False)]),
    (10.36, [("Ini", 9.90, False), ("di sini", 10.14, False)]),
    (11.60, [("aku", 10.38, False), ("letak", 10.62, False), ("lauk", 10.88, True)]),
    (12.54, [("Belah", 11.66, False), ("bawah", 11.84, False), ("ni", 12.28, False)]),
    (13.40, [("ada", 12.56, False), ("lagi", 12.84, True)]),
    (14.10, [("dalam", 13.46, False), ("tu", 13.78, False)]),
    (14.76, [("belah", 14.14, False), ("bawah", 14.32, False), ("ni", 14.66, False)]),
    (15.32, [("ada", 14.78, False), ("lagi", 14.96, False)]),
    (16.60, [("untuk", 15.34, False), ("sayur", 15.64, True)]),
    (17.18, [("Dengan", 16.72, False), ("kita", 16.94, False)]),
    (18.02, [("asingkan", 17.20, True)]),
    (20.40, [("setiap", 18.04, False), ("jenis", 18.44, False), ("makanan", 19.34, True)]),
    (21.74, [("lauk", 20.62, False), ("akan", 21.00, False), ("jadi", 21.52, False)]),
    (22.88, [("lebih", 21.76, False), ("selamat", 21.98, True)]),
    (23.82, [("Ada", 22.90, False), ("pelbagai", 23.00, False), ("saiz", 23.32, True)]),
    (24.38, [("Berminat", 23.84, False)]),
    (25.20, [("klik", 24.40, False), ("beg", 24.66, True), ("kuning", 24.78, True)]),
]
HOOK = dict(end=6.30, y=100, kicker="beg aluminium", title="foil",
            options=[("Lebih lama", "01"), ("Lebih selamat", "02"), ("Lebih bersih", "03")],
            select_at=[3.64, 4.90, 5.52])
SECTIONS = [
    (6.30, 16.66, "kelebihan", "1 / 2", "simpan lauk & sayur"),
    (16.66, 23.84, "kelebihan", "2 / 2", "asing ikut jenis"),
]
STICKERS = [
    (8.04, 16.60, "aluminium foil ✓", 50, 260, 2.0),
    (10.88, 16.60, "lauk ✓", 80, 340, -1.5),
    (15.64, 16.60, "sayur ✓", 110, 420, 1.5),
    (18.44, 23.80, "asing ikut jenis ✓", 700, 260, 2.0),
    (21.98, 23.80, "lebih selamat ✓", 720, 340, -1.5),
    (23.00, 23.80, "pelbagai saiz ✓", 740, 420, 1.5),
]
CIRCLES = []
COVERS = [
    dict(at=31.0, name="Beg Aluminium Foil", points=["Simpan lauk", "Simpan sayur", "Pelbagai saiz"], text_up=-600),
    dict(at=29.5, name="Beg Aluminium Foil", points=["Lebih lama", "Lebih selamat", "Lebih bersih"], text_up=-600),
]
PHOTOS = [  # screenshot listing owner (asal/ = penuh); pop bila ayat sepadan disebut
    (0.90, 2.62, "beg_foil_assets/beg_sayur_daging.jpg", 560, 830, 460, 2.5),       # "simpan sayur… simpan lauk"
    (2.64, 4.40, "beg_foil_assets/lobak_sebelum_selepas.jpg", 560, 830, 420, -2.5), # "supaya lebih lama"
    (8.04, 9.88, "beg_foil_assets/tangan_pegang_beg.jpg", 560, 830, 460, 2.5),     # "aluminium foil"
    (17.20, 20.40, "beg_foil_assets/tulis_label.jpg", 560, 830, 460, -2.5),        # "asingkan setiap jenis makanan"
    (22.90, 23.84, "beg_foil_assets/dua_saiz.jpg", 560, 830, 440, 2.5),            # "ada pelbagai saiz"
]
BIG_WORDS = []
YELLOW = (255, 200, 40, 255)
CTA = dict(title="selamat", title_at=23.84, title_y=200, card_at=24.0, card_y=1460,
           card_label="Beg Aluminium Foil", name="Beg Aluminium Foil",
           tags="simpan lauk · sayur · pelbagai saiz",
           button="Tekan beg kuning ↓", button_color=YELLOW, button_text_color=(22, 22, 26, 255))
