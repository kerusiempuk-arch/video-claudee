# Fail Zip A4 (Drive 1vFhHXdg3iMClVQ_3xOjWOLx5hPoklAP6) — Style 3
# Bina: python3 -I styles/style-3/build.py work/v1vF/raw.mp4 styles/style-3/projects/fail_zip.py work/v1vF/hf

REMOVE = [
    (2.82, 3.19),    # "aa"
    (6.60, 7.03),    # "aa"
    (8.50, 9.20),    # "barang," (gagap — kekal "letak barang penting")
    (12.50, 13.98),  # "apa-apa, atau apa," (ulangan — kekal "atau apa-apa kertas kerja")
    (15.05, 15.78),  # "okey, aa"
    (21.95, 26.30),  # senyap + "okey, nak tutup" (ulangan) + "eh"
]
SRC_END = 32.65
TAIL = 0.1

# Kepala di bahagian atas frame (y ~15–40 %) → tajuk, CTA & gradien di BAWAH.
POSITION = "bottom"

END = 21.89
HEADS = [
    dict(start=0.0, end=2.2, kicker="Saiz A4", title="Fail Zip."),
    dict(start=2.2, end=7.25, kicker="Kalis air", title="Waterproof.",
         pills=[(3.6, "Plastik"), (4.79, "Hujan tak basah"), (5.81, "Susah nak koyak")]),
    dict(start=7.25, end=10.95, kicker="Simpan", title="Barang penting.",
         pills=[(8.11, "Nota"), (8.62, "Dokumen"), (9.6, "Kertas kerja")]),
    dict(start=10.95, end=15.95, kicker="Zip · bertali", title="Senang guna.",
         pills=[(11.94, "Siap ada tali"), (13.40, "Senang buka"), (14.69, "Senang tutup")]),
    dict(start=15.95, end=18.0, kicker="Harga", title="Sangat murah."),
]
IMAGES = []   # tiada gambar listing diberi
CTA = dict(start=18.0, text="Beli di beg kuning")
