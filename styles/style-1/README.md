# Style 1 — "Product Explainer" (gaya UI moden)

Dirender dengan **HyperFrames** (HTML → MP4): `build.py` + config projek → projek HyperFrames → `hyperframes render`.

Rujukan asal: video facemask "lawak." (Drive `1F89dXsFD8GCP3JTsKQYwjflXe1zwCAkW`).
Contoh siap: `styles/style-1/projects/boxer.py` (boxer lelaki — versi yang diluluskan user).

## Struktur video
| Bahagian | Apa | Bila |
|---|---|---|
| **Hook** | kicker kecil (cth. "seluar dalam lelaki paling") + tajuk besar 1 perkataan bold hitam + **titik merah** (cth. "selesa."). Kad gelap gaya tetingkap macOS (titik merah/kuning/hijau + nama produk) dengan **2 atau 3 pilihan** (3 pilihan bila ayat pembuka sebut 3 perkara — cth. "kapal / superhero / gabung mainan lain", kad sampai ~7s; produk serbaguna yang sebut tempat guna → 3 tempat "Kemping / Memancing / Rumah", kicker "kerusi lipat" + tajuk "serbaguna." (video kerusi lipat); **video "cara guna"** (ayat pembuka "tengok cara nak guna … buka … duduk") → kicker "<produk> · cara" + tajuk "guna." dengan pilihan = langkah yang disebut, cth. "Buka / Duduk", `projects/toilet_v2.py`; ayat pembuka senarai siapa yang sesuai guna → 3 pilihan sasaran pengguna, cth. "Orang tua / Sakit lutut / Ibu mengandung" dengan tajuk "keuzuran.", rujukan `projects/toilet.py`; **ayat pembuka sebut 4 masalah** → ambil 3 sahaja untuk pilihan kad, yang ke-4 tinggal dalam kapsyen, cth. "Sakit lutut / Lenguh bahu / Sakit pinggang" ("wanita yang period" kapsyen sahaja), kicker "beg terapi garam untuk" + tajuk "lenguh.", `projects/terapi_garam.py`; **ayat pembuka pendek sebut nama produk + 2–3 ciri** (cth. "Seluar trek, kain payung, sangat selesa pakai, dia sangat kuat") → 3 pilihan = ciri-ciri itu "Kain payung / Selesa pakai / Sangat kuat", kicker "seluar trek, kain" + tajuk "payung.", `HOOK.end` = hujung ciri ke-3, `projects/seluar_trek_payung.py`; **ayat pembuka sebut nama produk + nama lain orang panggil** ("Penggali lubang, ataupun orang kampung panggil 'cok betul'") → 2 pilihan = 2 nama itu "Penggali lubang / Cok betul", kicker "cangkuk penggali" + tajuk "lubang.", `projects/penggali_lubang.py`) `01`/`02`/`03` (kad tinggi sendiri ikut bilangan pilihan) — pilihan bertukar biru tepat bila perkataan itu disebut (`select_at` ikut masa sebenar) | sepanjang ayat pembuka (~3–6s); **boleh dipanjangkan (cth. ~8s)** supaya kedua-dua pilihan sempat disebut — `HOOK.end` = hujung ayat yang sebut pilihan ke-2 |
| **Kelebihan 1/3, 2/3, 3/3** | progress bar biru nipis di atas + label monospace gelap `kelebihan 1 / 3` atau **`tip 1 / 3`** (video tip / cara guna) (nombor biru) + subtajuk pendek. Sticker putih condong sikit, bertindan ke bawah (kiri atas), keluar tepat bila disebut. Senarai pendek yang disebut berturut (cth. "tak koyak / tak bocor / tak basah ✓") → **3 tingkat** y 260 / 340 / 420, sudut berselang 2 / −1.5 / 1.5. Sama untuk **nilai yang disebut satu-satu** (cth. "30 minit / 45 minit / 60 minit ✓", "level 1 / level 2 / → level 9 ✓" — `projects/terapi_garam.py`), setiap satu keluar bila disebut. Teks sticker **pendek** (cth. "tak licin ✓", bukan "simen basah? tak licin ✓") — semak still: kalau sticker terkena muka (muka di atas kiri frame), pendekkan teks; kalau masih kena muka (muka kiri atas), pindah sticker ke **kanan** (x 720 / 760, y 260 / 340 — `projects/ninjago_kapal.py`). **Senarai 3 tingkat yang tingkat ke-3 kena muka/mata** → simpan 2 sticker sahaja; perkara ke-3 cukup pada subtajuk seksyen (jangan ulang sebagai sticker) — `projects/umpan_tikus.py`. Bulatan biru + label untuk tunjuk bahagian produk (pilihan) | ikut isi percakapan |
| **CTA** | tajuk besar — **utamakan perkataan yang disebut di hujung video** (cth. "murah." bila dia kata "harga sangat murah"), kalau tiada baru ulang tajuk hook (cth. "selesa.") + kad gelap: nama produk, tag monospace `a · b · c` (**maks 3 tag, 1–2 perkataan setiap satu** — supaya tak terkeluar kad), butang. TikTok Shop → butang **kuning "Tekan beg kuning ↓"** (teks gelap). Lain-lain → merah "Link dekat bawah ↓" | ~2s terakhir, **potong sejurus selepas "beg kuning"** (`SRC_END` = hujung SUARA "kuning" + ~0.5 s, `TAIL = 0.45` — build.py memudarkan suara 0.4 s terakhir, ekor lebih pendek memudarkan "-ning", `projects/soldering_iron_v2.py`; `TAIL = 0` / +0.1 s membuat suku kata akhir terputus, `projects/gris_pintu.py`; jangan lebih — owner tak mahu hujung senyap, video sekop). Nama produk panjang → font kad mengecil sendiri. **Orang duduk / produk dipegang atau diletak di riba-dada → `card_y=1460`** (terus, bersama `CAPTION_Y = 900`) (lalai 1180 menutup produk). **Speaker sebut CTA tanpa "beg kuning"** (cth. "dapatkan di belakang ni") → kapsyen terakhir tetap ditulis **"dapatkan di beg kuning"** (`projects/penutup_lubang_air.py`) |

**Produk terbentang di lantai (tikar dll.) + kepala tinggi dalam frame semasa hook** → tajuk di atas menutup muka: letak tajuk hook
di BAWAH, atas produk, bawah kapsyen: `HOOK y=1190`, `CARD_Y = 1480` (y 940 terlalu tinggi – tajuk hitam hilang atas seluar gelap), `projects/tikar_kemping.py`.
**Produk waterproof / dua keadaan dibanding** ("belah bawah basah, belah atas tak basah") → 2 pilihan kad = dua keadaan itu
"Bawah: basah / Atas: tak basah", kicker nama produk, tajuk "waterproof.", `projects/tikar_kemping.py`.

**Muka tinggi semasa hook + baju cerah** → tajuk pendek putih di paras dada: `HOOK y=640, title_color=(255, 255, 255)`, `CAPTION_Y = 940`;
CTA `title_y=200, card_y=1460`, `projects/magnetic_frame_v3.py`.
**Produk rata yang disebut saiznya (frame, poster)** → kicker "<produk> saiz", tajuk = saiz ("A3."), pilihan kad = saiz + contoh isi
"Saiz A3 / Poster lukisan"; sahkan saiz dengan owner masa preview, `projects/magnetic_frame_v3.py`.
**"lekat kat mana-mana tempat yang sesuai" disebut tepat sebelum CTA** → tajuk CTA "sesuai.", `projects/magnetic_frame_v3.py`.
**Cover: orang berdiri, produk di paras perut** → `text_up=10` (teks bawah dagu), `projects/magnetic_frame_v3.py`.

**Duduk pegang kipas pelekat, muka naik turun dalam frame** → tajuk hook putih di dada (`HOOK y=630`, tamat sebelum muka turun ke tajuk),
beberapa `CAPTION_Y_RANGES` ikut muka/produk, CTA `title_y=200, card_y=1460`; pembukaan pendek → 2 pilihan kad, ayat seterusnya jadi sticker
sebelum "kelebihan 1 / 2"; cover `text_up=-620` (produk di perut) / `60` (pelekat terbuka di bawah), `projects/pelekat_tikus_v2.py`.

## Kapsyen
- **Tanpa kapsyen**: `CAPTIONS = []` (cth. video sabun – owner minta buang subtitle tengah).
- Ikut suara, **1–3 perkataan** satu masa, muncul ikut masa sebenar setiap perkataan (Whisper).
- **Jangan pisahkan "tak"/"tidak"/"bukan" daripada kata kerjanya** — "tak akan mati" satu kumpulan, bukan "… dia tak" + "akan mati dalam rumah" (maksud jadi terbalik). Rujukan: `projects/umpan_tikus.py`.
- Putih, Inter Bold 60, bayang lembut + outline nipis gelap.
- **Kedudukan: ATAS, paras dada, `CAPTION_Y = 680`** (pilihan user, video Tai Chi) — di bawah sticker/tajuk, tak tutup muka.
  **Orang berdiri yang kerap tunduk melihat produk di tangan** (muka turun ke paras 680) → `CAPTION_Y = 740` (video dawai ampaian `projects/dawai_ampaian.py`).
  **Orang berdiri yang rapat ke kamera** (dagu turun ke y ~855, kapsyen 680–790 kena mulut) → `CAPTION_Y = 890`; semak still saat paling rapat, dan pastikan kapsyen tak tutup bahagian penting produk (cth. lampu), `projects/testpen.py`.
  **Orang duduk bersila di lantai, jauh dari kamera** (produk terbentang di depan) → `CAPTION_Y = 800` + `PUNCH_Y = 0.12` (punch-in tak naikkan kepala ke label), `projects/tikar_kemping.py`.
  Semak stills: kalau masih kena dagu/mulut, turunkan sikit (700–760 — cth. orang duduk tapi muka masih tinggi: 760, video sarung telefon); kalau muka rendah dalam frame (orang duduk, kamera tinggi), turunkan ke dada `CAPTION_Y = 900` (video kain lap dapur). **Orang duduk atas produk (kerusi dll.) atau duduk dengan produk di riba → terus `CAPTION_Y = 900`** (video kerusi lipat, beg terapi garam `projects/terapi_garam.py`). Projek lama (boxer, perancah) kekal 1780.
- Kata kunci diwarnakan: biru-ungu `(110,123,255)` secara default; **kuning `(255,212,59)` automatik** bila baju/latar biru di paras kapsyen (`build.py` kira piksel biru ≥ 10 % — termasuk baju corak biru) **atau baju ungu / ungu-kelabu** (piksel ungu ≥ 15 % — `projects/penggali_lubang.py`) **atau baju merah/marun** (piksel merah ≥ 20 % — `projects/jag_tyeso.py`); keputusan dicetak. Paksa dengan `CAPTION_ACCENT = (…)` dalam config projek. **Baju biru muda yang hanya nampak sebahagian video** (cth. masa CTA) boleh terlepas had (build cetak ~9 %) → paksa kuning `(255, 212, 59, 255)`, `projects/clog_remover.py`. **Produk ada bahagian biru di paras kapsyen** (zip beg, pam) tapi auto masih pilih biru (kesan < 10 %) → paksa `CAPTION_ACCENT = (255, 212, 59, 255)`, `projects/beg_vakum_v2.py`.
  **Kapsyen jatuh atas produk/pakaian hitam** (cth. seluar trek hitam) → biru-ungu susah dibaca: paksa kuning `CAPTION_ACCENT = (255, 212, 59, 255)`, `projects/seluar_trek_sekolah.py`. **Produk/kain hijau di paras kapsyen** (biru tenggelam, tidak dikesan auto) → tetapkan sendiri `CAPTION_ACCENT = (255, 212, 59, 255)`, `projects/tikar_camping.py`. **Produk ungu/biru di tangan, di belakang kapsyen** (auto boleh terlepas sebab ia lihat baju/latar) → paksa kuning `CAPTION_ACCENT = (255, 212, 59, 255)`, `projects/guard_lutut_v3.py`. **Baju kelabu-biru** (auto 0 %) → paksa kuning yang sama, `projects/soldering_iron_v2.py`. **Baju kelabu/khaki + latar hijau** → biru kurang jelas, paksa kuning yang sama, `projects/pewangi_poket_v2.py`.

- **Produk lebar dipegang di dada (kipas pelekat)** → kapsyen di bawah produk `CAPTION_Y = 1160`, CTA `title_y=1310` putih, `card_y=1460`; 3 sticker di atas produk y 225 / 295 / 365; cover `text_up=-480`, `projects/pelekat_lipas.py`.

## Potongan (wajib setiap video)
- **Bunyi/perkataan lain < 0.45 s selepas perkataan CTA terakhir** → senyapkan audio video asal selepas perkataan itu dahulu (`volume=0:enable='gte(t,T)'`), guna fail itu sebagai RAW; jangan pendekkan ekor. Rujukan: `projects/pelekat_lipas.py`.
- Buang **senyap > 0.3s** (auto, `build.py`).
- Buang **"aaa", "eh", "emm", "okay"** — semua filler.
- Bunyi pendek perlahan antara ayat ("ha", "okay" 0.1–0.3s) selalunya **tak dikesan** bila transkrip video asal (bising).
  Selepas `--cut-audio`, transkrip **suara bersih** dengan `--keep`: setiap `[FILLER]` dicetak bersama `REMOVE ≈ (asal_a, asal_b)` — masukkan dalam `REMOVE`, ulang sampai tiada filler.
- **"Aa" pendek sebelum perkataan yang Whisper tak tulis** ("aa kita", "aa mana-mana") → semak spektrogram setiap awal ayat (blok rata ~0.1–0.25 s), potong sehingga celah sebelum perkataan. Rujukan: `projects/pelekat_tikus_v2.py`.
- Buang **ulangan / gagap / ayat tak habis** — simpan sebutan TERAKHIR yang lengkap.
- **"aa" yang melekat pada perkataan** ("aa dalam ni", "aa dia") → potong "aa" sahaja, perkataan kekal: cari lekuk tenaga / sempadan pada spektrogram (`showspectrumpic`) dan tamatkan `REMOVE` di situ (tepat ~0.01–0.03 s), kemudian transkrip semula. Rujukan: `projects/beg_vakum_v2.py`.
- **Ayat penutup/CTA diulang beberapa kali** ("berminat dengan … ni" ×3, "dapatkan" tak habis) → buang SEMUA cubaan awal dengan satu `REMOVE`, simpan hanya take terakhir yang lengkap sampai "… beg/bakul kuning".
- Setiap jump cut tukar zoom (punch-in 1.08) supaya nampak sengaja. Fokus ke atas (muka, `PUNCH_Y = 0.25`); **video tanpa muka (tangan + produk sahaja) → `PUNCH_Y = 0.5`** (ke tengah, produk). Muka hanya di awal & hujung, tengah video tangan + produk → `PUNCH_Y = 0.4` (`projects/ninjago_kapal.py`).
- Potong hujung bila orang keluar frame / kamera jatuh.

- **Suku kata "-ka" dalam "buka" kadang dikesan sebagai "okay"** → jangan potong; banding dengan "buka" lain dalam video yang sama (tenaga/spektrogram). Rujukan: `projects/magnetic_frame_v3.py`.

## Bunyi: suara utama sahaja (wajib)
- Bunyi latar yang tak perlu (angin, kipas, jalan raya, dengung, bunyi lain) **dibuang** — auto dalam `build.py`:
  highpass 80 Hz → RNNoise (`arnndn`) → lowpass 12 kHz → −14 LUFS. Video dibisukan; suara bersih main sebagai trek sendiri.
- Kalau masih ada bunyi lain yang kuat (muzik, orang lain bercakap), potong bahagian itu atau tanya user.

## Kecerahan (wajib)
- Video **gelap mesti dicerahkan**. `build.py` ukur purata luma (YAVG 0–255); bawah **100** (`DARK_Y`) → exposure/shadows dinaikkan
  melalui `hyperframes media-treatment` (exposure = (118 − YAVG)/85, had 0.15–0.8).
- Semak gambar frame: masih gelap atau terlalu putih → tetapkan `BRIGHTEN = {"exposure": …, "shadows": …, "blacks": …}` dalam config; `BRIGHTEN = None` untuk matikan.
- **Footage malam + orang/produk disuluh lampu** (cth. video lampu suluh): auto (~0.5) buat muka/baju terlalu putih di bahagian
  yang terang → guna `BRIGHTEN = {"exposure": 0.35, "shadows": 0.25, "blacks": 0.05}`. Rujukan: `projects/lampu_lens.py`.
- **Footage dalam bilik dengan dinding/latar kuning (sedikit gelap, YAVG ~90)**: auto (~0.3) buat dinding kuning pudar/terlalu putih → cerahkan sedikit sahaja `BRIGHTEN = {"exposure": 0.2, "shadows": 0.2, "blacks": 0.05}`. Rujukan: `projects/magnetic_frame.py`.
- **Muka gelap di depan dinding cerah** (auto kata "ok" sebab dinding naikkan YAVG, cth. 101) → tengok muka dalam still, bukan nombor sahaja; set `BRIGHTEN = {"exposure": 0.3, "shadows": 0.25, "blacks": 0.05}`. Rujukan: `projects/beg_vakum_v2.py`.
- **Dapur/bilik dinding kuning, muka gelap (cahaya dari belakang) walaupun YAVG okay (~112, auto tak buat apa-apa)** → cerahkan sikit juga:
  `BRIGHTEN = {"exposure": 0.2, "shadows": 0.25, "blacks": 0.05}`. Rujukan: `projects/guard_lutut_v3.py`. Baju dan muka dua-dua gelap → lebih sikit: `BRIGHTEN = {"exposure": 0.25, "shadows": 0.35, "blacks": 0.05}`, `projects/pewangi_poket_v2.py`.

## Plate nombor kenderaan (wajib tutup)
- Kalau plate kereta/lori/pikap nampak dalam footage, **kaburkan dulu** sebelum `build.py`:
  `.venv-style1/bin/python -I styles/style-1/tools/blur_plate.py <raw.mp4> <raw_noplate.mp4> --ref <saat plate jelas> --box x,y,w,h`
  (kotak huruf plate, piksel 1080×1920). Plate diikut dengan padanan templat + gerakan kamera; plate separuh di tepi frame
  → tambah `--anchor saat:x,y,w,h`. Lihat `--check check.jpg` dan semak setiap 0.2 s bila plate masuk/keluar frame.
- Guna `raw_noplate.mp4` sebagai RAW untuk `build.py` dan `cover.py`. Rujukan: `projects/bar_ratchet.py`.
- **Plate sangat kecil (~20 px, kereta jauh di latar)** → `blur_plate.py` tersasar (kotak lari ke muka/baju). Guna
  `styles/style-1/tools/blur_plate_small.py <raw> <out> --ref T --car x,y,w,h --plate x,y --from A --to B --region x0,y0,x1,y1`
  (templat = bahagian depan kereta, cari dalam kawasan kecil sahaja, tempoh tertentu sahaja); boleh dijalankan atas output
  `blur_plate.py`. Lihat `--check`. Rujukan: `projects/seluar_trek.py` (kereta putih kanan belakang masa CTA).
- **Kamera bergerak laju / malam, `blur_plate.py` tersasar (kotak ke baju, rumput) atau terlepas plate** → guna
  `styles/style-1/tools/blur_plate_track.py <raw> <out> --range A:B --seed T:x,y,w,h [--seed …] [--range … --seed …]`:
  hanya tempoh `--range` diproses; setiap `--seed` = kotak huruf plate yang ditanda sendiri (crop frame raw) dan dijejak
  setempat ke depan/belakang. Kamera laju → beri seed setiap ~0.1 s. Semak output setiap 0.1–0.2 s; plate masih nampak →
  tambah seed. Rujukan: `projects/lampu_lens.py`.
- **Kereta di LATAR sepanjang video, orang/kamera banyak bergerak (kereta kadang besar, kadang kecil, kadang separuh di
  tepi frame)** → `blur_plate.py` tersasar ke muka/langit/jeans. Guna
  `styles/style-1/tools/blur_plate_car.py <raw> <out> --ref T --car x,y,w,h --plate x,y,w,h [--plate-tpl x,y,w,h] --check c.jpg`:
  templat belakang kereta + templat sekitar plate, seluruh frame, skala 0.4–1.9, padanan ≥ 0.75 + mesti ada warna kereta
  (`--hue`, biru 98–114) di sekitar plate; frame tanpa padanan → sandaran blob warna kereta (kotak dari atas bumper).
  Kereta putih/kelabu → `--no-color`. Lepas itu crop frame berisiko (kereta masuk di tepi frame, pan laju) dan pastikan
  plate kabur — termasuk frame cover. Rujukan: `projects/toilet_v2.py` (kereta biru di belakang pagar).
- **Plate kecil yang sekejap nampak, sekejap terlindung di belakang tangan/badan** → tool jejak hilang jejak. Tulis laluan
  plate dalam config `PLATES = [(lebar, tinggi, [(t, cx, cy), …]), …]` (satu entri setiap kemunculan, titik setiap ~0.1–0.15 s)
  dan jalankan `styles/style-1/tools/blur_plate_manual.py <raw> <out> <config projek>`; kulit di depan plate tak dikaburkan.
  Semak crop output setiap 0.04–0.1 s. Rujukan: `projects/seluar_trek_sekolah.py`.
  Juga untuk plate kecil (~25 px) beberapa kereta serentak bila kamera bergerak: titik setiap ~0.2 s, kotak 54x30, `projects/clog_remover.py`.
- **Semak plate sekali lagi pada frame cover** (crop tepi kiri/kanan frame pada masa `COVERS.at`) sebelum render final — plate kecil di tepi frame (motosikal di belakang) mudah terlepas dalam contact sheet. Rujukan: `projects/toilet.py`.

## Bahagian "masalah" sebelum kelebihan (bila video banding produk biasa vs produk ni)
- Bila pembuat video sebut masalah produk biasa (cth. lighter gas: "habis gas, buang", "angin, tangan basah, api tak hidup"),
  letak **3 sticker masalah** (`STICKERS`, x 50/80/110, y 260/340/420) bertanda **✗** pada masa ia disebut — **sebelum** `SECTIONS` bermula.
- Dalam seksyen kelebihan yang menjawab masalah itu, ulang perkara sama dengan **✓** (cth. "tangan basah ✓", "tahan angin ✓").
- Teks hanya dari apa yang disebut. Rujukan: `projects/lighter.py`.
- Bila perbandingan dengan produk biasa disebut **di hujung** (selepas kelebihan, sebelum CTA), jadikan ia seksyen terakhir:
  `"kelebihan", "3 / 3", "berbanding <produk> biasa"` dengan 3 sticker **✗** (masalah produk biasa) muncul bila disebut.
  Rujukan: `projects/tali_ampaian.py`.
- Perbandingan pendek **di dalam satu kelebihan** → 2 sticker bertindan di situ: "<produk> biasa:" kemudian "<masalah> ✗"
  (cth. "test pen biasa:" / "kena sentuh wire ✗"), setiap satu keluar bila disebut. Rujukan: `projects/testpen.py`.

## Visual lain
- **Gambar produk dari owner** (gambar listing yang owner hantar dalam chat): crop bahagian produk/penggunaan (buang bar telefon, butang "Find similar products"; potong bulatan/kolaj yang terpotong), simpan dalam `projects/<nama>_assets/`, dan senaraikan dalam `PHOTOS = [(mula, tamat, "<nama>_assets/x.jpg", x, y, lebar, sudut)]`. Kad putih (padding 12px, sudut bulat, bayang) senget ±2.5–3°, di kanan bawah kapsyen (y ≈ 770; `CAPTION_Y = 740` → y ≈ 830 supaya tak bertindih kapsyen, `projects/beg_waterproof.py`; **orang duduk, `CAPTION_Y = 900`** → y ≈ 990, gambar potret lebar 260 (supaya tak kena kad hook 1420), gambar landskap lebar 420, `projects/guard_lutut.py`; x 520–680, lebar 340–520 — potret sempit 340, segi empat 500–520), pop + bunyi "pop" automatik **bila ayat yang sepadan disebut** (cth. "tanam pokok" → gambar kerja ladang, "besi tebal" → gambar ukuran/ketebalan, "pijak" → gambar but pijak sekop, "heavy duty" → gambar "lebih kuat"). Gambar yang tiada ayat sepadan — jangan guna. **Gambar listing yang tunjuk fakta yang speaker tak sebut** (cth. "75kg", "waterproof", carta saiz, "odor-free") — jangan guna; guna hanya gambar yang isinya sepadan dengan ayat yang disebut, `projects/beg_besar_zip.py`. Elak bertindih kad hook (y 1420) dan kad CTA (rujukan `projects/cangkul.py`). **Orang berdiri jauh di awal video (muka sekitar y 700)** → gambar semasa hook di y ≈ 1050 (bukan 770, kena dagu), masih di atas kad hook, `projects/tali_dawai_ampaian.py`. **Buang logo jenama / banner kedai** (cth. "WINAR", mahkota + "COD", "24 Jam Fast Shipping") semasa crop — ambil bahagian produk sahaja. **Simpan semua gambar owner untuk video akan datang:** gambar crop dalam `projects/<nama>_assets/` + screenshot asal penuh (termasuk yang tak dipakai) dalam `projects/<nama>_assets/asal/` dengan nama bermakna (cth. `1_utama.jpg`, `7_haiwan.jpg`), dan push config + folder gambar ke `main`, `projects/tali_dawai_ampaian.py`. **Produk sama pernah diedit & owner tak hantar gambar baru** → tawarkan guna semula gambar `<projek lama>_assets/` (padankan dengan ayat video baru) — `projects/penggali_lubang.py` guna `cangkul_assets/`.
- **Kedudukan gambar produk ikut keadaan** (`projects/kiub_rubik_v2.py`):
  - **Kad hook (y 1420) menutup produk yang dipegang rendah** → letak gambar listing produk semasa hook, di bawah kapsyen (y 850, x 620, lebar 370, `CAPTION_Y = 740`), supaya produk tetap nampak.
  - **Close-up tangan + produk (muka tiada dalam frame)** → gambar di **atas kanan** (y 290, x 560, lebar 440), sticker di kiri (x 50, y 270) — tangan/produk tak tertutup.
  - **Orang berdiri, muka kiri atas, produk di tengah bawah** → gambar **melintang** di atas kanan (y 280, x 580, lebar 440) dan sticker **di bawah gambar** (y 590, x 640); tamatkan sticker atas sebelum gambar keluar. Kalau sticker atas perlu kekal, letak gambar di kanan bawah produk (y 1430, x 610, lebar 390).
- **Perkataan besar sekejap** di tengah video (`BIG_WORDS = [(mula, tamat, "berbuih", True)]`, `True` = titik merah): hitam bold 170px di atas (y ≈ 340), bunyi whoosh/drop automatik. Letak bila tiada sticker supaya tak bertindih (rujukan: video rak besi "store", "4 layer", "ngam."). **Kalau perkataan besar jatuh dalam seksyen yang ada sticker, tamatkan sticker sedia ada sebelum perkataan besar mula** (tamat ≈ mula BIG_WORD − 0.05 s), dan sticker yang muncul selepasnya ambil tempat atas (y 260) — sticker di y 260–420 bertindih dengan perkataan besar (y ≈ 340), `projects/seluar_trek_payung.py` ("selamat."). Bila speaker sebut kekuatan produk tepat sebelum CTA (cth. "sangat kuat") → perkataan besar "kuat." pada perkataan itu, tamat bila CTA mula (video kerusi lipat). Bila speaker sebut "lebih menjimatkan kos" sebagai kelebihan → perkataan besar "jimat." pada "menjimatkan" (tiada sticker semasa itu), `projects/magnetic_frame.py`. **Satu perkataan pendek sahaja** (≤ ~9 huruf, cth. "duduk." bukan "tandas duduk") — dua perkataan panjang terlalu lebar dan terpotong di tepi frame. **Jangan guna bila muka berada di tengah-atas frame pada saat itu** (y ≈ 340 menutup mata) — semak still; kalau kena mata, buang perkataan besar dan biar sticker sahaja (video dawai ampaian). Orang berdiri dengan muka tinggi di hujung video (cth. "lagi kemas" sebelum CTA) → buang perkataan besar dan letak CTA `title_y=840, card_y=1460`, `projects/beg_besar_zip.py`.
- **Kad hook** default `CARD_Y = 1420` (lebih rendah) supaya produk yang dipegang tak tertutup — semak stills, naikkan kalau kad tutup produk di bawah.
- **Muka sangat tinggi semasa hook sampai tajuk menutup mata** (kalau cuma kena kepala, `HOOK y=70` cukup) → tajuk hook diturunkan terus di atas kad: `HOOK y=1185`, `CARD_Y = 1450`; kapsyen kekal 680, `projects/pewangi_poket_v2.py`.
- **Produk dipegang di paras dada** (gambar di y≈770 menutup produk) → `PHOTOS` di kanan bawah, bawah tangan: x≈600, y≈1230, lebar 400, selepas kad hook hilang, `projects/pewangi_poket_v2.py`.
- Gradient putih lembut di atas (supaya tajuk gelap jelas), zoom perlahan 4–5% sepanjang video.
- Warna: hitam `INK`, putih, biru `BLUE (66,99,235)`, merah `RED (229,72,77)`.
- Font: Inter (Bold/Display Bold/SemiBold/Medium) + JetBrains Mono — dalam `fonts/`.

## Sound effect (auto)
whoosh = tajuk & setiap seksyen (atau `SFX_WHOOSH = "drop"` → titisan air, sesuai produk air/dapur/bilik air, cth. penutup lubang air) · click = pilihan kad bertukar · pop = sticker/bulatan · ding = kad CTA.
Bunyi sintetik (`sfx.py`, fail `.wav` dalam `sfx/`), bebas hak cipta, volume di bawah suara.

## Cover photo (wajib selepas render akhir)
`tools/cover.py` jana cover TikTok 1080×1920 PNG daripada `COVERS` dalam config projek.
**Susun atur lalai (owner, video puzzle matematik – `projects/puzzle_matematik.py`):**
- `COVERS = [dict(at=5.6, name="Puzzle Matematik", points=["sambil belajar", "nombor & lambang", "operasi asas"]), …]`
- **Nama produk** guna fon tajuk Style 1 (InterDisplay Bold), **di tengah gambar**, satu perkataan sebaris (nama 3+ perkataan → **2 baris** seimbang, cth. "Tali Ampaian / Windproof", "Tai Chi / Wellness Patch", supaya tak tutup muka; paksa dengan `lines=[...]`)
  (`lines=[...]` untuk pecah sendiri), putih + bayang lembut + titik merah, 150px (auto kecil kalau panjang).
- **2–3 point penting** dalam **kotak putih**, disusun **mendatar** terus di bawah nama, tulisan lebih kecil (Inter SemiBold ≤40px, auto kecil supaya muat sebaris) — ayat dari apa yang **disebut** dalam video, jangan reka.
- Gambar penuh (tiada gradient putih atas). **Tiada** sticker condong, **tiada** pil hitam, tiada kicker.
- `at` = masa video ASAL, frame tajam; buat **2 pilihan** (A = produk + muka, B = close-up produk / hasil; tiada muka → A = produk penuh dari frame paling tajam, B = close-up sudut lain, cth. zip/detail; 3 point setiap satu). Frame suram dicerahkan sendiri.
- **Cover A: mata mesti pandang kamera** — bandingkan beberapa frame (cth. setiap 0.5–1 s di awal video) dan elak frame mata pandang ke bawah / produk. Rujukan: `projects/ninjago_rumah.py` (2.0 s pandang bawah → guna 8.0 s). **Utamakan frame orang angkat / tunjuk produk penuh sambil pandang kamera** — selalunya di bahagian CTA hujung video (`projects/terapi_garam.py`: 48.3 s); elak frame tangan bergerak kabur / mata tertutup.
- **Produk dipegang di paras perut / tengah frame (tertutup nama + point)** → cari frame produk lebih rendah dan tambah `text_up=150` dalam dict cover (nama + point naik 150px, masih bawah dagu). Semak kedua-dua PNG: produk mesti nampak. Rujukan: `projects/umpan_tikus.py` (A 37.6 s pegang produk pandang kamera, B 12.6 s tengah menabur). Kalau `text_up=150` masih tutup produk (gulungan dipegang di paras perut, muka tinggi) → `text_up=260` (teks di paras dada, bawah dagu), `projects/tali_dawai_ampaian.py` (A 44.4 s).
- **Produk dipegang di paras dada/perut dan muka di atas (text_up=150 kena muka)** → turunkan teks ke bawah produk dengan `text_up` **negatif** (−380 orang berdiri: teks di paras kaki/seluar; −420 produk nipis dipegang melintang di dada atau close-up tangan di separuh atas frame, `projects/testpen.py`; −540 close-up produk di lantai/bawah sinki: teks atas lantai). Semak PNG: produk penuh nampak, teks tak kena muka. Rujukan: `projects/sink_double_bowl.py` (A 1.0 s `text_up=-380`, B 26.6 s `text_up=-540`). Botol/produk tinggi dipegang di dada sampai paras perut → −380 masih kena bawah produk: guna `text_up=-560`; produk dipegang rendah (paras pinggang) → `text_up=-600`, `projects/botol_tyeso.py` (A 16.6 s, B 3.6 s). **Orang duduk pegang produk di paras dada/perut** → −380 masih tutup produk: guna `text_up=-560`, `projects/guard_lutut.py` (A 29.4 s, B 4.0 s). **Close-up orang mencangkung pegang drill/alat** → −380 tutup alat: guna `text_up=-560`, `projects/clog_remover.py` (B 8.6 s). **Close-up produk di tangan (tiada muka, produk penuhi tengah–bawah frame)** → `text_up=570` (teks atas baju, atas produk), `projects/guard_lutut_v3.py` (B 16.0 s; A 23.5 s `text_up=260`).
- **Orang berdiri pegang produk kecil di paras perut + muka di atas** → `text_up=-480` (teks terus di bawah produk; sesuai juga untuk close-up tangan di separuh atas frame), `projects/kiub_rubik_v2.py` (A 33.0 s, B 9.2 s).
- **Cover B produk di lantai, tangan tunjuk satu bahagian (cth. pelekat)** → `text_up=-480` (teks di bawah bahagian yang ditunjuk), `projects/tikar_kemping.py` (22.3 s).
- Susun atur lama "atas" (kicker + tajuk + sticker + pil, cth. `projects/sabun.py`) masih jalan bila config tiada `name` – guna hanya kalau owner minta.

## Aliran kerja
1. Preview (render **draft**, tanpa watermark) → hantar ke user, senaraikan apa yang dipotong & teks yang perlu disemak.
2. Tunggu user cakap **"okay render"** → render final 1080×1920 (`hyperframes render -q high`).
3. Cover photo: `python3 -I styles/style-1/tools/cover.py <raw.mp4> projects/<nama>.py <out_dir>` → hantar cover.png + cover2.png.

## Arahan potong dalam rakaman
- Kalau penutur sebut **"okay buang"** / **"buang"** dalam video, itu arahan kepada editor: potong ayat sebelum arahan tu
  (dari mula ayat yang tak jadi) sampai habis "buang" (+ "ha"/filler selepasnya). Rujukan: `projects/seluar_trek.py`.
- Ayat tak jelas sambil tunjuk produk dekat (cth. "ha tengok, dekatlah kalau lagi tengok, ha") → buang terus. Rujukan: `projects/boxer_v2.py`.

## Video pendek → 2 kelebihan
- Kalau seksyen ketiga cuma < ~2 s, guna **2 seksyen** (`kelebihan 1 / 2`, `2 / 2`); perkara lebih jadi sticker "✓" bertindan (y 260/340/420) dalam seksyen 2. Rujukan: `projects/boxer_v2.py`.

## Seksyen 1 terlalu pendek
- Bila satu ayat dibuang (cth. owner minta potong ayat harga) dan "kelebihan 1 / 3" tinggal < ~2.5 s: pendekkan `HOOK.end`
  ke hujung ayat pembuka, jadikan pilihan hook = dua perkara terawal yang disebut, dan pindahkan pilihan kedua lama jadi
  sticker "… ✓" dalam seksyen 1 (cth. "untuk anak ✓"). Rujukan: `projects/seluar_trek.py`.

## Buang background (owner minta latar putih)
- `hyperframes remove-background` hanya kekalkan **orang** — produk besi nipis/jarang (scaffolding, rak, rangka) hilang sekali. Uji 1–2 frame dulu dan hantar perbandingan; kalau produk hilang, cadangkan kekalkan latar asal atau rakam semula depan dinding kosong (`projects/scaffolding_lipat.py`).
- Hook produk pelbagai kerja → 3 pilihan kerja ("Cat rumah / Ikat bata / Tempat tinggi"), kicker = jenis produk, tajuk = "serbaguna".
- Ayat pembuka sebut 2 kumpulan pengguna ("untuk kerja seharian… ataupun anak sekolah, sangat sesuai") → kicker = nama produk ("water bottle Tyeso"), tajuk "sesuai", pilihan = 2 kumpulan ("Kerja seharian / Anak sekolah"), CTA tajuk ulang "sesuai", `projects/botol_tyeso.py`.
- Ayat pembuka "nak simpan A, nak simpan B, nak simpan C" → 3 pilihan = barang itu ("Bantal / Toto / Selimut"), kicker "beg simpan", tajuk = jenis produk ("vakum"), tag CTA = barang yang sama, `projects/beg_vakum_v2.py`.
- Ayat pembuka kata produk lain daripada yang lain ("ini lain daripada lain, dia spesial sikit") → kicker "<produk> yang", tajuk "spesial", 2 pilihan = ayat itu + ciri utama ("Lain daripada lain / Sentuh luar saja"), CTA tajuk ulang "spesial", `projects/testpen.py`.
- **Baju gelap/hitam semasa CTA** → tajuk hitam tenggelam di paras dada (840–880); kalau ada ruang dinding di atas kepala guna `CTA title_y=195, card_y=1460` (140 bertindih garis biru), `projects/testpen.py`.
- Muka tinggi dalam frame semasa CTA → `CTA title_y=840` (paras dada). Kalau `CAPTION_Y = 740` → `title_y=880` supaya tajuk tak bertindih kapsyen (`projects/dawai_ampaian.py`).
- Orang berdiri, muka tinggi dalam frame **dan** produk dipegang rendah (paras pinggang) semasa CTA → `CTA title_y=840, card_y=1460` supaya muka dan produk tak tertutup, `projects/magnetic_frame.py`.
- Orang berdiri **pegang produk di paras dada** semasa CTA (tajuk di 840 tutup produk) → `CTA title_y=200`: di atas kepala, bawah garisan biru (rail di y≈120; 100 bertindih rail), `card_y=1460`, `projects/sink_double_bowl.py`. **Tapi kalau muka sangat tinggi (kepala hampir di atas frame) dan `title_y=200` tutup mata** → `title_y=840, card_y=1460` (tajuk bertindih sedikit dengan atas produk — lebih baik daripada tutup mata), `projects/botol_tyeso.py`. Orang berdiri **pegang produk di sisi dada**, muka tinggi, seluar gelap → `title_y=1110, card_y=1460`, `title_at` = `card_at`: tajuk atas baju paras perut (880 tutup produk, 1230 tenggelam atas seluar hitam); semak frame pertama & terakhir CTA, `projects/clog_remover.py`. **Produk lut sinar / gelap** (tajuk hitam di 840 susah dibaca atas beg) → juga `title_y=200`; bandingkan still 200 vs 840 dan pastikan mata tak tertutup, `projects/beg_vakum_v2.py`.
- **Duduk di meja dengan produk tinggi (jag/teko) di depan dada** → `CAPTION_Y = 900`, `CTA title_y=200, card_y=1460` (tajuk 840 bertindih kapsyen 900 dan produk); sticker pindah ke kanan (x 680–720) dalam seksyen bila muka di kiri, `projects/jag_tyeso.py`.
- **Potong "okey"/bunyi pendek SEBELUM perkataan**: perkataan bermula P/T/K ada letupan pendek + suku kata lemah ("Pe-" dalam "Penutupnya", 0.3 s sebelum bunyi kuat) yang nampak macam filler berasingan. Lihat spektrogram / transkrip semula dari beberapa titik mula; tamatkan REMOVE sebelum letupan itu, `projects/jag_tyeso.py`.

## Tajuk, hook & cover (video tikar kemping, `projects/tikar_camping.py`)
- **Tajuk CTA hitam jatuh atas baju gelap, dan tiada ruang di atas kepala** (muka tinggi; kalau ada ruang guna `title_y=195` seperti `projects/testpen.py`) → kekal `title_y=840`, keluarkan kad dulu (`card_at` pada nama produk) dan lambatkan `title_at` sehingga kain/produk cerah ada di belakang tajuk (cth. kad 27.16, tajuk 27.65). Semak still sekitar masa itu.
- **Muka tinggi semasa hook** (tajuk kena kepala) → `HOOK y=70` (lalai 100).
- **Produk ada dua warna yang disebut** ("warna hijau satu, warna kuning satu") → pilihan kad hook = nama warna, cth. "Warna hijau / Warna kuning", `select_at` = bila warna itu disebut.
- **Cover: produk dipegang di kiri & kanan badan** (paras pinggang) → `text_up=-600` supaya nama + point di bawah produk; pilih frame mata pandang kamera (A 4.4 s). Produk besar dibentang → `text_up=-380` (B 34.2 s).

## Seksyen, gambar & sticker (video guard lutut v2, `projects/guard_lutut_v2.py`)
- **Video sebut 4 kumpulan kelebihan** dan setiap satu ≥ ~3 s → **4 seksyen** (`kelebihan 1 / 4` … `4 / 4`). Kurang daripada itu kekal 2 atau 3 seksyen.
- **Orang berdiri, produk dipegang di pinggang** → kad gambar (`PHOTOS`) di kanan bawah paras kaki (x≈640, y≈1330, lebar 380) supaya produk di tangan tak tertutup; hanya selepas kad hook hilang.
- **Latar gelap (pokok/teduh) di belakang tajuk CTA paras dada** walaupun baju cerah → tajuk hitam tenggelam; guna `CTA title_y=200, card_y=1460` (atas kepala).
- **Orang bergerak ke arah sticker** semasa sticker masih keluar → tamatkan sticker sebelum dia bergerak dan alih lebih ke kanan (teks pendek x≈820). Semak still setiap ~0.5 s sepanjang tempoh sticker, bukan masa ia keluar sahaja.
- **Muka di kanan atas semasa CTA (orang mencangkung di sebelah produk) dan produk hitam di tengah** (tajuk hitam di 840 tak nampak) → kekal `title_y=230` tapi guna tajuk **pendek** (≤ ~5 huruf, cth. "trek." bukan "sekolah.") supaya tak kena muka, `card_y=1460`, `projects/seluar_trek_sekolah.py`.
- **Muka tinggi + produk dipegang di paras dada semasa CTA, ruang bawah tangan kosong** → tajuk di bawah tangan, atas kad: `title_y=1290, card_y=1460`. Latar tajuk gelap → `title_color=(255, 255, 255)` (putih + bayang lembut; lalai kekal hitam), `projects/gris_pintu.py`.
- **Latar kelabu di paras kapsyen** (pintu kereta, logam) → biru-ungu tenggelam dan tak dikesan auto: paksa `CAPTION_ACCENT = (255, 212, 59, 255)`, `projects/gris_pintu.py`.
- **Hook "masalah"** (ayat pembuka tunjuk masalah, kemudian sebut produk sebagai penyelesaian: "aku buka, tutup pintu, ada bunyi… aku nak pakai minyak gris") → kicker "pintu kereta dah", tajuk = masalah ("berbunyi."), pilihan = keadaan yang disebut dan **pilihan terakhir = produk** ("Buka pintu / Tutup pintu / Minyak gris"), `HOOK.end` = hujung ayat yang sebut produk; CTA tajuk = hasil ("lancar."), `projects/gris_pintu.py`.

## Pelajaran video engine degreaser (`projects/engine_degreaser_v2.py`)
- **Muka tinggi dalam frame semasa hook** (tajuk `y=100` tutup mata) → `HOOK y=540`: kicker + tajuk di bawah dagu, atas kapsyen (`CAPTION_Y = 900`). Guna **tajuk pendek** (≤ ~5 huruf, cth. "baru.") dan kicker pendek ("engine seperti") supaya tulisan hitam tak masuk ke baju gelap; semak still pada beberapa saat hook.
- **Orang melawan cahaya (langit terang, muka + baju gelap)**: YAVG boleh nampak "ok" (~105–107) tapi muka tetap gelap → cerahkan bahagian gelap: `BRIGHTEN = {"exposure": 0.2, "shadows": 0.5, "blacks": 0.1}`.
- **Baju ungu-coklat gelap** (auto kira ungu 0 % → biru, tapi biru tenggelam) → paksa `CAPTION_ACCENT = (255, 212, 59, 255)`.
- **Video banding dah cuci / belum cuci**: Kelebihan 1 "hasil lepas cuci" dengan sticker ✓ ("dah berkilat ✓ / seperti baru ✓"), Kelebihan 2 "berbanding belum cuci" dengan sticker ✗ ("belum cuci ✗ / kelodak ✗ / minyak hitam ✗"), Kelebihan 3 cara/kemudahan.
- **Semak plate SEBELUM preview**: contact sheet tak cukup. Bila kamera bergerak dan ada rumah/jalan/garaj di latar, crop & besarkan latar setiap ~0.1–0.3 s — kereta kecil boleh muncul < 1 s sahaja. Plate kecil + kamera bergerak → `blur_plate_track.py` dengan seed setiap 0.1 s.

## Baju gelap / bercorak (`projects/set_sudu_travel.py`)
- **Tajuk jatuh atas baju gelap** (tajuk hitam tak nampak) → `title_color=(255, 255, 255)` dalam `HOOK` dan/atau `CTA`: tajuk (dan kicker hook) putih + bayang; titik kekal merah. Tiada `title_color` → hitam macam biasa.
- **Muka naik ke atas frame semasa hook** (tajuk di y=100 tutup mata) → `HOOK y=660`: kicker + tajuk di paras dada, atas kapsyen 900 dan kad hook 1420.
- **Baju bercorak di dada tapi kosong di perut** (kata kunci biru tak jelas atas corak) → `CAPTION_Y = 900` dan `CTA title_y=740, card_y=1460`; tajuk di atas kapsyen, muka dan produk tak tertutup.

- **Warna yang disebut satu-satu** dalam seksyen "pelbagai warna" → sticker bertindan (y 260/340/420/500), setiap satu bila disebut. (4 kelebihan: lihat syarat dalam bahagian guard lutut v2.)

## Cover: produk di paras perut, orang berdiri
- `text_up=-560` masih kena bawah produk → `text_up=-620`, `projects/set_sudu_travel.py` (A 36.2 s).
- Tajuk hook hampir kena cermin mata (muka besar & tinggi) → `HOOK y=50`, `projects/soldering_iron_v2.py`.
- 4 isi yang jelas, setiap satu ≥ ~3 s → 4 seksyen `1 / 4` … `4 / 4`, `projects/soldering_iron_v2.py`.

## Video lelong sangat pendek (`projects/stokin.py`)
- **Video siap < ~10 s tanpa ciri produk disebut** → `SECTIONS = []` (tiada "kelebihan n / 3"): hook → 1–2 sticker "… ✓" bila disebut → terus CTA. Jangan reka kelebihan untuk isi seksyen.
- **Gaya melelong**: "lelong, lelong, lelong, lelong" dan "stokin murah, stokin murah" **dikekalkan** — itu laungan jualan, bukan gagap/ulangan. "Haa", frasa berulang dalam ayat biasa dan CTA cubaan pertama tetap dibuang.
- **Berdiri jauh di awal, kemudian mendekat** (dagu ~y 740 di awal, muka tinggi di hujung) → `CAPTION_Y = 800`, `CTA title_y=930, card_y=1460`.
- **Muka naik tinggi di tengah hook** (tajuk `y=100` tutup mata) → tamatkan `HOOK.end` sebelum muka naik; ayat seterusnya jadi sticker di **kanan** (x 735, y 420, bawah paras telinga), bukan pilihan kad ke-3. Semak still di hujung hook.
- **Tajuk CTA jatuh atas perabot/latar gelap** (cth. kabinet hitam, bukan baju sahaja) → `title_color=(255, 255, 255)` juga, `projects/ninjago_robot.py`.
- **Orang duduk pegang set/produk besar di riba semasa CTA** (kad di 1460 tutup bahagian depan produk) → `title_y=840, card_y=1520`, `projects/ninjago_robot.py`.
- **Cover orang duduk, produk besar di riba, muka tinggi** → `text_up=160` (teks di dada: bawah dagu, atas produk); B close-up produk atas meja → `text_up=-540`, `projects/ninjago_robot.py`.
- **Render lebih laju:** `hyperframes render … -w 3` (mesin 4 teras, ~16 GB RAM) — ~6.5 min berbanding ~13 min dengan auto (1 worker) untuk video 31 s.

## Pelajaran video jaring tingkap (`projects/jaring_tingkap.py`)
- **Muka rendah di awal (dagu ~y 1080), kemudian berdiri dekat kamera** (dagu ~880) → `CAPTION_Y = 1120`: tak kena muka sepanjang video, masih di atas kad hook (1420) dan kad CTA (1460). Ada dinding kosong atas kepala → `HOOK y=100`, `CTA title_y=200, card_y=1460`.
- **Cover: nama produk kena dagu tetapi produk besar di belakang (jaring, kain)** → `text_up=-240` (teks betul-betul bawah dagu).
- **"Harga sangat murah" disebut sebelum ayat penutup** → tajuk CTA "murah." keluar masa itu (`title_at`), kad beg kuning menyusul pada "berminat" (`card_at`).
- **Produk yang menghalang sesuatu** ("supaya nyamuk, serangga tak masuk") → sticker "… ✗" untuk setiap benda yang dihalang dalam seksyen kelebihan itu ("nyamuk ✗", "serangga ✗"), subtajuk jelaskan "nyamuk & serangga tak masuk".

## Orang mencangkung, muka kanan atas, produk di kiri (`projects/pelekat_tikus.py`)
- `CAPTION_Y = 760`, `HOOK y=1185` (tajuk bawah produk) + `CARD_Y = 1450`; sticker kekal di kiri (x 50/80, y 260/340).
- **Tajuk CTA atas produk/seluar gelap** → putih, antara tangan dan kad: `title_y=1270, title_color=(255, 255, 255), card_y=1460`. Tajuk hook atas seluar gelap → `title_color` putih juga.
- **Ayat pembuka senaraikan tempat letak produk** → 3 pilihan hook = 3 tempat itu ("Bawah dapur / Belakang almari / Bawah katil"), kicker + tajuk = nama produk.
- **Cover orang mencangkung pegang produk di dada/perut** → `text_up=-560` (teks di bawah produk).

## Produk panjang dipegang di dada, muka tinggi (`projects/wiper_nakamichi.py`)
- Tajuk hook di bawah produk: `HOOK y=1180`, `CARD_Y = 1460`, `CAPTION_Y = 800` (y=100 menutup mata).
- **Ayat pembuka "kita tengok dalam sebelum aku tukar"** → 2 pilihan hook = langkah itu ("Tengok dalam / Tukar wiper"), kicker = jenis produk, tajuk = jenama.
- **CTA, produk panjang di kiri dan kanan badan** → tajuk di dada antara dua produk: `title_y=930, card_y=1460`; `title_at` selepas produk diangkat ke tepi, kad ~0.5 s kemudian.
- **Cover** → `text_up=-600` (teks bawah produk); close-up logo di separuh bawah gambar → `text_up=520` (teks atas produk).

## Slipper/clog, tangan dulu kemudian orang, baju biru muda (`projects/slipper_fashion.py`)
- **Orang terus berpusing / ada bunyi lain sebaik lepas "beg kuning"** → bekukan frame terakhir (~0.4 s) dan senyapkan bunyi selepas perkataan itu (buat `raw_e.mp4` dahulu, arahan ffmpeg di baris atas config projek), supaya "-ning" tak dipudarkan.
- **"anti-grip" disebut** → buang dari suara dan kapsyen; kekalkan "anti-slip" sahaja.
- **CTA: berdiri, slipper dipegang di paras perut** → `title_y=850, card_y=1480`, tajuk pendek ("kemas"); kapsyen kuning.
- **Cover close-up slipper di tangan** → `text_up=-600` (teks di bawah slipper).

## Demo cuci/polish kereta: kereta itu subjek video (`projects/glass_polish.py`)
- **Plate besar kereta itu sendiri nampak hampir sepanjang video, kamera bergerak, plate senget / separuh keluar frame** → `styles/style-1/tools/blur_plate_shape.py <raw> <out> --ref T:<4 bucu plate> … --range A:B … --check c.jpg` (kabur ikut bentuk plate, tangan di depan kekal tajam). Beri 2–4 rujukan (jarak/sudut berbeza, kering & basah), proses bahagian yang dipakai sahaja, lihat semua helaian semakan.
- **Muka di tepi kanan, kereta/produk di kiri, baju biru muda** → `CAPTION_Y = 800`, kapsyen kuning, sticker di kiri, `HOOK y=100`, CTA `title_y=200, card_y=1460`. Ada air → `SFX_WHOOSH = "drop"`.
- **Susunan**: masalah "watermark ✗ / sangat banyak ✗" selepas hook → 1/3 langkah ("sapu ✓ / biarkan dulu ✓ / sapu saja ✓") → 2/3 "dah polish ✓ / belum polish ✗" → 3/3 ujian air ("lancar ✓ / air turun laju ✓"), kemudian bahagian belum sapu ("watermark ✗ / belum sapu ✗").
- **Cover**: pegang botol di kiri + muka kanan → `text_up=-380`; close-up botol di tangan atas cermin → `text_up=-640`.

## Pelajaran video drain sink double bowl v2 (`projects/sink_double_bowl_v2.py`)
- **Kamera terjunam ke lantai masa ayat pembuka** → ganti gambar segmen itu sahaja (≤ ~2 s) dengan bahagian lain yang nampak muka + produk penuh; suara kekal. Arahan ffmpeg di atas config; bina guna `raw_m.mp4`, cover guna `raw.mp4`.
- **Berdiri, muka tinggi, baju gelap kosong** → `CAPTION_Y = 900`, `HOOK y=660` + `title_color` putih, `CTA title_y=660` putih, `card_y=1460`; muka dan produk tak tertutup.
- **Drain sink** → hook "Ada filter / Anti odour / Anti bau", 4 kelebihan (injap one way · nampak & mudah dicuci · jarak boleh adjust · fleksibel & tahan), bunyi `"drop"`; guna hanya isi yang disebut.
- **Cover, berdiri pegang paip panjang di pinggang** → `text_up=-560` (bawah produk).

## Tali berlubang vs tali biasa, muka rendah bawah bumbung (`projects/tali_ampaian_lubang_v2.py`)
- **Perkataan berakhir "-pat / -kat / -tup"** → suku kata terakhir boleh datang selepas senyap ~0.15 s ("mera…pat") dan nampak macam bunyi pendek; jangan potong. Transkrip semula suara yang dah dipotong: kalau perkataan jadi pendek ("merap"), hujungnya terpotong.
- **"nah" bersambung dengan perkataan berikutnya** ("nah ini") → potong "nah" sahaja, "ini" kekal.
- **Berdiri, muka rendah (dagu ~950), bumbung kosong di atas** → `CAPTION_Y = 1040`, `CARD_Y = 1450`, `HOOK y=100`, CTA `title_y=200, card_y=1460`, sticker kiri atas, gambar kanan bawah (y 1230); baju merah hati → kapsyen kuning.
- **Banding dengan tali biasa** → pilihan hook "Tali berlubang / Tali biasa", sticker masalah tali biasa (✗), kemudian 3 kelebihan.
- **Cover** → muka + pegang tali `text_up=-380`; tali dari dekat `text_up=-480`.

## Tukar alat rosak, mencangkung muka kanan + produk di bawah (`projects/drain_sink_kembar.py`)
- **Kapsyen menutup bahagian penting produk dalam satu close-up** → `CAPTION_Y_RANGES = [(mula, tamat, y)]` (masa cut): kapsyen yang bermula dalam julat itu sahaja guna `y` lain, yang lain kekal `CAPTION_Y`.
- **Cerita "yang lama dah rosak"** → tajuk hook = masalah ("bocor."), 3 pilihan "Drain lama / Tadah baldi / Tukar baru", tajuk CTA "baru."
- `CAPTION_Y = 940`, `HOOK y=60`, `CARD_Y = 1450`, CTA `title_y=200, card_y=1460`, sticker di kiri, kapsyen kuning (baju merah).
- **Cover**: A = frame ayat penutup (mata pandang kamera, produk rendah) `text_up=0`; B = close-up `text_up=-540`.

## Berdiri di luar, langit kosong + angin kuat (`projects/guard_lutut_v4.py`)
- **Langit kosong atas kepala, produk di paras pinggang** → `CAPTION_Y = 800`, `HOOK y=100`, CTA `title_y=200, card_y=1520`, `PUNCH_Y = 0.05`, kapsyen kuning (baju oren, produk ungu).
- **Gambar listing** → kanan atas di ruang langit, bawah sticker: x 680, y 440, lebar 345 (supaya produk di tangan tak tertutup).
- **Angin kuat** → jeda tak dipotong automatik; cari jeda dan "aa"/"okey" pada suara yang dah ditapis (RNNoise), masukkan manual dalam `REMOVE`.
- **Cover close-up** → frame yang masih ada baju kosong di atas produk, `text_up=600`.

## Demo tanpa suara, tangan + bahagian motor (`projects/gris_rantai.py`)
- **Suara tak boleh guna** (bunyi penggera sepanjang rakaman, sembang tak jelas) → senyapkan audio asal, `SILENCE_DB = -200`, semua potongan manual, `CAPTIONS = []`; sound effect kekal. Teks hanya dari apa yang nampak / pernah disebut dalam video produk sama (minta owner sahkan).
- **Demo cara guna** → label "langkah 1 / 3": produk → ambil → sapu, satu sticker "… ✓" setiap langkah.
- **Tangan + motor, tiada muka** → `PUNCH_Y = 0.5`, `HOOK y=100`, `CARD_Y = 1450`, CTA `title_y=230, card_y=1500`.
- **Cover, balang di tengah frame** → `text_up=-620` (−540 kena balang); balang lebih tinggi bersama berus → `-540`.

## Mop + baldi di lantai, orang berdiri (`projects/mop_joybos.py`)
- Baldi di tengah frame tanpa muka → kapsyen di atas (`CAPTION_Y_RANGES` y 300) atau di bawah baldi (y 1500–1640), tajuk hook di lantai `y=1230`, `CARD_Y = 1480`.
- Hook tamat sebaik ayat pembuka habis kalau kamera terus bergerak; kad CTA keluar selepas nama produk disebut (`card_y=1520`).
- "okey" pendek vs hujung perkataan ("ko-tor", "lan-tai"): bandingkan spektrogram dulu (SKILL.md).
