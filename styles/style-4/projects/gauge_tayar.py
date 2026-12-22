# Gauge Tayar – kepala isi angin + meter (Drive 1CyhLuO8_rf_sGH6W5lQ0dxlfPSjC0qDd)
REMOVE = [
    (0.00, 0.54),
    (3.52, 4.08),    # "okey"
    (6.52, 7.98),    # "okey" + bunyi
    (16.72, 17.62),  # "okey"
    (24.02, 24.80),  # "okey"
]
TAIL = 0.9
PUNCH_Y = 0.25
END = 28.77
HEAD_Y = 720          # kepala di atas frame, produk di pinggang → tajuk di dada; PUTIH sahaja (baju hijau – aksen hijau hilang)
CAPTION_Y = 1640
LABEL_Y = 46
PHOTO = dict(at=3.0, crop=(100, 440, 980, 735))   # hos + klip + meter penuh
G = lambda *p: list(p)
CAPTIONS = [
    (1.30, [("Gauge,", 0.04, True)]),
    (2.12, [("kepala", 1.30, False), ("untuk", 1.74, False), ("nak", 2.00, False)]),
    (2.78, [("isi", 2.12, False), ("angin.", 2.34, True)]),
    (3.74, [("Tengok,", 2.82, False), ("siap", 3.04, False), ("ada", 3.22, False), ("meter", 3.40, True)]),
    (4.50, [("lagi", 3.74, False), ("kat", 3.92, False), ("sini.", 4.06, False)]),
    (5.24, [("PSI.", 4.68, True)]),
    (6.50, [("Ini", 5.36, False), ("heavy", 5.72, True), ("duty.", 6.00, True)]),
    (7.96, [("Nak", 6.60, False), ("pump", 6.78, False), ("tayar", 7.04, False), ("kereta,", 7.32, True)]),
    (8.90, [("tayar", 8.12, False), ("lori,", 8.42, True)]),
    (10.10, [("tayar", 8.98, False), ("kenderaan", 9.34, True), ("berat,", 9.80, True)]),
    (11.40, [("basikal,", 10.16, True), ("motor.", 10.88, True)]),
    (12.35, [("Semua", 11.62, False), ("boleh.", 11.86, True)]),
    (13.40, [("Heavy", 12.50, True), ("duty.", 12.76, True)]),
    (14.82, [("Ini", 13.52, False), ("kita", 13.64, False), ("sambung", 13.90, True), ("saja", 14.36, False)]),
    (16.20, [("bahagian", 14.82, False), ("ini.", 15.86, False)]),
    # "pocah/punca angin" (16.2–16.9) – Whisper tak pasti: tiada kapsyen
    (17.88, [("Ini", 17.06, False), ("kita", 17.12, False), ("tekan", 17.30, True), ("saja", 17.64, False)]),
    (18.40, [("kat", 17.88, False), ("sini.", 18.04, False)]),
    (19.66, [("Kat", 18.78, False), ("hujung", 19.20, False), ("pun", 19.54, False)]),
    (20.16, [("dia", 19.66, False), ("ada", 19.80, False), ("klip,", 19.92, True)]),
    (21.10, [("dia", 20.16, False), ("senang.", 20.58, True)]),
    (21.80, [("Dan", 21.12, False), ("jadinya,", 21.20, False)]),
    (23.50, [("angin", 21.94, False), ("tak", 22.60, False), ("terkeluar.", 22.82, True)]),
]
HOOK = dict(end=2.78, x=40, y=640, kicker="Isi angin tayar", title="Gauge.", title_at=0.04,
            sub=[(G(("Kepala untuk ", False)), 1.30), (G(("isi angin", True)), 2.12)])
LABELS = [
    (2.90, 5.24, "meter psi"),
    (13.45, 18.40, "cara guna"),
    (18.78, 23.50, "hujung klip"),
]
HEADLINES = [  # close-up PSI: tiada tajuk (tutup meter), pil label + kapsyen sahaja
    (3.04, 4.60, G(("Siap ada ", False), ("meter.", False))),
    (5.36, 6.50, G(("Heavy ", False), ("duty.", False))),
    (13.52, 16.20, G(("Sambung ", False), ("saja.", False))),
    (17.12, 18.45, G(("Tekan ", False), ("saja.", False))),
    (19.20, 21.05, G(("Ada ", False), ("klip.", False))),
    (21.94, 23.50, G(("Tak ", False), ("terkeluar.", False))),
]
PANELS = [
    dict(start=6.55, end=13.40, label="pump tayar", title=("Semua", "boleh."),
         items=[(7.32, "01", "Tayar kereta"), (8.42, "02", "Tayar lori"), (9.34, "03", "Kenderaan berat"),
                (10.16, "04", "Basikal"), (10.88, "05", "Motor")]),
]
CTA = dict(at=23.60, y=1150, kicker="HEAVY DUTY", name=[G(("Gauge", False)), G(("Tayar", True))],
           desc=G(("Siap meter PSI. ", False), ("Hujung klip", True), (".", False)), button="Tekan beg kuning", button_at=25.3)
COVERS = [
    dict(at=8.5, y=1180, label="isi angin tayar", kicker="Heavy duty", name=[G(("Gauge", False)), G(("Tayar", True))],
         points=[G(("Siap ", False), ("meter PSI", True)), G(("Hujung ", False), ("klip", True))]),
    dict(at=3.0, label="gauge tayar", kicker="Siap meter PSI", name=[G(("Gauge", False)), G(("Tayar", True))],
         points=[G(("Kereta, lori, ", False), ("motor", True))]),
]
