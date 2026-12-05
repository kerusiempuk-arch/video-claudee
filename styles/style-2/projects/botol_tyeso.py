# Botol TYESO vacuum insulated (Drive 1J9L8Xm2isUfm8oyHqAbKsc4pTpy3bRvG) — video produk sahaja, TIADA SUARA.
# Owner pilih versi teks sahaja: semua fakta dari gambar listing yang owner hantar
# (24 jam sejuk / 12 jam panas, 1200/1500/2000 ML, penutup flip + butang kunci + pemegang, boot tapak).
# Bina: python3 -I styles/style-2/build.py work/v1/raw.mp4 styles/style-2/projects/botol_tyeso.py work/v1/hf

# --- potongan (masa ASAL). Tiada suara → matikan potong-senyap, buat jump cut dengan REMOVE pendek.
SILENCE_DB = -100
REMOVE = [
    (2.9, 3.3),    # pan kotak → botol
    (6.0, 6.4),
    (9.7, 10.1),
    (11.0, 11.6),  # close-up kabur
    (15.3, 15.7),
]
SRC_END = 18.80       # 18.84+ skrin hitam
TAIL = 0.0
AUDIO_END = 0.0       # bunyi bilik sahaja – bisukan semua audio asal (SFX sahaja)

# --- overlay (masa SELEPAS potong)
END = 16.60
CAPTIONS = []         # tiada suara → tiada caption karaoke (botol penuh di tengah frame)
HOOK = dict(start=0.15, end=2.7, text="review **botol TYESO**", x=330, y=860)

CARDS = [
    dict(kind="check", start=0.40, end=4.60, kicker="01 · TAHAN SUHU", title="Vacuum *insulated*",
         items=[("Sejuk sampai 24 jam", 1.30), ("Panas sampai 12 jam", 2.40)]),
    dict(kind="check", start=4.60, end=8.90, kicker="02 · PENUTUP", title="Flip & *kunci*",
         items=[("Penutup flip", 5.30), ("Butang kunci", 6.20), ("Ada pemegang", 7.10)]),
    dict(kind="icon", start=8.90, end=11.40, kicker="03 · TAPAK", title="Ada *boot* pelindung", icon="shield"),
    dict(kind="chips", start=11.40, end=13.70, kicker="04 · PILIHAN", title="5 warna & *3 saiz*",
         chips=["1200ML", "1500ML", "2000ML"], chips_at=11.80,
         colors=["#2B2D30", "#C9CCCF", "#7F9BE0", "#B9A6F0", "#EBCFCF"], colors_at=12.50),  # hitam, kelabu, biru, ungu, pink (screenshot owner)
]
RAIL = dict(start=0.40, end=13.70, steps=[(0.40, "Suhu"), (4.60, "Penutup"), (8.90, "Tapak"), (11.40, "Pilihan")])
CTA = dict(start=13.70, button_at=14.40, button="Tekan *beg kuning*",
           items=["Sejuk 24 jam, panas 12 jam", "Penutup flip berkunci", "5 warna · 1200 / 1500 / 2000 ML"])
EXTRA_SFX = [(0.40, "whoosh-short", 0.3)]
