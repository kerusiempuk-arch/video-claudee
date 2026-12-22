# Atap nipah tiruan / hiasan (Drive 1P6cErCPKYwy6-lXZOD49bUIDtF3YLdan)
# Produk sama pernah diedit: styles/style-3/projects/atapnipah.py (video lain)
REMOVE = [  # bunyi angin luar rumah → jeda dibuang manual (ikut RMS)
    (0.00, 0.38),
    (2.82, 4.05),    # jeda + "okay"
    (6.72, 8.67),    # "ok pusing sampai ke hujung sana" (arahan kamera, ulangan)
    (9.50, 9.77),
    (11.62, 12.27),  # "okay"
    (13.32, 13.62),
    (14.72, 14.92),
    (16.36, 16.71),
    (17.53, 17.76),
    (18.53, 18.77),
    (20.09, 20.46),
    (21.13, 21.37),
    (22.18, 23.57),  # "okay, nah"
    (23.89, 24.88),
    (25.46, 25.77),
    (26.79, 26.96),
    (27.69, 28.06),
    (28.90, 29.52),
    (30.82, 30.97),
]
SILENCE_DB = -80      # auto dimatikan – potongan manual sahaja (auto potong "A" dalam "Atap")
TAIL = 0.7
PUNCH_Y = 0.25

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 22.24
HEAD_Y = 1480         # baju hijau lime di dada + kepala di atas frame → tajuk di bawah produk (atas rumput/jeans)
LABEL_Y = 46
CAPTION_Y = 1640
PHOTO = dict(at=6.3, crop=(0, 660, 920, 700))
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # "anjung ti..." (13.0–13.8) tak jelas → tiada kapsyen
    (1.30, [("Atap", 0.00, False), ("hiasan", 0.46, True)]),
    (2.50, [("Dia", 1.42, False), ("plastik", 1.58, True), ("saja", 2.12, False)]),
    (3.95, [("Panjang", 2.60, True), ("dia", 3.00, False), ("sini", 3.36, False)]),
    (5.08, [("sampai", 4.14, False), ("ke", 4.36, False), ("hujung", 4.48, True), ("sana", 4.76, False)]),
    (5.93, [("3", 5.24, True), ("meter", 5.46, True)]),
    (6.80, [("Lebar", 6.08, False), ("dia", 6.42, False)]),
    (7.78, [("0.5", 6.86, True), ("meter", 7.34, True)]),
    (8.82, [("Nak", 7.90, False), ("buat", 8.18, False), ("hiasan", 8.36, True)]),
    (9.92, [("Gantung", 9.00, False), ("pada", 9.30, False), ("pagar", 9.54, True)]),
    (11.36, [("Gantung", 10.20, False), ("pada", 10.54, False), ("gazebo", 10.78, True)]),
    (12.95, [("Gantung", 11.42, False), ("pada", 11.96, False), ("anjung", 12.26, True), ("rumah", 12.64, True)]),
    (14.93, [("ataupun", 13.80, False), ("dalam", 14.40, False), ("rumah", 14.66, True)]),
    (15.76, [("Sangat", 15.02, False), ("sesuai", 15.34, True)]),
    (16.08, [("Tengok", 15.80, False)]),
    (17.68, [("warna", 16.12, True), ("dia", 16.48, False), ("seakan-akan", 16.76, False)]),
    (18.40, [("atap", 17.70, True), ("nipah", 18.00, True)]),
]
HOOK = dict(end=2.50, x=40, y=1290, kicker="Atap nipah tiruan", title="Hiasan.", title_at=0.30,
            sub=[(G(("Dia ", False), ("plastik", True), (" saja.", False)), 1.42)])
LABELS = [
    (2.60, 5.08, "panjang dia"),
    (9.00, 14.90, "gantung pada"),
]
HEADLINES = [
    (2.60, 4.08, G(("Panjang ", True), ("dia?", False))),
    (4.14, 5.10, G(("Sampai ", False), ("hujung.", True))),
    (9.10, 9.93, G(("Pagar", True), (" ✓", False))),
    (10.20, 11.38, G(("Gazebo", True), (" ✓", False))),
    (11.50, 13.72, G(("Anjung ", False), ("rumah", True), (" ✓", False))),
    (13.82, 14.95, G(("Dalam ", False), ("rumah", True), (" ✓", False))),
    (15.00, 15.78, G(("Sangat ", False), ("sesuai.", True))),
    (16.70, 18.40, G(("Macam ", False), ("atap nipah.", True))),
]
PANELS = [
    dict(start=5.11, end=8.84, label="spesifikasi", title=("Saiz", "dia."),
         items=[(5.40, "01", G(("Panjang ", False), ("3 meter", True))), (6.70, "02", G(("Lebar ", False), ("0.5 meter", True))),
                (8.20, "03", "Untuk hiasan")]),
]
CTA = dict(at=18.42, y=1270, kicker="NAK BUAT HIASAN", name=[G(("Atap Nipah", False)), G(("Tiruan", True))],
           desc=G(("Panjang 3 meter. ", False), ("Lebar 0.5 meter", True), (".", False)), button="Tekan beg kuning", button_at=18.95)
COVERS = [  # at = masa ASAL
    dict(at=25.7, y=1290, label="hiasan rumah", kicker="Panjang 3 meter", name=[G(("Atap Nipah", False)), G(("Tiruan", True))],
         points=[G(("Plastik · ", False), ("lebar 0.5 meter", True))]),
    dict(at=7.0, y=1290, label="hiasan", kicker="Nak buat hiasan", name=[G(("Atap Nipah", False)), G(("Tiruan", True))],
         points=[G(("Pagar · gazebo · ", False), ("anjung rumah", True))]),
]
