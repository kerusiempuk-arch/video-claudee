# <Nama produk> (Drive <id>)
# jenama lain di latar (baldi cat, botol) → kaburkan dahulu: styles/style-4/tools/blur_label.py
# kotak jenama berwarna terang + kamera laju → tools/blur_color.py (kabur ikut warna dalam --area)
# "beg kuning" di hujung tak jelas (angin / berpaling) → tools/replace_end.py (owner setuju dahulu), build guna raw_fix.mp4
# baldi cat berjenama keluar masuk frame (kamera bergerak) → tools/blur_bucket.py --lid (contoh: scaffolding_lipat.py)
# kamera laju/zoom, label separuh terlindung → BLUR_KEYS = [{masa: (x, y, w, h), ...}] + tools/blur_keys.py (contoh: mop_putar.py)
# ---------- potongan (build.py) – masa ikut video ASAL
REMOVE = [
    # "aa" selepas nama produk / sebelum "Kalau…" → semak ASAL walaupun transkrip kosong; "ni" tergantung ~0.2 s → buang sekali
    # arahan kepada jurukamera di awal ("dekat… fokus") → buang, mula pada ayat produk pertama
    # bunyi angin luar rumah → jeda senyap tak dikesan auto: buang jeda secara manual di sini
    # bunyi barang berlaga antara ayat ("BUNYI PENDEK?", tiada perkataan dalam transkrip ASAL) → buang di sini
    # ayat sampingan ("Kalau tak nak,") → buang kalau ayat sebelum & selepas masih bersambung
    # "lebih… apa ni, lebih memudahkan" → buang "lebih… apa ni", simpan frasa lengkap selepasnya
    # CTA diulang beberapa kali → simpan ambilan TERAKHIR yang terus ke "dapatkan di beg kuning"
    # hujung perkataan sebelum potongan terpotong ("ban…") → semak RMS, mula REMOVE selepas hujung sebenar perkataan
    # "aa" bersambung terus dengan "letak" → tamatkan REMOVE di tengah bunyi (mula "l" dalam spektrogram) supaya "le-" tak hilang
    # "okay" sebelum perkataan lain ("okay, lutsinar") → uji klip pendek dari 2–3 titik mula, tamatkan REMOVE sebelum mula sebenar perkataan
    # perkataan tergantung separuh ("Wellne– Wellness", ditanda [PANJANG]) → semak RMS ASAL, buang yang separuh
    # suku kata akhir sebelum "okey" ("memban-tu, okey") → mula REMOVE selepas suku kata akhir
    # "okey" terbelah "o" + jeda + "-key" → buang KEDUA-DUANYA; tamat REMOVE selepas "-key", transkrip semula (mesin_rambut_kemei.py)
    # "lelaki, okey" → "-ki" selepas jeda kecil BUKAN permulaan "okey": mula REMOVE selepas "-ki", semak spektrogram klip potongan
    # gagap perkataan berulang ("pokok, pokok") → simpan perkataan PERTAMA yang lengkap (semak RMS), buang yang kedua
    # ayat diulang → semak suku kata AKHIR setiap ambilan (spektrogram ASAL), simpan yang lengkap ("be–" vs "betis")
    # "aa" sebelum hampir setiap ayat (transkrip tak tulis) → semak permulaan SETIAP ayat, RMS 0.02 s
    # bunyi pendek selepas jeda kecil boleh jadi suku kata ("me-TER", "GAN-tung") → semak spektrogram ASAL; ragu-ragu jangan potong
    # bunyi pendek/perlahan di awal video boleh jadi nama produk ("Fail"), bukan "haa" → jangan buang; kuatkan dalam raw_m.mp4
    # masih bercakap selepas "beg kuning" → senyapkan hujung dalam raw_m.mp4 (lihat fail_zip.py)
    # video pendek, bunyi lain selepas "beg kuning" → senyapkan bunyi sahaja (raw_m.mp4), jangan SRC_END (butang < 2 s)
    # "okay" rapat dengan perkataan seterusnya ("okay, harga") → semak klip pendek + RMS 0.02 s dulu
    # Whisper boleh letak "okay" lewat (~0.6 s) → REMOVE memotong awal perkataan seterusnya ("an-ti"); cari letusan bunyi sebenar dengan RMS 0.04 s
    # "haa" rapat dengan "sapu" → cari mula bunyi "s" (3.5–7 kHz, 0.02 s) dalam ASAL, tamatkan REMOVE tepat sebelumnya
    # "haa" rapat dengan "jadinya" → tinggal bunyi "nah" kalau potong awal: tamatkan REMOVE di celah kecil sebelum "j" (banding "jadinya" lain dalam spektrogram)
    # plat kereta hanya nampak semasa berjalan → buang bahagian itu, tak perlu kaburkan
    # "okay, nah" antara setiap ayat → letusan "k" ~0.1 s + blok vokal ~0.2 s: buang dari senyap sebelum "okay" hingga lekuk selepas "nah" (jangan buang "ya-KIN")
    # "aa" pendek sebelum perkataan ("aa bagi", "aa boleh") tak muncul dalam transkrip → semak spektrogram ASAL di SETIAP awal ayat
    # (mula, tamat),  # "aa" / "okay" / ayat ulang (simpan ayat pembuka/lengkap)
]
# MIN_SILENCE = 0.6  # potongan auto memotong suku kata ("ba-sah", "da-patkan") → naikkan + buang jeda manual dalam REMOVE
#                      juga bila hujung perkataan perlahan terpotong ("Hilu-x") – semak spektrogram di setiap potongan auto
# ayat penting tenggelam angin / bunyi kertas → kuatkan julat itu sahaja dalam raw_m.mp4 (arahan: stiker_hilux_v2.py)
# SRC_END = 0.0      # potong selepas ni (pilihan)
PAD = 0.12            # nafas di tepi jeda – 0.06 bunyi awal/hujung perkataan terpotong ("sangat sesuai")
MIN_SILENCE = 0.36
TAIL = 1.0            # video pendek, butang CTA < 2 s → 1.5 + CTA mula sebaik ayat terakhir tamat
PUNCH_Y = 0.25        # tiada muka (tangan + produk) → 0.5
# kamera menggelap sendiri di tengah video → tools/brighten_ramp.sh (cerahkan julat itu sahaja)
# muka gelap depan dinding cerah / video 60–120 fps / render lambat → tools/prep_bright.sh raw.mp4 raw_b.mp4 [--no-bright], RAW = raw_b.mp4, BRIGHTEN = None
# TXT_SHADOW = "0 0 4px rgba(0,0,0,1), 0 0 14px rgba(0,0,0,.95), 0 2px 26px rgba(0,0,0,.85)"   # tajuk hijau atas baju krim
# BRIGHTEN = dict(shadows=0.30, blacks=0.08)   # baju cerah (biru/putih) + tajuk di dada → cerahkan bahagian gelap sahaja, tajuk hijau kekal jelas
# BRIGHTEN = dict(shadows=0.25, blacks=0.06)   # langit/baju dah cerah tapi YAVG ~100 → bahagian gelap sahaja (warna tak pudar)

# BRIGHTEN = dict(exposure=0.32, shadows=0.12)  # gelap sedikit (YAVG ~100) + produk berwarna-warni → cerah, hitam kekal pekat

# ---------- overlay – masa ikut video SELEPAS dipotong
END = 0.0
HEAD_Y = 105          # tajuk atas (di atas kepala; naikkan/turunkan ikut snapshot)
LABEL_Y = 46          # pil mono kiri atas
# bumbung/siling kosong atas kepala → HEAD_Y≈150, HOOK x=40 y≈60, kapsyen kekal 1380 (tali_ampaian3.py)
# kepala di atas frame + tajuk di dada (HEAD_Y≈640) → LABEL_Y≈730 (pil di bawah tajuk, tak kena rambut/muka)
# ada ruang atas kepala (tajuk bertindih pil label pada 80/105) → HEAD_Y≈165
# mencangkung, ada sedikit ruang atas kepala + kepala di kanan → HEAD_Y≈80, LABEL_Y≈160 (pil DI BAWAH tajuk, kiri), HOOK x=20 y≈110, CAPTION_Y≈1640
# berdiri, dinding kosong di atas kepala masa hook → HOOK x=40 y≈14 (kiri atas) walaupun tajuk di dada (HEAD_Y≈640)
# close-up filter / hos melintang di dada → tiada HEADLINES masa itu, hanya LABELS ("filter jernih", "salur fleksibel") + kapsyen
# tiada muka (badan + produk sahaja) → HEAD_Y≈165, PUNCH_Y 0.5
# kepala dekat atas tapi ada sedikit ruang → HEAD_Y≈80 + tamatkan pil label sebelum senarai ✓/✗
# tajuk panjang bertindih pil label → label satu perkataan ("pokok") atau label hanya semasa tajuk pendek
# duduk bersila, kepala dekat atas + punch-in, tajuk pendek sahaja → HEAD_Y≈80 + LABELS kosong (tiada pil)
# kepala di bucu atas frame (tiada ruang) → HEAD_Y≈640, HOOK y≈420, CAPTION_Y≈1640
# duduk bersila, kepala di bucu atas + produk di riba → HEAD_Y≈640, HOOK x=40 y≈420, CAPTION_Y≈1640
# berdiri, kepala di atas frame (shot lebar + close-up) → HEAD_Y≈800, HOOK x=40 y≈620
# berdiri, kepala di kiri atas, produk di kedua-dua tangan → HEAD_Y≈720, LABEL_Y≈800, HOOK x=40 y≈890, CAPTION_Y≈1640, cover y≈500
# sticker / khat panjang melintang → HEAD_Y≈150, HOOK x=40 y≈1170, CAPTION_Y≈1500, CTA y≈1230, cover y≈1130–1195 (jangan tutup tulisan)
# khat panjang dipegang rendah (bawah produk ~1310) → CTA y≈1325, cover y≈1290 (contoh: sticker_bismillah2.py)
# berdiri, kepala di atas, beg besar dipegang di dada → HEAD_Y≈800, HOOK x=40 y≈620
# berdiri, kepala dekat atas, produk panjang dipegang di pinggang (dada kosong) → HEAD_Y≈640, HOOK x=40 y≈1220, CAPTION_Y≈1640
# berdiri, kepala dekat atas, produk di kedua-dua tangan paras pinggang → HEAD_Y≈720, HOOK x=40 y≈700, CAPTION_Y≈1640
# berdiri di luar rumah, produk di KEDUA-DUA tangan paras dada/perut → HEAD_Y≈1400, HOOK x=40 y≈1220, CAPTION_Y≈1640, SHADE True, CTA y≈1230 photo_y≈1130 (perfume_poket.py)
# berdiri, kepala dekat atas, dinding kiri atas kosong, fail di pinggang → HEAD_Y≈700, HOOK x=40 y≈110, CAPTION_Y≈1640, cover y≈1330
# kepala turun ke paras tajuk semasa senarai kegunaan → semua dalam satu PANEL "Sangat sesuai." (jangan tutup muka)
# baju krim + dinding cerah, tajuk di dada → JANGAN guna SHADE (jalur gelap di dada); CTA_DARK = True sahaja
# berdiri, kepala dekat atas tapi kamera bergerak (dagu sampai ~650), produk di pinggang → HEAD_Y≈740, LABEL_Y≈850, HOOK x=40 y≈770, CAPTION_Y≈1730
# muka gelap depan dinding terang (YAVG ≥ 110, auto tak cerahkan) → BRIGHTEN = dict(exposure=0.22, shadows=0.30, blacks=0.05)
# produk dipegang di tengah semasa CTA → CTA y≈1230, photo_y≈560
# berdiri di luar rumah (seluruh badan), produk di paras perut → HEAD_Y≈520, HOOK x=40 y≈1010
# kepala rendah dalam satu shot (tajuk kena dagu) → mula tajuk + label pada potongan shot berikutnya
# kapsyen atas kain bercorak → semua perkataan putih (False)
# kapsyen atas rumput/ranting → kata kunci putih (False), bukan hijau
# mencangkung, kepala di bucu atas (shot lebar + punch-in) → HEAD_Y≈800 (hook kanan atas OK kalau tak tutup muka)
# duduk atas produk, kepala di atas frame → HEAD_Y≈640, HOOK x=40 y≈880 (y 1150 kena kapsyen 1380)
# berdiri, kepala di atas, produk dipegang ke kanan + punch-in (dagu ~780) → HEAD_Y≈870, HOOK x=40 y≈880
# kepala di bucu atas + produk dipegang di dada → HEAD_Y≈1450 (bawah produk), CAPTION_Y≈1640, HOOK x=40 y≈1250
# berdiri, kepala dekat atas, produk dipegang di dada (~560-1070) → HEAD_Y≈1110 (perut), CAPTION_Y≈1450
# berdiri di KIRI, langit kosong di kanan → HOOK x≈530 y≈80 (kanan atas, tajuk pendek)
# berdiri di KANAN, produk besar di kiri → HOOK x=40 y≈470, HEAD_Y≈560 (bawah dagu)
# sama, tapi dinding kosong di bawah papan → semua teks atas dinding: HOOK x=40 y≈1060, HEAD_Y≈1180, CTA y≈1150 photo_y≈1130, cover y≈1130 (scaffolding_lipat.py)
# dinding kelabu cerah di belakang teks → CAPTION_PILL = True + TXT_SHADOW pekat, bukan SHADE (jalur gelap)
# kerusi besar dibuka di depan badan, dinding kiri atas kosong → teks atas kain (LABEL_Y≈1170, HEAD_Y≈1290, CAPTION_Y≈1510, SHADE + CTA_DARK), HOOK x=40 y=40
# kain/tikar besar dibentang (dada–kaki tertutup), kepala dekat atas → teks atas kain: HOOK x=40 y≈900, LABEL_Y≈1170, HEAD_Y≈1290, CAPTION_Y≈1510, SHADE + CTA_DARK = True
# jaring lutsinar besar dibentang (pinggang–kaki) → sama macam kain besar: semua teks atas jaring (jaring_tingkap.py)
# produk jaring → PHOTO gambar gunting (crop/gunting.jpg), bukan tapak tangan (jaring tak nampak bila kecil)
# "mere-PUT" (mereput) → "-put" selepas jeda ~0.2 s BUKAN "okey": jangan masukkan dalam REMOVE
# baju dibentang depan dinding kuning (dada–lutut) → teks atas kain: HOOK x=40 y≈960, LABEL_Y≈1225, HEAD_Y≈1330, CAPTION_Y≈1530, cover y≈1290, SHADE + CTA_DARK = True (baju_microfiber.py)
# dinding kosong di kanan kepala semasa CTA → photo_y≈330, CTA y≈1200 (gambar di dinding, muka + produk nampak)
# "Apa lagi? Sementara stok masih ada…" → CTA mula pada "Apa lagi?", kicker "STOK MASIH ADA", button_at ~1 s kemudian (butang ≥ 2 s)
# "harga … berbaloi" sebelum "Berminat…" → CTA mula pada ayat harga, kicker "HARGA BERBALOI", button_at sebelum "Berminat…" (butang ≥ 2 s)
# babak akhir diambil dari jauh → CTA photo_y≈1130 (paras pinggang, tak kena dagu)
# berdiri, kepala dekat atas, pek kecil dihulur ke kanan (dada/pinggang) → HEAD_Y≈1445, LABEL_Y≈1335, CAPTION_Y≈1610, HOOK x=40 y≈1190; CTA y≈1200, photo_y≈520
# baju berbelang kuning/hijau + seluar gelap di pinggang → HEAD_Y≈1400, LABEL_Y≈1310, CAPTION_Y≈1580, HOOK x=40 y≈1040 (teks atas seluar)
# berdiri, alat kecil dipegang di dada/pinggang → HEAD_Y≈1400, CAPTION_Y≈1580, HOOK x=40 y≈1120, CTA photo_y≈860
# berdiri, kepala dekat atas, pek kecil dipegang di dada, baju gelap → HEAD_Y≈1400, CAPTION_Y≈1640, HOOK x=40 y≈1230, CTA y≈1270 (pewangi_poket_rumah.py)
# item panel: jangan "Boleh tahan" sahaja (maksud "bolehlah") → ciri lain yang disebut
# label jenama di tepi skrin + kamera bergerak → blur_label.py: beberapa --scene pendek + --fix, semak SETIAP frame di sambungan
# hook pendek terus senarai kegunaan → 2 kegunaan pertama dalam HOOK sub, seterusnya tajuk ✓
# kepala di tengah frame + ada ruang atas → HOOK x≈300 y≈30 (tengah atas; x 560 tajuk terkeluar skrin)
# banding "lama vs baru" → hook sub "Yang lama vs yang baru.", label "frame lama" + senarai ✗, panel "frame baru" menjawabnya
# banding kuantiti → "Tisu biasa?" → "1,000 saja ✗", panel "Sangat berbaloi." menjawab dengan kuantiti produk kita
# baju hijau, kepala di atas, produk di pinggang → HEAD_Y≈720 + HEADLINES putih sahaja (semua False), HOOK x=40 y≈640, CAPTION_Y≈1640
# close-up produk di paras tajuk → tiada tajuk, pil label + kapsyen sahaja
# senarai panjang + "Semua boleh." → satu PANEL (sehingga 5 item)
# berdiri, produk tergantung di pagar / paras pinggang → HEAD_Y≈1450, CAPTION_Y≈1640, HOOK x=40 y≈1290, CTA y≈1230
# baju/latar hijau di belakang tajuk → tajuk putih, ✓ sahaja hijau: G(("Gazebo", False), (" ✓", True))
# kepala di kiri/tengah, ruang atas sempit → HOOK x≈560 y≈14 (tajuk pendek sahaja)
# kepala naik kemudian dalam video → tamatkan pil label sebelum itu (jangan kena rambut)
# kad/produk putih dibuka di riba → CAPTION_Y≈1740 (1640 bertindih kad)
# berdiri, kepala dekat atas, produk di paras pinggang → HEAD_Y≈640, HOOK x=40 y≈640, CAPTION_Y≈1500
# shot dekat tangan + produk (cara guna) → tiada HEADLINES masa itu, hanya LABELS "cara guna" + kapsyen
# produk lutsinar → PHOTO masa produk depan baju (latar sekata); tajuk panel jangan ulang item 01
# ayat pujian pendek sebelum CTA → PANEL "Sangat menarik.", satu item setiap ayat (Warna dia / Dia lutsinar / Harga murah)
# mencangkung di KIRI, ada ruang atas kepala, dinding putih → HOOK x=410 y=50, HEAD_Y≈165, SHADE = True, CAPTION_Y≈1500 (contoh: drain_double_bowl_valve.py)
# kepala naik ke paras tajuk separuh ayat → tamatkan tajuk + pil label awal, kapsyen sahaja, sambung label bila kepala turun
# butang CTA < 2 s + bunyi di hujung → senyapkan raw_m.mp4, SRC_END = hujung FAIL, TAIL = hujung fail − hujung suara
# duduk di meja, produk dipegang di dada, depan meja kosong → HEAD_Y≈1620, LABEL_Y≈1530, CAPTION_Y≈1760, HOOK x=530 y=80, CTA y≈1385 photo_y≈330 (taichi_patch_meja.py)
# produk besar atas meja, orang duduk di belakang → HEAD_Y≈790, HOOK x=40 y≈1405, CAPTION_Y≈1745 (ninjago_banglo.py)
# baju krim + meja/lantai marmar cerah, produk berwarna → CAPTION_PILL, bukan SHADE (jalur gelap melintang produk)
# produk disapu pada kereta (muka hanya awal/akhir) → HEAD_Y 165, CAPTION_Y 1480, SHADE = True, HOOK x=40 y≈770
# duduk, kepala dekat atas, produk dikipas di dada, seluar gelap → HEAD_Y≈1465, LABEL_Y≈1375 (pil atas tajuk), CAPTION_Y≈1650, HOOK x=40 y≈1290, cover y≈1290 (pelekat_lipas_semut.py)
# langkah penggunaan disebut berturut-turut → satu PANEL "cara guna": tajuk = langkah utama, 01/02/03 = langkah + hasil
# duduk di lantai, produk panjang atas lantai (~1230–1800), seluar gelap → HEAD_Y≈720, CAPTION_Y≈1080, HOOK x=560 y≈60, CTA y≈1230 photo_y≈330, LABELS close-up sahaja (stand_roller.py)
# lantai cerah / tangan di belakang kapsyen → CAPTION_PILL = True + CTA_DARK = True dari draf pertama
# berdiri, kepala dekat atas, botol kecil di dada–pinggang, baju cerah → HEAD_Y≈1400, LABEL_Y≈1310, CAPTION_Y≈1580, HOOK x=40 y≈1080, SHADE + CTA_DARK = True, CTA y≈1200 photo_y≈300 photo_right≈690 (minyak_bidara.py)
# ayat sebut penyakit (depresi, darah tinggi) → maklumkan & tanya owner sebelum buang; jangan tulis dalam tajuk/panel/CTA/cover
# "harga sangat berbaloi" + pujian terus sebelum CTA → PANEL penutup "Sangat berbaloi." + 3 kelebihan
# berdiri, kepala di bucu atas, dada kosong, produk kecil di pinggang (y ≥ ~1280) → HEAD_Y≈780, LABEL_Y≈880, CAPTION_Y≈1130, HOOK x=40 y≈690, CTA y≈840 photo_y≈790, cover y≈690 (travel_adapter.py)
# baju biru/cyan cerah → tajuk + kapsyen putih sahaja (✓ hijau) + TXT_SHADOW gelap
# bahagian produk boleh buka/lipat → tunjuk skrin penuh dulu (label + kapsyen), PANEL mula selepas itu
# cover B produk kecil → frame dekat produk, teks di bahagian gelap di bawah (y≈1130, points=[])
# tangan bekerja, hampir tiada muka (gunting rambut) → HEAD_Y≈165, HOOK x=40 y≈60, CAPTION_Y≈1560, SHADE + CAPTION_PILL + CTA_DARK, CTA photo_y≈400 (mesin_rambut_kemei.py)
# skrin/lampu produk disebut selepas close-up tamat, tiada muka → VIDEO_AT supaya skrin nampak semasa disebut
# "Berminat…" dekat hujung video → CTA mula pada pujian terakhir, button_at sebelum "Berminat…" (butang ≥ 2 s)
# baju biru kehijauan cerah, kepala di atas, pek di pinggang → HEAD_Y≈720 (tajuk putih, ✓ sahaja hijau), LABEL_Y≈800, HOOK x=40 y≈745, CAPTION_Y≈1700, CAPTION_PILL + CTA_DARK (koyok_halia.py)
# tempat tampal disebut berturut-turut → satu PANEL "bila lenguh": "Cuba tampal." (Kat bahu / Lenguh betis / Sakit tapak kaki / Sebelum tidur)
# tangan + produk sahaja, produk di atas/tengah frame → HEAD_Y≈1400, LABEL_Y≈1310, CAPTION_Y≈1580, HOOK x=40 y≈1230, SHADE + CTA_DARK = True, CTA y≈1190 photo_y≈130, cover y≈1170 (puzzle_matematik.py)
# footage gelap + kebiruan → raw_b.mp4 (curves + colorbalance, arahan: puzzle_matematik.py), BRIGHTEN = None
# senarai operasi matematik → satu PANEL dengan simbol ("Tambah  +", "Tolak  −", …)
# CAPTION_PILL = True   # produk cerah/pucat (kapsyen susah dibaca) → kapsyen dalam pil gelap
# stiker putih + batu/simen cerah → CAPTION_PILL = True + CTA_DARK = True
# stiker masih dalam kertas putih → PHOTO = gambar listing yang dah dipasang (assets/products/…), potong logo penjual lain
# SHADE = True          # latar cerah/hijau di belakang tajuk & kapsyen → bayang gelap lembut (hilang semasa CTA)
# SHADE_END = 0.0       # tamatkan SHADE awal (masa SELEPAS potong, cth. dalam panel) → close-up produk/label selepas itu tak gelap
# VIDEO_AT = {5.22: 4.25}   # TIADA MUKA sahaja: {mula segmen ASAL (--plan): mula gambar} – produk yang nampak = yang disebut; audio kekal
# CTA_DARK = True       # produk cerah/pucat → bahagian bawah CTA lebih gelap
# berdiri di KIRI, kepala di atas, produk di pinggang kanan → HEAD_Y≈700, LABEL_Y≈780, HOOK x=40 y≈610, CAPTION_Y≈1640 + CAPTION_PILL (+ SHADE hanya kalau tajuk jatuh atas tingkap/latar terang, bukan baju krim saja)
# kepala bergerak naik ke tajuk → tamatkan tajuk (dan pil label) awal / lewatkan tajuk seterusnya; kapsyen teruskan
# produk putih/cerah besar (dada–pinggang) → CAPTION_Y≈1700 + mula panel awal kalau kapsyen jatuh atas putih
# ada langit atas kepala, dada tertutup produk → HEAD_Y≈80, HOOK x=40 y=40, LABELS kosong
# dinding kuning/hijau terang di belakang kepala + baju gelap → HEAD_Y≈1150 (dada), bukan atas kepala
# sticker kecil / produk nipis di pinggang → CAPTION_Y≈1780 (bawah produk), CTA y≈975 photo_y≈665 photo_h≈235 (atas produk)
# dinding kosong atas kepala di awal, kepala naik kemudian → HOOK x=40 y=40, tamat sebelum kepala sampai ke kad
# kamera bergerak: kepala di bucu atas / close-up dulu, kemudian shot lebar → HOOK x=40 y≈690, HEADLINES mula pada shot lebar sahaja, HEAD_Y≈110
# produk putih + dinding/meja cerah → CAPTION_PILL = True + SHADE = True, CAPTION_Y≈1640
# senarai warna terus sebelum CTA → satu PANEL "Pelbagai warna." (sehingga 5 item), tiada kapsyen
# produk di pinggang semasa CTA → CTA y≈1250; cover y≈1330–1350
# berdiri, kepala di atas, produk di pinggang, kemudian close-up tanpa muka → HOOK x=40 y≈1370 (bawah produk), CAPTION_Y≈1720, HEAD_Y≈165, HEADLINES + LABELS hanya masa TIADA muka (slipper_viral.py)
# CTA: produk di pinggang + dinding kosong tepi kepala → photo_y≈300, CTA y≈1290, CTA_DARK = False
# awal video gelap, bahagian lain cerah → cerahkan berasingan (curves + enable ikut masa) dalam raw_b.mp4, BRIGHTEN = None (arahan: paip_singki_bengkuk.py)
# produk di pinggang sampai bawah frame + muka di atas → pil LABELS di dada (LABEL_Y≈1010), tiada kapsyen pada ayat pendek itu
# close-up produk penuh frame, tiada muka → tajuk atas sahaja (HEAD_Y≈165), tiada kapsyen; tamat sebelum muka masuk
# paip boleh bengkuk dipegang di dada/pinggang semasa CTA → CTA y≈1325, photo_y≈790
# berdiri, stand/bingkai besar di pinggang, dada kosong → HEAD_Y≈850, CAPTION_Y≈1690 + CAPTION_PILL + CTA_DARK; stand diangkat ke dada → tiada tajuk, pil label + kapsyen (stand_laras.py)
# dinding kosong atas kepala ~2 s pertama sahaja → HOOK x=40 y=60 end≈2.05, kegunaan pertama terus jadi tajuk ✓
# mop/alat lantai, kebanyakan shot tiada muka → HEAD_Y≈165, HOOK x=40 y≈60, CAPTION_Y≈1720 + CAPTION_PILL, CTA y≈1230 photo_y≈100 (mop_putar.py)
# kepala di bucu atas dalam mana-mana shot + tajuk di atas → JANGAN guna SHADE (muka gelap), guna TXT_SHADOW
# CAPTION_Y = 1380    # kapsyen (paras produk/pinggang); CAPTION_Y_PANEL = 1730 semasa panel
# alat bertangkai panjang (penyapu/mop) + kamera banyak bergerak → HEAD_Y≈700, CAPTION_Y≈1640 + CAPTION_PILL, HOOK x=40 y≈14 (tamat ~2.7 s), CTA y≈1190 photo_y≈780, cover y≈730 points=[] (penyapu_set.py)
# produk dilipat/dibuka di paras tajuk → tiada HEADLINES, pil label "boleh lipat" + kapsyen sahaja
# PHOTO produk kelabu/gelap → frame atas lantai cerah, bukan depan almari gelap
# blur_label.py + kamera laju → frame rujukan pegun, templat = objek sebelah label, semak semula selepas SETIAP potongan
# duduk, produk di riba, ada ruang atas kepala → HEAD_Y≈165, CAPTION_Y≈1690 (bawah produk)
# duduk di luar rumah, banyak langit atas kepala → HEAD_Y≈165, HOOK x=40 y≈60, CAPTION_Y≈1510 (atas seluar gelap), CTA y≈1250 photo_y≈400 (gambar di langit)
# "apa jadi lepas guna" → PANEL tajuk = hasil ("Dia akan melekat."), item = langkah ikut urutan (jangan ulang hasil)
# senarai perisa/warna → satu HEADLINES ✓ setiap item, TIADA kapsyen semasa senarai (ulang tajuk + kena produk)
# demo sinki/paip: muka kiri atas, paip di tengah → HEAD_Y≈1400, LABEL_Y≈1290, CAPTION_Y≈1580, SHADE = True, HOOK x=430 y=36, CTA y≈1200 photo_y≈330 (paip_sinki_berkembar.py)
# botol hijau berjenama di latar + kamera bergerak → tools/blur_green.py; muka gelap depan jubin putih → tools/prep_bright.sh --soft

# berdiri, kepala dekat atas, produk besar di pinggang, dada kosong → HEAD_Y≈640, LABEL_Y≈730, CAPTION_Y≈1700, HOOK x=24 y=40, CTA y≈1270; cover y≈440–520 points=[] (stand_peti.py)
# muka turun semasa CTA → photo_y≈80, photo_right=30, photo_w=310, photo_h=235 (bucu kanan atas)
# jenama kecil pada permukaan licin gelap (pintu peti sejuk) → tools/blur_logo_flat.py dahulu
PHOTO = dict(at=0.0, crop=(40, 830, 1000, 760))   # gambar produk (masa ASAL, crop dalam 1080×1920); sepasang tegak (kasut) → ≈900×1000
# seluar panjang / produk tinggi → seluruh produk + ruang putih kiri kanan (pad 500:380), jangan potong di lutut
# ada gambar listing owner → PHOTO = dict(file="styles/style-1/projects/<nama>_assets/<gambar>.jpg") (dari root repo)
G = lambda *p: list(p)   # [("teks", hijau?)]
CAPTIONS = [  # (group_end, [(perkataan, mula, hijau?)])  – 1–3 perkataan; tiada semasa CTA (auto)
]
HOOK = dict(end=3.4, x=40, y=110, kicker="<kicker kecil>", title="<tajuk.>", title_at=0.3,
            sub=[(G(("Pelbagai ", False), ("warna", True)), 1.2)])
LABELS = [  # (mula, tamat, teks)
]
HEADLINES = [  # (mula, tamat, [("teks", hijau?)]) – satu baris, ≤ ~16 huruf
]
PANELS = [  # panel navy skrin penuh + senarai 01/02/03 + gambar produk + PiP
    # beberapa pujian pendek berturut-turut → satu panel: tajuk = pujian pertama ("Sangat harum."), 3 item dari ayat lain (jangan ulang tajuk)
    # sebab + hasil ("dalam lubang, jadinya cepat kering") → tajuk = hasil, 3 item = sebab; mula panel di sempadan kapsyen
    # dict(start=, end=, label="spesifikasi", title=("Panas", "5 jam"), items=[(masa, "01", "teks"), ...]),
]
# SFX_QUIET = [(mula, tamat)]   # ayat penting (cth. "sangat sesuai") → tiada whoosh/pop menutup suara
CTA = dict(at=0.0, y=1150, kicker="<KICKER>", name=[G(("Nama", False)), G(("Produk", True))],
           desc=G(("Ciri 1. ", False), ("Ciri 2", True), (".", False)), button="Tekan beg kuning", button_at=0.0)
# produk dipegang di kanan semasa CTA → photo_y≈560 (kurang menutup produk di tangan)
# produk dibuka di dada semasa CTA + ruang kosong di kanan kepala → photo_y≈330 (tepi kepala, tak tutup produk/muka)
# CTA pilihan: photo_y=680, photo_right=40, photo_w=340, photo_h=255 (gambar produk paras dada kanan – jangan tutup muka)
COVERS = [  # at = masa ASAL; A = pandang kamera + produk penuh, B = sudut lain/kegunaan
    # nama produk panjang (3 baris) → y≈1200 + points=[] (teks tak terkeluar di bawah)
    # produk di riba tertutup teks → y≈600 (blok teks naik ke paras dada, bawah dagu; lalai 1090)
    # produk di bawah frame → y≈610 + satu point pendek; produk di atas + meja kosong di bawah → y≈1230
    # close-up produk penuhi bawah frame → y≈240 (kiri atas) + points=[]
    # botol kecil di paras pinggang (y ~1310) → y≈740 (teks bawah dagu, botol nampak)
    # produk dipegang di pinggang → y≈1180 (teks turun, seluruh produk nampak)
    # produk nipis di pinggang → points=[] + y≈940–1010 (teks atas produk, produk nampak penuh)
    # produk besar (stand/bingkai) → points=[]; produk di dada → y≈1455 (teks di bawahnya); produk di pinggang → y≈600 (teks di dada)
    # dict(at=, label="…", kicker="…", name=[G(("Nama", False)), G(("Produk", True))], points=[...]),
]
# BLUR_SHIRT = dict(...)   # owner minta kabur tulisan baju → tools/blur_shirt.py (contoh: projects/set_tap.py)
