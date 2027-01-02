# <Nama produk> (Drive <ID>) — salin fail ni, isi ikut video. Contoh lengkap: styles/style-2/projects/boxer.py
# Bina: python3 -I styles/style-2/build.py <raw.mp4> <fail ini> <work_dir>   (--plan / --cut-audio <wav>)

# Nama / cop sekolah / alamat / tulisan tangan pada barang yang dipegang → kaburkan dulu: scripts/blur-doc.py → raw_blur.mp4 (contoh fail_butang_blur.json)

# --- potongan (build.py), masa ikut video ASAL. Senyap > 0.3 s dipotong automatik (PAD 0.15 → jeda tinggal ~0.3 s).
REMOVE = [
    # "okey" rapat lepas perkataan ("lelaki, okey"): "-ki" bersambung dengan "o-" – semak spektrogram, potong LEPAS suku kata akhir, tinggal ~0.15 s jeda (contoh boxer_corak2.py)
    # Bunyi lepas perkataan mungkin suku kata akhir ("bu-tang") – banding klip sebelum/selepas bunyi tu dulu (contoh fail_butang.py)
    # Ayat tak habis di awal ("kasut ni sap…") → buang terus dalam draf pertama (contoh kasut_sneaker.py)
    # (mula, tamat),  # "aaa" / "emm" / "okay" / ulangan pertama / gagap / ayat tak habis
]
SRC_END = 99.0        # potong selepas ni (orang keluar frame / kamera jatuh). Biar ~0.6 s selepas perkataan terakhir
                      # supaya CTA kekal >= 2 s di skrin (TAIL sahaja tak panjangkan END) – semak hyperframes check (line_unread)
TAIL = 1.2            # hujung tak dipotong senyap — masa baca CTA (1.2 supaya senarai CTA >= 2 s)
# AUDIO_END = 32.62   # masa ASAL: bisukan suara selepas perkataan terakhir ("aduh", "ni"…) – video & CTA kekal (contoh projects/gergaji.py)
# PUNCH = 1.07        # punch-in pada segmen selang-seli (origin atas, kepala tak terpotong)
# BRIGHTEN = "auto"   # video gelap (YAVG < 105) dicerahkan auto; atau {"exposure": 0.4, "shadows": 0.25, "blacks": 0.08}; None = matikan
#   Produk PUTIH dalam video gelap: {"exposure": 0.28, "shadows": 0.25, "blacks": 0.08} – auto 0.4 buat produk pudar (contoh penapis_lubang_air.py)
#   Muka gelap di sebahagian video, purata ok (YAVG ~105–115) + produk PUTIH: {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05} (contoh powerbank_gojodoq.py, magnetic_frame2.py)
#   Sebahagian video sahaja gelap (purata okey), produk bukan putih: {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08} (contoh storage_bag.py)
#   Purata cerah tapi muka gelap beberapa saat (kamera auto): nilai sama {"exposure": 0.2, "shadows": 0.25, "blacks": 0.08} (contoh koyok_halia.py)
#   Dinding terang tapi muka gelap (YAVG ~119): nilai sama (contoh headlamp_waterproof.py); baju biru dibentang, dinding terang (YAVG ~120): sama (contoh baju_microfiber_biru.py)
#   Dinding terang (YAVG ~140) tapi muka gelap: {"exposure": 0.35, "shadows": 0.45, "blacks": 0.1}; 0.55 buat produk lutsinar pudar (contoh fail_butang.py)
#   Muka gelap bawah matahari, baju & produk dah terang (YAVG ~127): {"exposure": 0.12, "shadows": 0.25, "blacks": 0.05} (contoh sandal_lubang.py)
#   Demo suluh dalam gelap: {"exposure": 0.15, "shadows": 0.25, "blacks": 0.05} supaya tompok cahaya tak pudar (contoh headlamp.py)
# VOICE_BOOST = [(15.22, 16.06, 10)]  # masa ASAL: kuatkan perkataan yang disebut perlahan (dB) – contoh projects/wire_rope.py
#   TAK berkesan pada ~3 s terakhir klip: "beg kuning" tenggelam dalam angin → kuatkan dahulu pada salinan raw (raw_fix.mp4, arahan ffmpeg dalam projects/bola_sepak.py)
#   Pembuka aksi (jag tumbang, contoh projects/jag_tyeso.py): dB negatif membisukan hentakan + "ah", aksi kekal:
#   VOICE_BOOST = [(0.0, 1.60, -80)] + EXTRA_SFX = [(<masa hentakan, selepas potong>, "pop", 0.5)]
#   Demo produk tanpa suara (drill berpusing, contoh projects/clog_remover2.py): JANGAN potong – bisukan "aa" sahaja, kuatkan sikit bunyi alat:
#   VOICE_BOOST = [(15.16, 15.86, 6), (15.87, 16.20, -80)]
# Mod TANPA SUARA (unboxing / tangan sahaja, suara tak jelas – contoh projects/trimmer_kemei.py): potong ikut gambar guna REMOVE,
#   teks ikut apa yang NAMPAK sahaja; CAPTION_Y = 1325 + HOOK x=230, y=1225; kad MODEL → DESIGN → DAPAT SEKALI → AKSESORI → CTA
#   MIN_SILENCE = 999    # jangan potong ikut senyap
#   AUDIO_END = 0.0      # bisu semua suara asal
# DENOISE = True      # buang bunyi latar, kekalkan suara utama sahaja

# --- overlay (build.py), masa ikut video SELEPAS dipotong (transkripsi cut.wav dari --cut-audio)
END = 0.0             # dari --plan
CAPTION_Y = 655       # dada, bawah dagu; max ~650 supaya tak bertindih senarai CTA (top 760). Produk dipegang paras dada → 545 (contoh kain_lap_buluh.py); demo paip/singki (produk & air di tengah skrin) → 1325 + HOOK y=1225 (contoh paip_berkembar.py), sama untuk demo tangan tanpa muka (set_mata_gerudi.py), sama untuk produk panjang dibentang di dada/pinggang (pelekat_bismillah.py) dan kamera bergerak + produk dikipas di tangan (perangkap_lipas_10pcs.py); produk lebar di dada-pinggang + muka di kiri → 1325 + HOOK y=1225 + RAIL side="right" (contoh magnetic_frame.py); mencangkung, muka rendah → 1330 bawah produk + HOOK y=1470 (contoh pelekat_lipas.py; duduk di meja, patch bawah dagu: taichi_patch_5pack.py; duduk bersila, balang bawah dagu: balang_3_beradik.py + RAIL side="right")
# CAPTION_Y_CTA = 655 # muka rendah dalam bingkai (dagu ~700–840): CAPTION_Y = 870 (atau 760 bila dagu ~700, drain_double_bowl.py), caption naik ke 655 masa CTA (contoh jaring_tingkap.py); dagu sampai ~910 → 900 + HOOK y=1330 (soldering_iron.py)
# CAPTION_Y_CTA = "below"  # caption masa CTA di bawah butang kuning (tak tutup muka) – contoh drain_double_bowl2.py
#   demo tangan sahaja, produk besar di tengah, muka hanya masa CTA: CAPTION_Y = 1325 + HOOK y=1225 + CAPTION_Y_CTA = "below" (contoh cawan_berpenutup.py)
# CAPTION_YS = [(0, 655), (2.92, 930)]  # kamera naik turun: [(mula, y), ...] letak bawah dagu ikut masa (contoh drain_double_bowl2.py)
#   berdiri, produk di kedua-dua tangan (kiri kanan), kamera naik turun: caption ~80 px bawah dagu tiap kumpulan + HOOK x=410, y=1230 (atas seluar) + RAIL side="right" (contoh stokin_sekolah.py)
#   gambar produk (IMAGES) keluar masa caption rendah: tambah (<mula gambar>, 635) supaya caption atas gambar, lepas tu turun balik (contoh fuel_cleaner2.py)
#   duduk bersila, bentang boxer paras pinggang: ikut dagu tiap kumpulan caption + HOOK y=1500 + RAIL side="right" + CAPTION_Y_CTA="below" (contoh boxer_corak.py)
#   berdiri, boxer dipegang paras pinggang, kepala kanan <-> tengah: [(0, 745), (<dagu naik>, 655)] + HOOK y=1500 + label_x=[124, 690, 96] + CAPTION_Y_CTA="below" (contoh boxer_corak2.py)
#   berdiri, bongkok sekejap tunjuk pinggang: [(0, 655), (<bongkok>, 890), (<tegak>, 655)] (contoh taichi_patch_padang.py)
#   duduk, produk dikipas atas paha, kamera naik turun + close-up bekas dibuka: ikut dagu tiap kumpulan, ~460 masa close-up + HOOK y=1010 + CAPTION_Y_CTA="below" (contoh set_sudu.py)
#   demo suluh dalam gelap: y 950 (antara tompok cahaya dan lampu di tangan), CTA 645 (contoh headlamp.py)
#   tikar / kain besar dibentang: HOOK y=1250 + RAIL side="right" + CAPTION_Y_CTA="below" (contoh tikar_camping_sungai.py)
#   baju dibentang, orang beralih kiri -> kanan: [(0, 545), (4.49, 590), (<dah di kanan>, 740), (<muka naik>, 655)] + RAIL mula lepas orang di kanan + label_x langkah akhir 600 (contoh baju_microfiber_biru.py)
#   berdiri + bongkok + duduk dalam satu klip: satu entri tiap kumpulan caption + RAIL side="right" + hide (contoh toilet_portable.py)
#   berdiri pegang pek kecil paras pinggang, kamera naik turun: ~80 px bawah dagu tiap kumpulan + RAIL side="right" + HOOK y=1310 (contoh perfume_poket.py)
#   berdiri, pek + patch di dua tangan paras pinggang, kamera naik turun: ~720, turun 775–850 bila dagu rendah + HOOK y=1430 + label_x/hide (contoh taichi_patch_hijau.py)
#   berdiri, beg telefon tergantung di leher, kamera naik turun: ~80 px bawah dagu tiap kumpulan + HOOK x=655, y=440 + RAIL side="right" + CAPTION_Y_CTA="below" (contoh beg_telefon.py)
#   duduk bersila, produk paras dada masa mula: [(0, 1080), (<produk turun>, 655)] + HOOK y=1360 + RAIL side="right" (contoh powerbank_gojodoq.py)
#   label rail terakhir separas caption (dada kosong): [(0, 655), (<langkah akhir>, 765), (<mula CTA>, 655)] (contoh headlamp_waterproof.py)
#   duduk di meja, produk di dua tangan paras dada: CAPTION_Y = 1330 + CAPTION_Y_CTA = "below" + HOOK x=390, y=1000 (antara dua produk) + RAIL side="right", label 1 perkataan + hide (contoh gam_pakaian.py)
#   slipper dipakai di kaki, tiada muka: [(0, 1325), (<kaki rendah>, 655), (<tunjuk span>, 1325), (<tapak diangkat>, 470), (<berdiri>, 655), (<close-up>, 1325)] + HOOK x=350, y=1150 + CAPTION_Y_CTA = "below" (contoh slipper_clog.py)
#   duduk di meja, balang kecil paras dada: CAPTION_Y = 1330 + CAPTION_Y_CTA = "below" + HOOK x=500, y=1090 (contoh balm_kasturi.py)
#   produk dekat di atas meja, tiada muka: [(0, 655), (<mula close-up>, 1325)] + CAPTION_Y_CTA = "below" + HOOK x=480, y=440 (contoh teko_tyeso.py)
#   kamera beralih antara dua produk + muka: satu entri tiap syot, dada 800/740 bila muka nampak, 1325 bila produk dekat + RAIL hide + CAPTION_Y_CTA = "below" (contoh teko_tyeso2.py)
#   demo sapu dekat kamera + IMAGES: CAPTION_Y = 1325, naik ke 655 masa gambar keluar: [(0, 1325), (6.99, 655), (9.44, 1325)] (contoh minyak_gris_brush.py)
#   duduk di meja, orang di kiri, muka rendah masa mula lepas tu naik, produk kecil di dua tangan: [(0, 800), (1.90, 770), (<muka naik>, 655)] + HOOK x=300, y=930 + RAIL side="right" + CAPTION_Y_CTA = "below" (contoh puzzle_matematik.py)
#   kiub / mainan kecil, kamera dekat sekejap: [(0, 720), (2.40, 655), (<dekat>, 1260), (<jauh semula>, 655)] + HOOK y=1375 + RAIL side="right" (contoh kiub_rubik_sisi.py)
#   paip fleksibel, kamera naik turun: [(0, 760), (<dekat kepala paip>, 1325), (<dada semula>, 760), (<tunjuk pemegang>, 1000)] + HOOK x=560, y=960 + CAPTION_Y_CTA = "below" (contoh paip_singki_fleksibel.py)
#   berdiri pegang drill paras pinggang, kamera naik turun: ikut dagu 560–690, turun 1050 (bawah bateri drill) masa drill berpusing + HOOK x=44, y=330 + CAPTION_Y_CTA = "below" (contoh clog_remover2.py)
#   lampu menyala depan dada: naikkan caption ke 592 masa lampu hidup (bawah label rail, atas lampu), lepas tu 655 (contoh lampu_meja_lipat.py)
#   gelas dipegang bawah dagu sekejap (goncang/tunjuk air): [(0, 655), (<gelas naik>, 900), (<gelas turun>, 655)] + RAIL side="right" (contoh stevia_drop.py)
#   muka masa mula & akhir, tangan sahaja di tengah: [(0, 700), (<close-up>, 1325), (<muka semula>, 655)], 635 masa gambar + HOOK x=44, y=330 + RAIL side="right" (contoh sarung_telefon_kalis_air.py)
#   sandal di dada → tapak ditunjuk di paha → close-up: [(0, 1380), (<tapak>, 655), (<close-up>, 440)] + kad tapak top=790 + HOOK x=305, y=1510 + CAPTION_Y_CTA = "below" (contoh sandal_lubang.py)
#   berdiri sebelah kerusi besar, muka di kanan: tengah kerusi bawah logo [(0, 1070), (2.37, 880), (<close-up poket>, 1325)] + CAPTION_Y_CTA = "below" + HOOK x=130, y=330 (contoh kerusi_lipat_supertribe.py)
#   pek besar dekat kamera, tangan sahaja, muka masa CTA: [(0, 1325), (<pek turun rendah>, 470), (<pek naik>, 1325)] + HOOK x=350, y=330 (atas pek) + CAPTION_Y_CTA = "below" (contoh koyok_halia2.py)
#   label rail kena logo produk: RAIL hide=[(mula, tamat)] (contoh kerusi_lipat_supertribe.py)
#   mula berdiri, bongkok, lepas tu mencangkung: satu entri tiap kumpulan ~80 px bawah dagu + HOOK y=1330 + RAIL side="right" + CAPTION_Y_CTA="below" (contoh hos_mesin_basuh_2m.py)
#   duduk, kasut di dua tangan paras pinggang, kamera naik turun + close-up tapak: ~80 px bawah dagu tiap kumpulan, 535 masa close-up + HOOK x=270, y=1060 + RAIL side="right" + CAPTION_Y_CTA = "below" (contoh kasut_lubang.py)
#   berdiri, sebelah kasut di setiap tangan, kamera mendekat & naik turun: ikut bawah dagu tiap kumpulan (480–885) + HOOK y=1310 + RAIL kiri + CAPTION_Y_CTA = "below" (contoh kasut_sneaker.py)
#   orang di kanan, berdiri → bongkok → duduk, tandas di bawah skrin + baldi dekat kamera: satu entri tiap pergerakan (540–1325) + HOOK x=250, y=1400 + CAPTION_Y_CTA = "below" (contoh toilet_portable2.py)
# CARD_TOP = 1500     # jalur kad di bawah (default 1500, rendah sikit supaya tak tutup produk yang dipegang paras pinggang; video lama guna 1360; JANGAN > 1500 – 1600 masuk kawasan UI TikTok)

#   Berdiri, sebelah kasut di setiap tangan dipegang rendah (~1200–1700 px): CARD_TOP = 880 (kad di dada, kasut tak tertutup), kad 3 item top=925, kad tapak top=760, top=1500 hanya bila kasut diangkat + HOOK x=330, y=880 + CAPTION_Y_CTA = "below" (contoh kasut_slipon.py)
#   Alat kecil dipegang rendah (~1200–1700 px) & ditunjuk satu-satu: CARD_TOP = 850 (kad di dada, alat tak tertutup) + RAIL side="right" + HOOK x=270, y=860 (contoh gadget_serbaguna.py)

CAPTIONS = [  # (tamat_kumpulan, [(perkataan, mula, gaya)]) — gaya "" / "box" (kotak putih) / "serif" (serif italik). Max ~4 perkataan
    # (1.64, [("Zaman", 0.03, ""), ("sekarang", 0.26, "")]),
]
HOOK = dict(start=0.15, end=3.0, text="review **<produk>**", x=350, y=860)  # produk paras dada → y=1250 (bawah produk, kain_lap_buluh.py); beg besar paras pinggang & orang di kiri → x=600, y=440 (dinding kosong kanan kepala) + RAIL side="right" (beg_backpack.py); orang di kanan, dinding kosong di kiri → x=44, y=330, tamat sebelum rail (lampu_meja_lipat.py)
CARDS = [
    # Pembuka situasi (contoh projects/beg_guni.py): kelebihan 01 sebagai "check" yang tanda apa yang dibawa
    # dict(kind="check", start=, end=, kicker="01 · BALIK KAMPUNG", title="Bawa *banyak*", items=[("Barang banyak", <t>), ("Pakaian banyak", <t>)]),
    # Kegunaan lain selepas kad penutup (LASAK/KUAT), sebelum CTA – tanpa nombor:
    # dict(kind="check", start=, end=, kicker="LAGI", title="Kemas *rumah*", items=[("Mengemas rumah", <t>), ("Simpan barang", <t>)]),
    # Pembuka (pilihan): kad "check" untuk apa yang dapat sebelum kelebihan 01, ganti "vs" bila tiada perbandingan, cth
    # Produk satu set (contoh projects/penyapu.py): tanda tiap barang bila disebut
    # dict(kind="check", start=, end=, kicker="DAPAT SET", title="Sapu & *penyodok*", items=[("Penyodok", <t>), ("Penyapu", <t>), ("Satu lagi boleh lipat", <t>)]),
    # dict(kind="check", start=, end=, kicker="DAPAT 2 SET", title="10 pieces *satu box*", items=[("Bermagnetic", <t>), ...]),
    # Atau kad "PILIHAN" bila produk sebut warna/saiz (contoh projects/kasut.py) – hanya apa yang disebut
    # dict(kind="check", start=, end=, kicker="PILIHAN", title="Warna & *saiz*", items=[("Warna hitam", <t>), ("Saiz pelbagai", <t>)]),
    # Atau kad "SEMUA DALAM SATU" bila produk senarai fungsi satu-satu ("pelembut pun ada, pewangi pun ada…", contoh projects/fgdas.py)
    # dict(kind="check", start=, end=, kicker="01 · SEMUA DALAM SATU", title="Semua *ada*", items=[("Pelembut", <t>), ("Pewangi", <t>), ...]),
    # Produk sesuai untuk dua barang ("untuk peti sejuk, boleh juga untuk mesin basuh", contoh projects/stand_peti.py)
    # dict(kind="check", start=, end=, kicker="01 · SESUAI", title="Dua *kegunaan*", items=[("Peti sejuk", <t>), ("Mesin basuh", <t>)]),
    # Frame / bingkai gambar (contoh projects/magnetic_frame.py): LETAK → SENANG → MAGNET → CARA GUNA → TUKAR ISI → HARGA
    # dict(kind="check", start=, end=, kicker="01 · LETAK", title="Macam-macam *boleh*", items=[("Gambar", <t>), ("Lukisan", <t>), ("Poster", <t>)]),
    # dict(kind="check", start=, end=, kicker="04 · CARA GUNA", title="Buka & *tutup*", items=[("Buka", <t>), ("Masukkan gambar", <t>), ("Tutup sahaja", <t>)]),
    # dict(kind="check", start=, end=, kicker="05 · TUKAR ISI", title="Bila-bila *masa*", items=[("Tukar isi dalam", <t>), ("Bila-bila masa", <t>), ("Senang", <t>)]),
    # Frame, warna disebut (contoh projects/magnetic_frame2.py): WARNA → LETAK → MENARIK (icon star) → MAGNET; CTA mula pada "Harga memang sangat murah"
    # dict(kind="check", start=, end=, kicker="01 · WARNA", title="Pelbagai *warna*", items=[("Warna gold", <t>), ("Warna hitam", <t>), ("Pelbagai warna", <t>)]),
    # dict(kind="check", start=, end=, kicker="04 · MAGNET", title="Senang *pasang*", items=[("Bermagnet", <t>), ("Kat tepi", <t>), ("Nak pasang pun senang", <t>)]),
    # Teko / jag banding dengan yang lama (contoh projects/teko_tyeso.py): TUKAR TEKO → WARNA → TERBALIK → banding → PICU → DESAIN
    # Lama lawan baru sepanjang video (contoh projects/teko_tyeso2.py): TUKAR TEKO (vs) → JENAMA → BILA TERBALIK (vs) → PICU → TEKO LAMA · TYESO (vs) → DESIGN → PEMEGANG; cover --y 1480
    # Kad banding tengah video, tanpa nombor; biar >= 1.3 s selepas new_at:
    # dict(kind="vs", start=, end=, kicker="TEKO LAMA · TYESO", old="Tumpah", new="Tak tumpah", new_at=<t>),
    # Drain sink satu bowl (contoh projects/drain_sink_single.py): MATERIAL → LARAS (icon star) → PENUTUP → DARI LUAR "Tak akan *masuk*"; CTA mula pada "nak pasang pun senang"
    # Paip singki fleksibel (contoh projects/paip_singki_fleksibel.py): PUSING → BATANG → ALIRAN AIR → PEMEGANG (icon star); CTA mula pada "bersinar"
    # dict(kind="check", start=, end=, kicker="03 · ALIRAN AIR", title="Pusing *saja*", items=[("Pusing saja", <t>), ("Lubang tengah", <t>), ("Keseluruhan lubang", <t>)]),
    # Clog remover + drill (contoh projects/clog_remover2.py): MASALAH "Kerap *tersumbat*" → PENYELESAIAN (icon tag) → SAMBUNG "Drill & *cordless*" → CARA BUAT "Berpusing *sendiri*" (icon wind); CTA mula pada "Harga pun sangat murah"
    # Portable toilet versi 2 (contoh projects/toilet_portable2.py): CARA GUNA → SESUAI → BALDI → CUCI (icon star) → TANPA BALDI → SIAP ADA (Anti-slip / Tempat tisu / Tempat letak tangan); CTA mula pada "ada tempat sandar"
    # Mainan / kiub rubik (contoh projects/kiub_rubik_sisi.py): SETIAP SISI → MAINAN → CARA MAIN; CTA mula pada "Harga pun sangat murah"
    # dict(kind="check", start=, end=, kicker="01 · SETIAP SISI", title="Satu *colour*", items=[("Setiap sisi", <t>), ("Satu colour", <t>)]),
    # dict(kind="icon", start=, end=, kicker="03 · CARA MAIN", title="Pusing *sahaja*", icon="wind"),
    # Minyak gris / pelincir (contoh projects/minyak_gris_brush.py): BUNYI → CARA GUNA → PENYELESAIAN (vs) → TAHAN → JIMAT; CTA mula pada "beli ni"
    # dict(kind="check", start=, end=, kicker="01 · BUNYI", title="Hilangkan *bunyi*", items=[("Pada pintu", <t>), ("Pada bonet", <t>), ("Mana-mana tempat", <t>)]),
    # dict(kind="vs", start=, end=, kicker="03 · PENYELESAIAN", old="Ada bunyi", new="Minyak gris", new_at=<t>),
    # Fail berbutang (contoh projects/fail_butang.py): BUTANG → SESUAI (sekolah, tuisyen) → WARNA; CTA mula pada "Harga sangat murah"
    # Jag / botol dengan picu (contoh projects/jag_tyeso.py): terbalik tak tumpah → tekan picu baru keluar
    # dict(kind="check", start=, end=, kicker="01 · TERBALIK", title="Air *tak keluar*", items=[("Jag terbalik", <t>), ("Air tak keluar", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · PICU", title="Tekan, *baru keluar*", items=[("Nak tuang", <t>), ("Tekan picu", <t>), ("Air keluar", <t>)]),
    # Pelekat hiasan / peringatan (contoh projects/pelekat_bismillah.py): PELEKAT → KERETA → SESUAI → PERINGATAN
    # dict(kind="check", start=, end=, kicker="02 · KERETA", title="Tampal di *kereta*", items=[("Dalam kereta", <t>), ("Pada cermin", <t>), ("Cermin belakang", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · SESUAI", title="Mana-mana *tempat*", items=[("Di rumah", <t>), ("Pada dinding", <t>), ("Mana-mana tempat", <t>)]),
    # dict(kind="icon", start=, end=, kicker="04 · PERINGATAN", title="Tanda *peringatan*", icon="heart"),
    # Kasut lelaki kerja / pejabat (contoh projects/kasut_slipon.py): SESUAI "Jalan & *kerja*" → KOTOR? "Polish *balik*" → TAPAK "Tapak *anti-slip*" → SELAMAT "Lebih *yakin*" (icon shield); CTA mula pada "Harga memang sangat berbaloi"
    # Hos / alat ganti yang asal pendek (contoh projects/hos_mesin_basuh_2m.py): TUKAR HOS (vs) → MASALAH → SAMBUNG → PENGETAT → PILIHAN
    # dict(kind="vs", start=, end=, kicker="TUKAR HOS", old="Yang asal", new="2 meter", new_at=<t>),
    # dict(kind="check", start=, end=, kicker="MASALAH", title="Yang asal *pendek*", items=[("Sangat pendek", <t>), ("Tak sampai lubang air", <t>)]),
    # Baju / t-shirt (contoh projects/tshirt_biru.py): SESUAI → PILIHAN → SELESA → DESIGN; baju dibentang → CAPTION_Y = 545, HOOK y=1250, RAIL side="right"
    # dict(kind="check", start=, end=, kicker="01 · SESUAI", title="Sangat *sesuai*", items=[("Santai kat rumah", <t>), ("Jalan-jalan", <t>), ("Riadah", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · PILIHAN", title="Colour & *saiz*", items=[("Colour sangat banyak", <t>), ("Pelbagai saiz", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · SELESA", title="Sangat *selesa*", items=[("Selesa dipakai", <t>), ("Menyerap peluh", <t>)]),
    # dict(kind="check", start=, end=, kicker="04 · DESIGN", title="Sangat *menarik*", items=[("Design menarik", <t>), ("Sempoi saja", <t>)]),
    # Baju microfiber (contoh projects/baju_microfiber_biru.py): SEKARANG "Laku *keras*" (tanpa nombor) → SESUAI → KAT RUMAH → KAIN "Kain *sejuk*" → SELESA (icon heart); CTA mula pada "Harga memang sangat berbaloi"
    # dict(kind="check", start=, end=, kicker="SEKARANG", title="Laku *keras*", items=[("Tengah top", <t>), ("Tengah laku keras", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · KAIN", title="Kain *sejuk*", items=[("Sejuk sahaja", <t>), ("Lembut", <t>), ("Senang", <t>)]),
    # Beg simpanan / storage bag (contoh projects/storage_bag.py): DAPAT SEKALI → SIMPAN → ZIP → BUKA → TEBAL → BALIK KAMPUNG; CTA mula pada "siap ada tangkai"
    # dict(kind="check", start=, end=, kicker="DAPAT SEKALI", title="3 pieces *besar*", items=[("Storage bag", <t>), ("3 pieces", <t>), ("Sangat besar", <t>)]),
    # dict(kind="check", start=, end=, kicker="05 · BALIK KAMPUNG", title="Lebih *senang*", items=[("Pakaian anak-anak", <t>), ("Banyak-banyak", <t>), ("Lebih senang", <t>)]),
    # Backpack (contoh projects/beg_backpack.py): Kegunaan → Poket → Zip/Design → Tali
    # dict(kind="check", start=, end=, kicker="01 · KEGUNAAN", title="Kerja & *sekolah*", items=[("Naik motor", <t>), ("Pergi balik kerja", <t>), ("Anak ke sekolah", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · POKET", title="Sangat *banyak*", items=[("Atas sampai bawah", <t>), ("Kanan dan kiri", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · ZIP", title="Design *menarik*", items=[("Zip ada tali", <t>), ("Design sangat menarik", <t>)]),
    # dict(kind="check", start=, end=, kicker="04 · TALI", title="Boleh *laras*", items=[("Nak panjang", <t>), ("Nak pendek", <t>)]),
    # Cawan / mug berpenutup (contoh projects/cawan_berpenutup.py): TAHAN → PILIHAN → MATERIAL → PEMEGANG → PANAS SEJUK → PENTING
    # dict(kind="check", start=, end=, kicker="01 · TAHAN", title="Panas & *sejuk*", items=[("Tak tumpah", <t>), ("Tahan panas", <t>), ("Tahan sejuk", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · MATERIAL", title="Stainless *steel*", items=[("Dalam stainless steel", <t>), ("Luar ada salutan", <t>), ("Tangan tak terasa sangat", <t>)]),
    # Cawan / mug ada sukatan (contoh projects/cawan_cherry_sukatan.py): DESIGN → PANAS SEJUK → PENUTUP → MATERIAL → SUKATAN; cover tangan sahaja + malap: --y 1400 --bright 0.13
    # dict(kind="check", start=, end=, kicker="03 · PENUTUP", title="Tak *tumpah*", items=[("Terbalik tak tumpah", <t>), ("Ada penutup", <t>)]),
    # dict(kind="check", start=, end=, kicker="05 · SUKATAN", title="Siap ada *bacaan*", items=[("Ada sukatan", <t>), ("Bacaan kat dalam", <t>)]),
    # Slipper / clog (contoh projects/slipper_clog.py): SIAP ADA → TAPAK → BERLUBANG → BELAH DALAM; CTA mula pada "Berminat"
    # dict(kind="check", start=, end=, kicker="01 · SIAP ADA", title="Tali & *span*", items=[("Tali belakang", <t>), ("Siap ada span lagi", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · BERLUBANG", title="Udara lebih *lancar*", items=[("Siap ada lubang", <t>), ("Peredaran udara lancar", <t>)]),
    # Gam / pelekat pakaian (contoh projects/gam_pakaian.py): BUKA SEKOLAH → GAM → SESUAI → CARA GUNA → LEPAS GUNA; CTA mula pada "Berminat"
    # dict(kind="check", start=, end=, kicker="BUKA SEKOLAH", title="Nak *lekat* apa?", items=[("Nama", <t>), ("Lencana sekolah", <t>), ("Lencana bendera Malaysia", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · CARA GUNA", title="Picit *saja*", items=[("Buka", <t>), ("Muncung macam jarum", <t>), ("Picit saja, gam keluar", <t>)]),
    # Balm / minyak sapu (contoh projects/balm_kasturi.py): MASALAH → CARA GUNA → RESPON → MURAH; dakwaan kesihatan (period, depresi) → tanya owner, cadang buang
    # dict(kind="check", start=, end=, kicker="MASALAH", title="Pening *kepala*?", items=[("Pening kepala", <t>), ("Sakit kepala", <t>), ("Stres", <t>)]),
    # dict(kind="check", start=, end=, kicker="01 · CARA GUNA", title="Kita *sapu saja*", items=[("Sapu saja", <t>), ("Sakit kepala, sapu kat sini", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · RESPON", title="Sangat *positif*", items=[("Isteri aku", <t>), ("Kawan-kawan", <t>), ("Saudara mara", <t>)]),
    # Set sudu / bekal (contoh projects/set_sudu.py): BEKAL ANAK (icon heart) → DAPAT SEKALI "Lengkap *satu set*" → SIMPAN "Lagi *kemas*" → HARGA (icon tag) → WARNA "Pelbagai *warna*"; CTA mula hujung "warna biru"
    # Headlamp + demo suluh (contoh projects/headlamp.py): SESUAI → LARAS → TERANG → MOD → KUASA; CTA mula pada "Design pun sangat menarik"
    # dict(kind="check", start=, end=, kicker="02 · LARAS", title="Dongak & *tunduk*", items=[("Letak pada kepala", <t>), ("Dongak ke atas", <t>), ("Tunduk ke bawah", <t>)]),
    # dict(kind="check", start=, end=, kicker="04 · MOD", title="Mod *cahaya*", items=[("Berkelip-kelip", <t>), ("Mod kedua, malap sikit", <t>), ("Mod ketiga, lagi malap", <t>)]),
    # Power bank (contoh projects/powerbank_gojodoq.py): KUASA → WARNA → SELAMAT → JENIS → DESIGN – hanya apa yang disebut
    # dict(kind="icon", start=, end=, kicker="01 · KUASA", title="10,000 *mAh*", icon="bolt"),
    # dict(kind="check", start=, end=, kicker="02 · WARNA", title="Ada *4 warna*", items=[("Putih", <t>), ("Pink", <t>), ("Purple", <t>), ("Hitam", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · SELAMAT", title="Lebih *selamat*", items=[("Tak panas", <t>), ("Cas telefon lebih selamat", <t>)]),
    # dict(kind="check", start=, end=, kicker="04 · JENIS", title="Ada *dua jenis*", items=[("Type-C", <t>), ("iOS", <t>)]),
    # dict(kind="check", start=, end=, kicker="05 · DESIGN", title="Sangat *menarik*", items=[("Sangat senang", <t>), ("Design menarik", <t>)]),
    # Minuman / pemanis titis (contoh projects/stevia_drop.py): CARA GUNA → GONCANG → RASA (icon) → SESUAI → SATU BOTOL → PILIHAN (icon); CTA mula pada "Harga"
    # dict(kind="check", start=, end=, kicker="01 · CARA GUNA", title="Kita *titis sahaja*", items=[("Titis sahaja", <t>), ("Dalam air", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · GONCANG", title="Goncang *dulu*", items=[("Goncang-goncang dulu", <t>), ("Sebati dengan air", <t>)]),
    # dict(kind="check", start=, end=, kicker="05 · SATU BOTOL", title="Sampai *300 gelas*", items=[("Satu botol", <t>), ("300 gelas lebih kurang", <t>)]),
    # Kerusi lipat (contoh projects/kerusi_lipat_supertribe.py): KEGUNAAN → LEPAK → LIPAT → TAHAN → KAKI → POKET; CTA mula pada "Keseluruhan ada span"
    # dict(kind="check", start=, end=, kicker="04 · TAHAN", title="Ringan tapi *kuat*", items=[("Ringan saja", <t>), ("Dia kuat", <t>)]),
    # dict(kind="check", start=, end=, kicker="05 · KAKI", title="Boleh *laras*", items=[("Kanan dan kiri", <t>), ("Ikut ketinggian", <t>), ("Ikut kesesuaian", <t>)]),
    # Patch / koyok (contoh projects/taichi_patch_5pack.py): DAPAT 1 PACK → 01 CARA PAKAI → 02 BUKA → 03 WAKTU → 04 JIMAT → 05 SESUAI
    # dict(kind="check", start=, end=, kicker="01 · CARA PAKAI", title="Tampal *di mana*", items=[("Pinggang, kat belakang", <t>), ("Bawah pusat, belah depan", <t>)]),
    # Koyok halia (contoh projects/koyok_halia.py): SESUAI → TAMPAL → HERBA → RASA (icon wind) → ANGIN; CTA mula pada "Sangat selesa"
    # dict(kind="check", start=, end=, kicker="01 · SESUAI", title="Badan *lenguh*?", items=[("Sakit bahu", <t>), ("Sakit betis", <t>), ("Lenguh-lenguh badan", <t>)]),
    # Tukar mod dengan sekali tekan / jenis pasang (contoh projects/paip_berkembar.py)
    # dict(kind="check", start=, end=, kicker="04 · TUKAR ALIRAN", title="Tekan *sahaja*", items=[("Air lubang tengah", <t>), ("Tekan", <t>), ("Air keseluruhan lubang", <t>)]),
    # dict(kind="check", start=, end=, kicker="05 · PILIHAN", title="Dinding & *tegak*", items=[("Jenis dinding", <t>), ("Jenis tegak", <t>)]),
    # Cecair pencuci enjin (contoh projects/fuel_cleaner2.py): MASALAH → PUNCA → CUCI → CARA GUNA → TUNGGU
    # dict(kind="check", start=, end=, kicker="MASALAH", title="Prestasi *merosot*", items=[("Prestasi dah merosot", <t>), ("Kurang pickup", <t>)]),
    # dict(kind="check", start=, end=, kicker="01 · PUNCA", title="Dalaman *kotor*", items=[("Dalaman dah kotor", <t>), ("Kelodak-kelodak", <t>), ("Karbon banyak melekat", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · CUCI", title="Cuci *dalaman*", items=[("Bahagian blok", <t>), ("Piston", <t>), ("Semua yang berkelodak", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · CARA GUNA", title="Satu *botol*", items=[("Satu botol", <t>), ("Masuk tangki minyak", <t>)]),
    # dict(kind="check", start=, end=, kicker="04 · TUNGGU", title="Start & *biarkan*", items=[("Start motor", <t>), ("Biarkan 5–10 minit", <t>)]),
    # Pelekat cicak/lipas + umpan (contoh projects/perangkap_lipas_10pcs.py): PELEKAT → DAPAT SEKALI → CARA GUNA → TEMPAT → MASALAH; CTA mula pada "Harga sangat murah"
    # dict(kind="check", start=, end=, kicker="02 · DAPAT SEKALI", title="Dia bagi *umpan*", items=[("Beli 10 pieces", <t>), ("Umpan diberi sekali", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · CARA GUNA", title="Koyak & *letak*", items=[("Buka", <t>), ("Koyak seal", <t>), ("Letak umpan", <t>)]),
    # Produk berpelekat / penapis (contoh projects/penapis_lubang_air.py): PELEKAT → TAPIS → CARA GUNA
    # dict(kind="check", start=, end=, kicker="01 · PELEKAT", title="Terus *tampal*", items=[("Berpelekat", <t>), ("Tampal kat lubang air", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · TAPIS", title="Takkan *masuk*", items=[("Benang", <t>), ("Rambut", <t>), ("Takkan masuk lubang air", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · CARA GUNA", title="Tampal *saja*", items=[("Buka pelekat", <t>), ("Tampal saja", <t>)]),
    # Patch herba untuk lelaki penat (contoh projects/taichi_patch_hijau.py): LELAKI → SESUAI → CARA GUNA → JIMAT → HERBA (icon star "Macam bau *herba*")
    # dict(kind="check", start=, end=, kicker="02 · SESUAI", title="Kerja *berat*?", items=[("Buat kerja berat", <t>), ("Memandu jauh-jauh", <t>), ("Rasa badan lemah", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · CARA GUNA", title="Sebelum *tidur*", items=[("Tampal belah belakang", <t>), ("Sebelum tidur", <t>), ("Bangun tidur, baru buka", <t>)]),
    # Headlamp waterproof (contoh projects/headlamp_waterproof.py): SAIZ → LARAS → WARNA → KALIS AIR → UJIAN → MOD → SESUAI; CTA mula pada "Sangat sesuai lampu ni"
    # dict(kind="check", start=, end=, kicker="05 · UJIAN", title="Cahaya *dalam air*", items=[("Rendam dalam air", <t>), ("Tetap terang", <t>)]),
    # dict(kind="check", start=, end=, kicker="06 · MOD", title="Ada *3 mod*", items=[("Mod 1 – terang", <t>), ("Mod 2 – malap sikit", <t>), ("Mod 3 – berkelip-kelip", <t>)]),
    # Patch herba (contoh projects/taichi_patch_padang.py) – hanya bila disebut:
    # dict(kind="check", start=, end=, kicker="01 · HERBA", title="Pelekat *herba*", items=[("Pelekat herba", <t>), ("Bau pun herba", <t>)]),
    # dict(kind="check", start=, end=, kicker="07 · LELAKI", title="Rasa *lemah*?", items=[("Terutama kaum lelaki", <t>), ("Yang dah rasa lemah", <t>)]),
    # Atau kad "SELAMAT" bila tiada perbandingan tapi disebut "tanpa X" (contoh projects/pelekat_tikus.py)
    # dict(kind="check", start=, end=, kicker="SELAMAT", title="Tanpa *racun*", items=[("Tanpa bahan kimia", <t>), ("Tanpa racun", <t>)]),
    # dict(kind="vs", start=, end=, kicker="ZAMAN SEKARANG", old="<lama>", new="<produk>", new_at=<bila nama produk disebut>),
    #      kicker "SEBELUM NI" bila dibuka dengan "sebelum ni pakai X" (contoh projects/kain_lap_buluh.py)
    #      kicker "TUKAR <BARANG>", old="Yang lama", new="Yang ini" bila dibuka dengan barang lama yang nak ditukar (contoh projects/drain_double_bowl.py)
    #      "Ini yang lama… ini special" (tunjuk barang lama dulu): "SEBELUM NI", old "Paip gam" → new "Drain sink", new_at bila produk baru ditunjuk (drain_double_bowl2.py)
    #      old/new pendek (1–2 perkataan, cth "Nipis" → "Tebal") supaya tak jadi dua baris
    # Boxer bercorak (contoh projects/boxer_corak.py): GETAH PINGGANG (icon) → SELESA (check) → CORAK (vs "Boxer biasa" → "Corak lain") → KAIN (check)
    # Boxer kain lembut (contoh projects/boxer_corak2.py): ZAMAN SEKARANG (vs "Spender" → "Boxer") → KAIN (icon heart) → UDARA (check) → SELESA (check); CTA mula pada "elastik"
    # dict(kind="check", start=, end=, kicker="02 · UDARA", title="Pengaliran *udara*", items=[("Lebih lancar", <t>), ("Lebih sihat", <t>)]),
    # Masalah → tanda (contoh projects/pet_chews.py): 01 ATASI tanda tiap masalah, 02 TANDA tanda tiap simptom, lepas tu kad kelebihan
    # dict(kind="check", start=, end=, kicker="01 · ATASI", title="Cacing & *kutu*", items=[("Cacing", <t>), ("Kutu", <t>), ("Parasit", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · TANDA", title="Kucing *tak sihat*", items=[("Asyik garu-garu", <t>), ("Tak sihat", <t>), ("Tak bermaya", <t>)]),
    # Masalah → selamat → harga (contoh projects/jaring_tingkap.py): kad MASALAH tanda tiap masalah, lepas tu kad ikon jawapan, kemudian harga
    # dict(kind="check", start=, end=, kicker="03 · MASALAH", title="Nyamuk *masuk rumah*", items=[("Ada lubang di rumah", <t>), ("Serangga masuk", <t>), ("Nyamuk masuk", <t>)]),
    # dict(kind="icon", start=, end=, kicker="04 · SELAMAT", title="Lagi *selamat*", icon="shield"),
    # Tengah video (pilihan): kad "check" untuk barang yang dapat bersama produk, cth (projects/colgate.py)
    # dict(kind="check", start=, end=, kicker="02 · DAPAT SEKALI", title="Bonus *berus gigi*", items=[("Ubat gigi Colgate", <t>), ("Berus gigi", <t>)]),
    # Balang / bekas simpanan (contoh projects/balang_3_beradik.py): SIMPAN → KEDAP → KEREPIK → JERNIH
    # dict(kind="check", start=, end=, kicker="01 · SIMPAN", title="Boleh *letak*", items=[("Gula", <t>), ("Kekacang", <t>), ("Keropok & kerepik", <t>)]),
    # dict(kind="check", start=, end=, kicker="02 · KEDAP", title="Kedap *udara*", items=[("Letak gula", <t>), ("Semut tak masuk", <t>)]),
    # dict(kind="check", start=, end=, kicker="03 · KEREPIK", title="Tak *masuk angin*", items=[("Letak kerepik", <t>), ("Tak masuk angin", <t>)]),
    # dict(kind="check", start=, end=, kicker="04 · JERNIH", title="Nampak *belah dalam*", items=[("Warna jernih", <t>), ("Senang tengok dalam", <t>)]),
    # Beg telefon kalis air (contoh projects/beg_telefon.py): TALI → HUJAN → LOCK → KERJA → JERNIH; CTA mula pada "tak ada masalah"
    # dict(kind="check", start=, end=, kicker="02 · HUJAN", title="Tak *basah*", items=[("Hujan", <t>), ("Naik motor", <t>), ("Telefon lebih selamat", <t>)]),
    # dict(kind="check", start=, end=, kicker="05 · JERNIH", title="Boleh *touchscreen*", items=[("Warna jernih", <t>), ("Touchscreen tak ada masalah", <t>)]),
    # Produk dipegang rendah (y ~1100-1640, kad bawah menutupnya): tambah top=790 pada kad itu = naik ke dada, bawah caption 655; HOOK x=180, y=1400 (contoh projects/puzzle_matematik2.py)
    # Puzzle matematik, mula terus dengan nombor (contoh projects/puzzle_matematik2.py): NOMBOR → OPERASI → WARNA (icon star) → SESUAI "Untuk *anak-anak*" → MENARIK "Belajar sambil *bermain*" (icon heart); CTA mula pada "Berwarna-warni sangat cantik"
    # Bola / barang sukan (contoh projects/bola_sepak.py): BARU DAPAT "Belum *pam lagi*" → 01 UNTUK ANAK "Main *sama-sama*" → 02 CORAK (icon star); CTA mula di tengah ayat harga
    # Pewangi poket 6 perisa (contoh projects/perfume_poket.py): LETAK → KETAHANAN (ikon) → PERISA (3) → LAGI PERISA (3) "Ada *6 semua*" → MUDAH "Senang *dibawa*"
    # Set mata gerudi (contoh projects/set_mata_gerudi.py): SESUAI "Dua *kegunaan*" → MAGNET → LASAK (icon) → KES "Lebih *kemas*" → NAMPAK "Lebih *eksklusif*" (icon, tanpa nombor) → CTA
    # Gadget serba guna / multi-tool (contoh projects/gadget_serbaguna.py): SKRUDRIVER "Bunga & *leper*" → SPANAR "Boleh *laras*" → SIMPAN "Motor & *beg*" → KECEMASAN "Boleh *guna*" (icon shield); CTA mula pada "Sangat bermanfaat"
    # Tikar camping (contoh projects/tikar_camping_sungai.py): BUKA → SAIZ → KEMAS → WATERPROOF "Dia *tak basah*" → SESUAI → SANTAI "Semua *boleh*"; CTA mula pada "Harga memang sangat murah"
    # Portable toilet (contoh projects/toilet_portable.py): CARA GUNA → SESUAI "Untuk *siapa*" → BALDI → TANPA BALDI → KUAT; CTA mula pada "ada tempat tisu"
    # Mainan belajar / puzzle nombor (contoh projects/puzzle_matematik.py): SESUAI "Mengenal *nombor*" → NOMBOR "Nombor *asas*" → OPERASI "Belajar *kira*" → WARNA (icon star) → ANAK BELAJAR "Sambil *bermain*" (icon heart, tanpa nombor) → CTA pada "Berminat"
    # Lampu meja lipat (contoh projects/lampu_meja_lipat.py): BELAJAR → LARAS → SIMPAN → SENTUH (ikon) → CAHAYA → "Dia *padam*" (ikon, tanpa nombor) → SESUAI
    # dict(kind="check", start=, end=, kicker="05 · CAHAYA", title="Pilihan *cahaya*", items=[("Warna putih", <t>), ("Warna kuning", <t>), ("Kuning campur putih", <t>)]),
    # Test pen / demo soket (contoh projects/testpen.py): LETAK DI LUAR → DAWAI → banding (vs) → VOLTAGE; CTA mula pada "lebih selamat"; CAPTION_Y = 1325 + HOOK x=350, y=1225 + CAPTION_Y_CTA = "below"
    # dict(kind="check", start=, end=, kicker="01 · LETAK DI LUAR", title="Dah *menyala*", items=[("Letak kat luar sahaja", <t>), ("Dah menyala", <t>), ("Yang ni pun sama", <t>)]),
    # dict(kind="vs", start=, end=, kicker="TEST PEN BIASA · YANG INI", old="Kena sentuh", new="Tak sentuh", new_at=<t>),
    # dict(kind="check", start=, end=, kicker="03 · VOLTAGE", title="Dapat *kesan*", items=[("Kesan voltage", <t>), ("Tak sentuh dawai", <t>)]),
    # Tahap disebut satu-satu (contoh projects/soldering_iron.py): satu kad, tanda tiap warna + tahap bila disebut
    # dict(kind="check", start=, end=, kicker="03 · 3 TAHAP", title="Tahap *kepanasan*", items=[("Hijau – low", <t>), ("Biru – medium", <t>), ("Merah – high", <t>)]),
    # Isi set > 3 barang (contoh projects/soldering_iron.py): pecah dua kad, "SATU SET" (barang) lepas tu "SIMPAN" (manual, kotak, tersusun)
    # dict(kind="icon", start=, end=, kicker="01 · <KELEBIHAN>", title="Lebih *<kata>*", icon="heart"),  # heart wind star shield bolt tag
    # dict(kind="check", start=, end=, kicker="02 · ...", title="...", items=[("<teks>", <bila ✓>), ...]),
    # dict(kind="chips", start=, end=, kicker="03 · PILIHAN", title="Pelbagai saiz & warna",
    #      chips=[...], chips_at=, colors=["#hex", ...], colors_at=),   # JANGAN reka saiz/warna – sahkan dengan user
]
# side="right" bila orang di kiri frame (label kiri kena muka) – contoh drain_double_bowl.py
# label_x=[600, 124, ...] x tiap label bila kepala bertukar sisi antara langkah (600 = kanan kepala, 124 = biasa) – contoh drain_double_bowl2.py; muka kiri → kanan: [600, 600, 600, 124, 124] (koyok_halia.py)
# kepala rapat dengan label pada satu langkah: label satu perkataan ("Laras") + label_x 96 untuk langkah tu – contoh drain_sink_single.py
# hide=[(<mula>, <tamat>)] sorok label sekejap bila muka lalu di kiri (garis + titik kekal) – label_x + hide sekali: contoh magnetic_frame2.py
RAIL = dict(start=0, end=0, steps=[])   # steps=[(bila, "Label"), ...] — label langkah sebelah kepala
CTA = dict(start=0, button_at=0,   # button_at dihadkan auto ke END - 2.2 s; video habis terus selepas "beg kuning" → mula CTA lebih awal (contoh detergent_diy.py); ayat penutup pendek → mula CTA di tengah ayat sebelumnya (pelekat_bismillah.py)
           button="Tekan *beg kuning*", items=["...", "..."])
# EXTRA_SFX = [(masa, "pop"|"whoosh-short"|"click"|"sparkle"|"ping", volume), ...]
# IMAGES = [  # screenshot listing owner → scripts/crop-listing.py → assets/products/<produk>/ (contoh projects/fuel_cleaner.py); ~3 kad, ~1.4 s, padan dengan apa disebut
#     dict(src="assets/products/<produk>/p1.jpg", start=<t>, end=<t + 1.4>),
# ]
