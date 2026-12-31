# Style 4 – "lime explainer" (HyperFrames)

Rujukan: video Steam Knee Warmer (Drive `1TBZwfiknzWRRfQmFnm40-vJ-w6VbTzDS`). Contoh diluluskan: `projects/seluar_kargo.py`.

## Rupa
- Aksen **hijau lime #8FD43A**, kuning butang **#FDD408**, panel navy `#111826 → #05090F`.
- Fon **Plus Jakarta Sans** (800 tajuk, 700 kapsyen) + **JetBrains Mono** (label). Lesen OFL dalam `fonts/`.
- **Hook** (0–~3.5 s): kad kelabu lut sinar kiri atas – kicker kecil, tajuk besar + garis bawah hijau, sub dengan kata hijau muncul ikut sebutan.
- **Label pil** kiri atas: mono huruf besar, latar gelap, titik hijau ("● SELUAR NI", "● BUKA PEK").
- **Tajuk atas** satu baris (putih + hijau) di atas kepala, bertukar ikut ayat. Senarai aktiviti/kegunaan → satu-satu dengan ✓, ditutup "Semua **boleh.**"
- **Panel** skrin penuh navy: label "● …", tajuk 2 baris (putih / hijau), senarai `01/02/03` bergaris hijau muncul ikut sebutan, kad gambar produk condong kiri, PiP footage bucu bulat kanan bawah. Untuk ciri utama / spesifikasi.
- **Kapsyen** perkataan demi perkataan, putih, kata kunci hijau (y 1380; 1730 semasa panel; tiada semasa CTA).
- **CTA**: footage digelapkan di bawah, gambar produk condong kanan atas, blok kiri bawah – kicker italik hijau, nama 2 baris (putih / hijau), deskripsi, butang kuning "🛍 Tekan beg kuning" berdenyut (≥ 2 s di skrin).
- Punch-in selang-seli pada jump cut, zoom perlahan, SFX (whoosh/pop/click/ding).
- **Cover** (`tools/cover.py`): frame produk + gradien gelap bawah, pil label, kicker italik hijau, nama 160px 2 baris, 1–2 titik hijau; blok kiri bawah dalam zon 3:4.

## Pelajaran (seluar kargo)
1. Ayat diulang (cth. "pelbagai warna, pelbagai saiz" di awal & akhir) → buang yang kemudian, simpan ayat pembuka; benda disebut dua kali ("poket pun banyak" / "ada banyak poket") → simpan yang membawa ke ayat seterusnya.
2. Senarai aktiviti → HEADLINES satu-satu dengan ✓ + "Semua **boleh.**"
3. Ciri utama → satu PANEL dengan 3 item.
4. Teks dalam elemen flex: bungkus dengan `<span>` (kalau tidak, ruang antara putih/hijau hilang – sudah diurus dalam build.py/cover.py).

## Pelajaran (Tai Chi Wellness Patch)
5. Orang duduk bersila / punch-in → kepala tinggi: `HEAD_Y` lalai kini 105 (dulu 150) supaya tajuk tak tutup kepala.
6. Gambar produk CTA kini di paras dada kanan (340×255, top 680) – di kanan atas ia tutup muka. Boleh ubah per video: `CTA` `photo_y`, `photo_right`, `photo_w`, `photo_h`.

## Pelajaran (underpads Company Love – `projects/diapers_companylove.py`)
1. **Kad hook ikut posisi kepala**: kepala di kiri frame → letak kad di kanan atas (`HOOK x≈330`, bukan 40). Tajuk panjang ("Underpads.") perlu x lebih kecil supaya tak terkeluar skrin – semak snapshot.
2. **Video pendek tanpa senarai aktiviti**: satu `HEADLINES` sahaja untuk kelebihan utama ("Kalis **bocor.**" + label "kelebihan"), kemudian terus satu `PANEL` dengan 3 kelebihan yang disebut (cth. selesa / serap air / pelbagai saiz).
3. Nama produk ikut **tulisan pada bungkusan** (sahkan dengan owner), walaupun disebut lain dalam video ("diapers" → "Underpads") – guna nama yang sama dalam kapsyen, panel, CTA dan cover.

## Pelajaran (mainan blok – `projects/ninjago_block.py`)
1. **Kepala terlalu tinggi dalam frame (tiada ruang atas kepala)**: tajuk di paras dada `HEAD_Y≈640`, kad hook diturunkan `HOOK y≈420` (tak tutup muka), kapsyen di bawah produk `CAPTION_Y≈1640` bila produk dipegang di paras riba. Semak snapshot.
2. **Senarai ✓ tanpa penutup**: kalau "Semua boleh." tak disebut, senarai (Robot ✓ … Menara ✓) berhenti pada item terakhir – jangan reka ayat penutup.
3. **Nama jenama disebut dalam suara tapi tak disahkan** (cth. "Ninjago"): tajuk, CTA dan cover guna nama umum yang owner pilih ("Mainan Blok"); kapsyen kekal ikut sebutan tetapi nama jenama **tidak** diwarnakan hijau.

## Pelajaran (sarung telefon waterproof – `projects/sarung_waterproof.py`)
1. **Duduk dekat kamera + punch-in → kepala di atas frame, dagu turun sampai ~780 px**: `HEAD_Y≈800` (tajuk di dada, bawah dagu), kad hook kiri `HOOK x=40, y≈640`. `HEAD_Y 640` masih kena dagu bila punch-in – semak snapshot setiap tajuk.
2. **Produk lutsinar (plastik) dipegang dekat muka**: crop `PHOTO` lebar (≈660×500, nisbah kad panel 500×380) supaya seluruh produk masuk – crop ketat potong hujung atas/bawah kerana `object-fit: cover`.
3. **Amaran "BUNYI PENDEK?" dari transcribe.py bukan semestinya bunyi sampah** – boleh jadi awal perkataan (di sini ia potong "waterproof" dalam ayat CTA). Bandingkan dengan transkrip video ASAL (masa perkataan) sebelum tambah ke `REMOVE`, dan dengar semula ayat akhir dalam pratonton.

## Pelajaran (kerusi lipat – `projects/kerusi_lipat.py`)
1. **Tajuk atas bertindih pil label** (tajuk panjang cth. "Pergi mancing ✓") dan ada ruang di atas kepala → `HEAD_Y≈165` (lalai 105). Semak snapshot.
2. **CTA diulang beberapa kali** (ambil pertama, ayat sampingan "fokuslah…", "tapi apa-apa pun…") → simpan **ambilan terakhir** yang terus ke "dapatkan di beg kuning"; buang ambilan awal.
3. **Jenama tertulis pada produk tapi tak disebut** ("SUPER TRIBE") → tanya owner; guna nama umum pilihan owner ("Kerusi Lipat") dalam tajuk, kapsyen, panel, CTA dan cover.

## Pelajaran (Magnetic Frame A4 – `projects/magnetic_frame.py`)
1. **Kepala di bucu atas frame DAN produk dipegang di dada** (dada tertutup): tajuk di bawah produk `HEAD_Y≈1450`, kapsyen `CAPTION_Y≈1640`, kad hook kiri bawah `HOOK x=40, y≈1250`. Semak snapshot.
2. **Video pendek, ciri sedikit**: buka panel pada ayat pujian ("Sangat **menarik.**") dan ambil 3 item dari ayat berlainan (warna gold / pelbagai saiz / pelbagai warna).

## Pelajaran (Portable Toilet – `projects/portable_toilet.py`)
1. **Duduk atas produk, kepala di bahagian atas frame**: tajuk di paras dada `HEAD_Y≈640`, kad hook kiri di tengah `HOOK x=40, y≈880` – kad di y 1150 bertindih kapsyen (1380). Semak snapshot.
2. **Fakta dari gambar listing yang owner hantar** (cth. "Tahan 150 kg") boleh dipakai dalam `CTA` desc dan `COVERS` points walaupun tak disebut dalam video – tajuk/kapsyen tetap ikut sebutan sahaja.
3. **Senarai "sesuai untuk" panjang** (6 item ✓: susah bergerak / uzur / sakit lutut / tua / lepas bersalin / mengandung) tanpa "Semua boleh." → berhenti pada item terakhir, terus ke panel ciri ("Ada **baldi.**").

## Pelajaran (Lighter USB – `projects/lighter_usb.py`)
1. **Banding dengan produk lain** (lighter gas): kelemahannya sebagai senarai **✗** ("Angin ✗", "Tangan basah ✗", "Habis gas ✗"), kemudian panel "Tak ada **masalah.**" menjawabnya.
2. **Kepala dekat atas tapi ada sedikit ruang**: `HEAD_Y≈80`, dan pil label ditamatkan sebelum senarai ✓/✗ supaya tajuk panjang tak bertindih pil.
3. **Bunyi angin luar rumah**: jeda senyap tak dikesan auto (SILENCE_DB) → buang jeda secara manual dalam `REMOVE`; perkataan dipisah jeda panjang ("pakai … USB") disemak dengan transkrip klip pendek sebelum potong.

## Pelajaran (Tester Pen – `projects/tester_pen.py`)
1. **Berdiri, kepala di atas frame dalam shot lebar DAN close-up (punch-in / kamera dekat)**: tajuk di paras dada `HEAD_Y≈800`, kad hook kiri di dada `HOOK x=40, y≈620` – sama seperti "duduk dekat kamera". Semak snapshot setiap tajuk.
2. **Ayat diulang dengan sambungan berbeza** ("Dia ada dua jenis. Dia lepe, dekatlah." / "Dia ada dua jenis. Dia leper dan dia bunga.") → simpan ambilan yang **lengkap**, buang yang tergantung.
3. **Cover B untuk produk yang menyala** (lampu, LED, tester): pilih frame di mana lampu produk **betul-betul nampak menyala** – semak beberapa frame berdekatan.

## Pelajaran (Tali Ampaian windproof – `projects/tali_ampaian.py`)
1. **Banding dengan "tali biasa"** (yang biasa / lama): tajuk "Tali **biasa**" (pil label "tali biasa"), kemudian kelemahannya sebagai senarai **✗** ("Hanger **rapat** ✗", "Susah **kering** ✗"), lalu panel ciri produk menjawabnya ("Ada **penyangkut.**": hanger di hujung / tak payah ikat / boleh cangkuk saja). Sama corak dengan Lighter USB – guna setiap kali produk dibanding dengan versi biasa.

## Pelajaran (Beg Guni – `projects/beg_guni.py`)
1. **Ada ruang atas kepala + pil label setiap bahagian**: `HEAD_Y≈165` – pada 80 tajuk bertindih pil label ("● BUKAAN ZIP" tertutup). Semak snapshot shot punch-in (kepala naik).
2. **Senarai "sesuai untuk"** (tempat / pengguna): satu tajuk ✓ setiap item ("Balik **kampung** ✓", "Pergi **travel** ✓", "Satu **family** ✓"), pil label "sesuai untuk" kekal sepanjang senarai.
3. **Panel pada ayat pujian kualiti** ("sangat berkualiti, susah nak rosak"): tajuk "Sangat **berkualiti.**", 3 item dari ayat berlainan (Warna cerah / Zip berkualiti / Susah rosak).

## Pelajaran (Magnetic Frame – frame lama vs baru, `projects/magnetic_frame2.py`)
1. **Video banding "yang lama vs yang baru"**: hook "Yang **lama** vs yang **baru**." (kicker "Frame lama vs baru"), pil label "frame lama" + kelemahannya sebagai senarai **✗** ("Jatuh **rosak** ✗", "**Pecah** ✗"), kemudian panel "frame baru" menjawabnya ("Dia **bermagnet.**": Bermagnet / Senang buka / Tanggal & lekat).
2. **Kepala di tengah frame, ada ruang atas kepala**: kad hook di tengah atas `HOOK x≈300, y≈30` – di x 560 tajuk panjang ("Magnetic.") terkeluar skrin kanan, di y 120 kad kena atas kepala. Semak snapshot.

## Pelajaran (Set Sudip 5 in 1 – `projects/set_sudip.py`)
1. **Ciri disebut sebelum kegunaan**: panel dahulu, dibuka pada ayat pujian ("Sangat **selesa.**": Pemegang selesa / Kaler menarik / Stainless steel), kemudian senarai ✓ kegunaan ("Masak **nasi** ✓", "**Goreng** ✓", "Kacau **kuah** ✓", "Kacau **sayur** ✓", "Semua **boleh.**").
2. **Nama produk disebut dalam loghat** ("sodik") → tulis ejaan baku ("Sudip") dalam kapsyen, CTA dan cover.
3. **Bunyi barang berlaga antara ayat** (sudip berlaga selepas "tak berkarat", selepas "gorengkan"): amaran "BUNYI PENDEK?" – bila transkrip ASAL tiada perkataan di situ, buang secara manual dalam `REMOVE`.

## Pelajaran (Kasut Berlubang – `projects/kasut_berlubang.py`)
1. **Video tanpa muka** (badan + produk sahaja): tajuk kekal di atas tetapi `HEAD_Y≈165` supaya tak bertindih pil label; `PUNCH_Y 0.5`.
2. **"Haa" sebelum perkataan boleh jadi awal perkataan itu** ("ta-" dalam "tapak"): semak dengan transkrip klip pendek (dan RMS) sebelum masukkan ke `REMOVE`.
3. **Banyak ciri pendek**: setiap satu jadi tajuk ("Tapak **span.**", "Kotor? **Berbau?**", "Boleh **cuci** ✓"); panel untuk satu ciri utama dengan 3 item dari ayat yang sama ("Memang **anti-slip.**": Anti-slip / Lantai basah / Lebih selamat).

## Pelajaran (Fail Daun A4 – `projects/fail_butang.py`)
1. **Berdiri, kepala di atas frame, produk dipegang ke kanan + punch-in (dagu ~780)**: tajuk di paras dada `HEAD_Y≈870` (640 kena dagu/mulut), kad hook kiri `HOOK x=40, y≈880`. Semak snapshot setiap tajuk.
2. **"Hujan ke, ribut ke, terjatuh ke… isi dalam selamat"**: setiap keadaan jadi tajuk ✓ ("**Hujan** ✓", "**Ribut** ✓", "**Terjatuh** ✓") ditutup dengan ayat hasil yang disebut ("Isi **selamat.**"), label pil "isi selamat".
3. **Produk potret (fail/dokumen A4)**: crop `PHOTO` ~4:3 pada bahagian atas produk (penutup + butang + sedikit isi), cth. `(330, 880, 750, 570)` – crop potret penuh dipotong teruk oleh `object-fit: cover`.

## Pelajaran (Kasut Kanvas – `projects/kasut.py`)
1. **Ayat diulang terus-menerus** ("Berbanding asyik pakai slipper saja" × 2, satu lepas satu) → simpan ambilan **kedua** yang lebih lancar, buang yang pertama.
2. **Mula semula di tengah ayat** ("Harga, memang ber-…" → "Harga memang sangat murah") → buang ambilan yang tergantung. Transkrip pelik di situ ("berharga", perkataan PANJANG) → semak dengan transkrip klip pendek video ASAL sebelum potong.
3. **Banding dengan slipper / barang biasa dalam satu ayat sahaja** → satu tajuk ✗ ("Asyik **slipper** ✗", pil label "berbanding") terus ke panel; tak perlu senarai ✗ panjang.
4. **Panel tanpa spesifikasi**: tajuk panel dari pujian ("Nampak **kemas.**") dan 3 item dari pujian yang disebut (Nampak kemas / Lagi smart / Harga murah).

## Pelajaran (Kasut Slip-On – `projects/kasut_slipon.py`)
1. **Masalah → jawapan**: masalah yang disebut jadi tajuk soalan ("Dah **pudar?**"), terus dijawab tajuk seterusnya ("Boleh **polish.**").
2. **Produk tegak sepasang (kasut dipegang menegak)**: crop `PHOTO` hampir segi empat (≈900×1000) – kad potong sedikit atas/bawah tapi kedua-dua kasut masih nampak.

## Pelajaran (Tai Chi Wellness Patch 2 – `projects/taichi_patch.py`)
1. **Duduk bersila, kepala dekat atas frame + punch-in, tajuk pendek sahaja** (tiada senarai ✓): `HEAD_Y≈80` dan **tiada pil label** (`LABELS` kosong) – pil bertindih tajuk/kepala. Semak snapshot.
2. **Ayat tergantung sebelum CTA** ("Semenjak pakai ini, nak tahu…" lalu "Apa pun yang nak tahu dia punya potensi macam mana, cuba dapatkan…") → buang ambilan tergantung, simpan ayat lengkap yang terus masuk ke CTA.

## Pelajaran (Pelekat Serangga – `projects/pelekat_serangga.py`)
1. **Gagap perkataan berulang** ("Gantung pada pokok, pokok contoh…"): semak tenaga bunyi (RMS) dahulu, **simpan perkataan pertama yang lengkap**, buang yang kedua – buang yang pertama memotong hujung ayat ("pok…").
2. **Pil label bertindih tajuk panjang** (`check` error: "Pokok sayur ✓" vs pil "GANTUNG PADA"): guna label satu perkataan ("pokok") atau tunjuk label hanya semasa tajuk pendek.
3. **Masalah tanpa produk pembanding** ("Serangga ke, apa-apa yang mengganggu pokok sayur ke, ni senang"): senarai **✗** ("**Serangga** ✗", "Ganggu **pokok** ✗"), kemudian panel menjawabnya pada ayat yang disebut ("Ini **senang.**": Tanpa bahan kimia / Tanpa racun / Gam dua belah).

## Pelajaran (Paip Singki – `projects/paip_singki.py`)
1. **Mencangkung, kepala di bucu atas frame (shot lebar + punch-in)**: tajuk di paras dada `HEAD_Y≈800` – di 105 tajuk kena rambut dan bertindih pil label. Kad hook boleh kekal kanan atas (`HOOK x≈330`) kalau tak tutup muka. Semak snapshot.
2. **Cover A**: pilih frame di mana **seluruh produk** nampak (cth. mangkuk penapis + hos), bukan sebahagian sahaja – semak cover sebelum hantar.
3. **Perkataan tak jelas** (Whisper tak pasti walaupun transkrip semula klip pendek): kekalkan suara, **jangan tulis kapsyen** untuknya – jangan teka perkataan.

## Pelajaran (Plier Butang Baju – `projects/plier_butang.py`)
1. **Duduk bersila, kepala di bucu atas frame, produk dipegang di riba**: tajuk di paras dada `HEAD_Y≈640`, kad hook kiri `HOOK x=40, y≈420`, kapsyen di bawah produk `CAPTION_Y≈1640`. Semak snapshot.
2. **Cover bila produk di riba** (blok teks lalai y 1090 tutup produk): naikkan blok teks ke paras dada `y≈600` dalam dict `COVERS` (bawah dagu) supaya produk nampak penuh.

## Pelajaran (Beg Guni terang – `projects/beg_guni_terang.py`)
1. **Berdiri, kepala di atas frame, beg besar dipegang di dada**: tajuk di paras dada `HEAD_Y≈800`, kad hook kiri `HOOK x=40, y≈620`. Semak snapshot.
2. **Perkataan terpotong sebelum titik potong** ("bantal" → "ban…"): Whisper boleh tamatkan perkataan terlalu awal. Semak tenaga bunyi (RMS, langkah 0.05 s) dan mulakan `REMOVE` selepas hujung sebenar perkataan (di sini +0.3 s), kemudian transkrip semula klip potongan.
3. **Video pendek, butang CTA < 2 s**: `TAIL = 1.5` dan mula CTA (`at` + `button_at`) sebaik ayat terakhir sebelum "Berminat…" tamat, supaya butang kelihatan ≥ 2 s.

## Pelajaran (Gauge Tayar – `projects/gauge_tayar.py`)
1. **Baju hijau (sama warna dengan aksen lime), kepala di atas frame, produk dipegang di pinggang**: tajuk di dada `HEAD_Y≈720`, **putih sahaja** (semua bahagian `False` dalam `HEADLINES`) – kata hijau hilang di atas baju. Kad hook kiri `HOOK x=40, y≈640`, kapsyen `CAPTION_Y≈1640` (kata hijau kekal di kapsyen, panel dan CTA).
2. **Senarai panjang yang ditutup "Semua boleh."** (kereta / lori / kenderaan berat / basikal / motor) bila tajuk ✓ akan menutup produk: masukkan semuanya dalam **satu panel** "Semua **boleh.**" (sehingga 5 item muat, `01`–`05` ikut sebutan), bukan tajuk ✓ satu-satu.
3. **Close-up produk di paras tajuk** (meter PSI): jangan letak tajuk – guna pil label ("meter psi") + kapsyen sahaja supaya produk tak tertutup.

## Pelajaran (Drain Sink Double Bowl – `projects/drain_double_bowl.py`)
1. **Berdiri, kepala dekat atas frame, produk panjang dipegang di pinggang** (dada kosong): tajuk di dada `HEAD_Y≈640`, kad hook di bawah produk `HOOK x=40, y≈1220`, kapsyen `CAPTION_Y≈1640`. Semak snapshot.
2. **Cover bila produk di pinggang**: turunkan blok teks ke `y≈1180` dalam dict `COVERS` supaya seluruh produk nampak.
3. **"Okay" sebelum perkataan lain** ("okay, lutsinar"): perkataan boleh bermula lebih awal daripada masa Whisper ("lut-" hampir terbuang). Uji klip pendek dari 2–3 titik mula + RMS, tamatkan `REMOVE` sebelum mula sebenar perkataan, kemudian transkrip semula klip potongan.

## Pelajaran (Tisu Gantung – `projects/tisu_gantung.py`)
1. **Berdiri, kepala dekat atas frame, produk dipegang di kedua-dua tangan (paras pinggang)**: tajuk di dada `HEAD_Y≈720` (atas produk), kad hook kiri `HOOK x=40, y≈700`, kapsyen di bawah produk `CAPTION_Y≈1640`. Semak snapshot.
2. **Cover bila produk di paras pinggang**: turunkan blok teks ke `y≈1180` dalam dict `COVERS` (lalai 1090) supaya produk lebih nampak; jangan lebih rendah – terkeluar zon 3:4.
3. **Banding kuantiti dengan produk biasa** ("tisu biasa satu pek 1,000 saja"): tajuk "Tisu **biasa?**" → "**1,000** saja ✗", kemudian panel "Sangat **berbaloi.**" menjawab dengan kuantiti produk kita (Harga murah / Satu pek 1,500 pieces / Satu kotak 6 pek).

## Pelajaran (Portable Toilet baldi – `projects/portable_toilet_baldi.py`)
1. **Potongan jangan terlalu rapat** (owner: "sangat sesuai sebutan tak habis"): templat kini `PAD = 0.12`, `MIN_SILENCE = 0.36`; `REMOVE` selepas hujung ayat bermula ~0.2 s selepas perkataan terakhir supaya ada nafas sebelum ayat baru. Projek lama kekal dengan nilai lalai build.py (0.06 / 0.30).
2. **SFX jangan tutup ayat penting**: `SFX_QUIET = [(mula, tamat)]` – tiada whoosh/pop bermula dalam julat itu.
3. **Bayang teks tajuk + kapsyen lebih gelap** (lalai build.py) – terbaca atas produk putih / latar cerah. Ubah per video dengan `TXT_SHADOW`.
4. **Pil label di bawah tajuk**: mencangkung, kepala di kanan dengan sedikit ruang di atas → `HEAD_Y≈80`, `LABEL_Y≈160`, `HOOK x=20, y≈110`, `CAPTION_Y≈1640`. Semak snapshot.
5. **Dua kereta di latar**: `tools/blur_plates.py` (ulang `--box` untuk setiap plat) – jejak latar, semua plat kabur serentak.
6. **Bunyi selepas "beg kuning"** boleh jadi kamera dipegang sahaja → semak transkrip klip pendek, potong dengan `SRC_END`.

## Pelajaran (Atap Nipah Tiruan – `projects/atap_tiruan.py`)
1. **Bunyi pendek selepas jeda kecil boleh jadi suku kata, bukan "nah/ha/okay"**: "me-**ter**" (3 meter, 0.5 meter) dan "**gan**-tung" terpotong kerana jeda ~0.15 s sebelum "t"/"g". Sebelum buang, semak spektrogram video ASAL (`ffmpeg showspectrumpic`): letusan jalur lebar tegak di awal bunyi = konsonan t/k/g, jadi mungkin sambungan perkataan. Banding juga transkrip klip pendek **dengan** dan **tanpa** bunyi itu; perkataan mesti lengkap selepas dipotong. Ragu-ragu → jangan potong.
2. **Baju hijau (atau latar hijau terang) di belakang tajuk**: teks hijau lime tenggelam → tajuk putih, **✓ sahaja hijau** (`G(("Gazebo", False), (" ✓", True))`). Kapsyen atas barang biru/terang pun putih.
3. **Produk tergantung di pagar / paras pinggang, orang berdiri**: tajuk di bawah produk `HEAD_Y≈1450`, kapsyen `CAPTION_Y≈1640`, kad hook kiri bawah `HOOK x=40, y≈1290`, CTA `y≈1230`. Pil label dibuang pada shot kepala tinggi (pil kena kepala).

## Pelajaran (Tai Chi Wellness Patch di kebun – `projects/taichi_patch_kebun.py`)
1. **Berdiri di luar rumah (seluruh badan), produk dipegang di paras perut**: tajuk di dada `HEAD_Y≈520` (640 bertindih produk), kad hook kiri bawah `HOOK x=40, y≈1010`, kapsyen kekal 1380. Semak snapshot.
2. **Kepala lebih rendah dalam satu shot** (tajuk kena dagu): mulakan tajuk + pil label pada potongan shot berikutnya, bukan pada perkataan pertama ayat. Semak pratonton setiap 0.5 s, bukan beberapa snapshot sahaja.
3. **Kapsyen atas rumput / ranting**: kata kunci hijau susah dibaca → guna putih (`False`) untuk perkataan yang jatuh di atas latar itu; hijau hanya di atas baju / seluar / panel.
4. **Perkataan tergantung separuh** ("Wellne– Wellness"): Whisper gabungkan jadi satu perkataan [PANJANG] → semak RMS / spektrogram video ASAL, buang yang separuh, simpan yang penuh.
5. **Hujung perkataan sebelum "okey"** ("memban-tu, okey"): jeda pendek sebelum suku kata akhir bukan hujung perkataan → semak RMS dan mula `REMOVE` selepas suku kata akhir.

## Pelajaran (Pisau Pengupas – `projects/pisau_pengupas.py`)
1. **Berdiri, alat kecil dipegang di dada DAN pinggang (y ~550–1330)**: tajuk dan kapsyen di bawah tangan – `HEAD_Y≈1400`, `CAPTION_Y≈1580`, kad hook `HOOK x=40, y≈1120`. Di `HEAD_Y` 1190 tajuk menutup alat bila ia diturunkan ke pinggang. Semak snapshot.
2. **Gambar produk CTA menutup alat yang dipegang** (lalai `photo_y` 680): turunkan ke `photo_y≈860`.
3. **Hook pendek (~2.7 s) yang terus menyebut senarai kegunaan**: dua kegunaan pertama masuk `sub` kad hook ("Kupas **kulit** · potong **buah**"), kegunaan seterusnya jadi tajuk ✓ ("Buka **botol** ✓"), ditutup "Semua **boleh.**" kalau disebut.

## Pelajaran (Fail A4 Berzip – `projects/fail_zip.py`)
1. **Perkataan pertama video**: bunyi pendek dan perlahan di awal boleh jadi nama produk ("Fail"), bukan "haa" – Whisper kadang-kadang tak menulisnya. Jangan buang berdasarkan RMS sahaja; tanya owner kalau tak pasti. Kalau perlahan, kuatkan dalam salinan video mentah (+9 dB pada perkataan itu) dan letak `HOOK title_at` dalam jeda selepasnya supaya "pop" tak menutupnya.
2. **Kepala di kiri/tengah, ruang atas sempit**: kad hook kanan atas `HOOK x≈560, y≈14` (tajuk pendek sahaja). Semak saat pertama.
3. **Kepala naik kemudian dalam video**: tamatkan pil label sebelum itu supaya tak kena rambut.
4. **Masih bercakap selepas "beg kuning"**: senyapkan audio selepas perkataan itu dalam salinan video mentah (`raw_m.mp4`, arahan dalam config) sebelum build.

## Pelajaran (Scaffolding / Staging – `projects/scaffolding.py`)
1. **Jenama lain di latar** (baldi cat): kaburkan tanpa perlu disuruh – `tools/blur_label.py` (jejak objek itu sendiri), kemudian guna fail kabur sebagai RAW untuk build + cover. Semak setiap babak yang disimpan, PiP panel, cover dan saat kamera zoom (`--fix`).
2. **Arahan kepada jurukamera di awal** ("dekat… fokus"): buang terus, video bermula pada ayat produk pertama.
3. **Berdiri di kanan, produk besar di kiri**: kad hook kiri paras dada `HOOK x=40, y≈470`, tajuk bawah dagu `HEAD_Y≈560`. Di `y=110` kad hook kena cermin mata bila kamera bergerak.
4. **Babak akhir diambil dari jauh**: gambar produk CTA pada 680 kena dagu → `photo_y≈1130` (paras pinggang).

## Pelajaran (Pelekat Cicak – `projects/pelekat_cicak.py`)
1. **Baju cerah (biru/putih) + tajuk di dada**: kecerahan auto (exposure) buat kata hijau pudar → `BRIGHTEN = dict(shadows=0.30, blacks=0.08)` (cerahkan bahagian gelap sahaja) bila footage hanya gelap sedikit (YAVG ~90–100).
2. **Produk putih / kad dibuka di riba** (sampai y ~1700): `CAPTION_Y≈1740` supaya kapsyen kurang bertindih dengan kad. Semak snapshot.
3. **Produk dipegang di kanan semasa CTA**: naikkan gambar produk `photo_y≈560` supaya kurang menutup produk di tangan – pastikan tak kena muka.

## Pelajaran (Sarung Telefon kalis hujan – `projects/sarung_telefon_hujan.py`)
1. **Shot dekat tangan + produk (tunjuk cara guna)**: tiada `HEADLINES` semasa shot itu – hanya pil label "cara guna" + kapsyen, supaya butang/seal tak tertutup.
2. **Berdiri, kepala dekat atas frame, produk dipegang di paras pinggang**: tajuk di dada `HEAD_Y≈640`, kad hook kiri `HOOK x=40, y≈640`, kapsyen `CAPTION_Y≈1500`. Pil label hanya bila kepala tiada di bucu kiri atas. Semak snapshot.
3. **Produk lutsinar**: ambil `PHOTO` masa produk dipegang depan baju (latar sekata), crop ~4:3 dengan seluruh produk di dalam – latar daun/tanah buat bentuknya hilang.
4. **Tajuk panel jangan ulang item 01**: tajuk = hasil ("Boleh **cas.**"), senarai = butiran ("Tak payah **buka**" / "Kabel **belah bawah**" / "Ada **seal**").

## Pelajaran (Tikar Camping – `projects/tikar_camping.py`)
1. **Produk cerah/pucat memenuhi frame** (tulisan putih/hijau susah dibaca): `CAPTION_PILL = True` (kapsyen dalam pil gelap) dan `CTA_DARK = True` (bahagian bawah CTA lebih gelap). Lalai kedua-duanya mati – video biasa kekal rupa asal.
2. **Jeda boleh berada di TENGAH perkataan** ("ba-sah", "da-patkan"): Whisper masih menulis "basah" walaupun "-sah" dah terpotong. Semak RMS (0.02 s) di setiap titik potong, termasuk potongan auto; kalau auto memotong suku kata → `MIN_SILENCE = 0.6` dan buang jeda secara manual dalam `REMOVE`.
3. **Sebutan berulang** ("haa… tengok-tengok"): buang bunyi yang terputus dan ulangannya, simpan **satu** sebutan yang jelas (bandingkan transkrip setiap versi); kemas kini kapsyen ("Tengok,").
4. **Kepala bergerak naik ke tajuk**: semak tajuk pada beberapa frame (bukan satu sahaja); tamatkan tajuk awal / lewatkan tajuk seterusnya, kapsyen teruskan. Potongan berubah → punch-in bertukar segmen, jadi semak semula semua tajuk.

## Pelajaran (Pewangi Poket 5 bau – `projects/pewangi_poket.py`)
1. **Tiada muka, produk bertukar sambil disebut** (sebut "rose" tapi pek seterusnya dah nampak): `VIDEO_AT = {mula segmen ASAL: mula gambar}` anjak gambar sahaja, suara kekal – pek yang nampak = bau yang disebut. Cari masa pek jelas di depan (semak frame setiap ~0.2 s). Boleh juga untuk segmen akhir kalau produk turun dari frame sebelum CTA tamat. **Jangan guna bila muka nampak** (bibir tak sepadan).
2. **Latar cerah / hijau di belakang teks** (bekas hijau, meja cerah): `SHADE = True` – bayang gelap lembut di belakang tajuk & kapsyen ikut `HEAD_Y`/`CAPTION_Y`, hilang semasa CTA. Lalai mati.
3. **Footage malam YAVG 104 masih nampak kusam**: had cerah auto `DARK_Y` kini 110 (dulu 100). Terlalu pudar → `DARK_Y = 100` atau `BRIGHTEN` dalam config projek.

## Pelajaran (Set Mata Tap – `projects/set_tap.py`)
1. **Kabur tulisan/logo pada baju** (bila owner minta): `tools/blur_shirt.py` + dict `BLUR_SHIRT` dalam config projek. Logo dijejak setiap frame dan diisi warna baju; tangan dan produk di depan baju kekal tajam. Produk panjang di depan logo perlu `keys` (hujung, tengah, pangkal) setiap ~0.2 s, lebih rapat bila gerak laju. Semak ~6 frame/saat, frame pertama/terakhir, dan semasa logo masuk/keluar frame. Guna hasilnya sebagai RAW untuk build.py dan cover.py.
2. **Kepala di atas frame, tajuk di dada** (`HEAD_Y≈640`): pil label di bawah tajuk `LABEL_Y≈730` – di 46 pil kena rambut/muka.
3. **Julat saiz disebut** ("pelbagai saiz, dari saiz 6 sampai M12"): tajuk panel dari ciri itu ("Pelbagai **saiz.**"), item = mula julat / hujung julat / kualiti ("Dari saiz **6**" / "Sampai saiz **M12**" / "Heavy **duty**").

## Pelajaran (Sticker Bismillah – `projects/sticker_bismillah.py`)
1. **Sticker / khat panjang dipegang melintang**: jangan tutup tulisan. Tajuk di langit `HEAD_Y≈150`, kad hook bawah produk `HOOK x=40, y≈1170`, kapsyen `CAPTION_Y≈1500`, `CTA y≈1230`, teks cover `y≈1130–1195`. `PHOTO` = frame kedua-dua hujung nampak, crop selebar frame (1080×820).
2. **"Beg kuning" di hujung tak jelas** (angin / berpaling): semak ayat akhir dalam video ASAL sebelum hantar pratonton. Bila owner setuju, ganti "di beg kuning" sahaja dengan sebutan owner dari video lain – `tools/replace_end.py`. Sambung pada jeda tepat sebelum "di"; banding spektrogram supaya tiada perkataan berulang. Banyak link Drive lama dah dipadam (404).
3. **Kekuatan bunyi video akhir**: campuran selepas render boleh jatuh ke −16 LUFS → jalankan `tools/final_audio.sh` (−14 LUFS, gambar tak disentuh) sebelum hantar.

## Pelajaran (Pewangi Poket pelbagai perisa – `projects/pewangi_poket_perisa.py`)
1. **Ada gambar listing produk** (dihantar owner, atau dalam `styles/*/projects/<produk>_assets/`): guna dalam panel + CTA dengan `PHOTO = dict(file="styles/…/gambar.jpg")` (laluan dari root repo), bukan potongan dari video.
2. **Senarai perisa / warna** ("Berry ada, jasmine ada…"): satu tajuk ✓ setiap item ("**Berry** ✓", "Sea **breeze** ✓"), **tiada kapsyen** semasa senarai – ia mengulang tajuk dan bertindih dengan produk.
3. **Duduk, produk dipegang di riba, ada ruang atas kepala**: tajuk kekal di atas `HEAD_Y≈165`, kapsyen di bawah produk `CAPTION_Y≈1690`, kad hook `x=40, y≈60`. Semak snapshot.

## Pelajaran (Stiker Hilux – `projects/stiker_hilux.py`)
1. **Produk putih/cerah yang besar menutup dada sampai pinggang**: kapsyen putih tak terbaca atas produk → turunkan ke bawah produk `CAPTION_Y≈1700`; kalau masih jatuh atas bahagian putih, mulakan panel navy lebih awal (pada ayat itu). Semak snapshot setiap kapsyen.
2. **Ada langit di atas kepala, dada tertutup produk**: kad hook bucu kiri atas `HOOK x=40, y=40`, tajuk `HEAD_Y≈80`, tiada pil label (`LABELS` kosong).
3. **"Okay" rapat dengan perkataan seterusnya** ("okay, harga pun…"): Whisper boleh letak hujung "okay" atas awal perkataan itu. Semak beberapa klip pendek dengan titik mula berbeza + RMS (langkah 0.02 s) sebelum potong – potong lewat 0.17 s sahaja menghilangkan "harga".

## Pelajaran (Pewangi Poket rumah & kereta – `projects/pewangi_poket_rumah.py`)
1. **Berdiri, kepala dekat atas, pek kecil dipegang di dada, baju gelap**: semua teks di bawah pek – tajuk `HEAD_Y≈1400`, kapsyen `CAPTION_Y≈1640`, kad hook `x=40, y≈1230`, `CTA y≈1270` (tak menutup pek di tangan).
2. **Item panel**: jangan guna "Boleh tahan" sahaja (orang faham "bolehlah"). Ganti dengan ciri lain yang disebut ("Bau **menyamankan**"); tempoh ditulis penuh ("Sampai **30 hari**").
3. **Label jenama lain di tepi skrin semasa kamera bergerak**: pecahkan `tools/blur_label.py` kepada beberapa `--scene` pendek (frame rujukan sendiri) + `--fix` bila label separuh keluar frame. Semak SETIAP frame di sambungan babak dan semasa label masuk/keluar, sebelum render pratonton.

## Pelajaran (Perfume Poket – `projects/perfume_poket.py`)
1. **Berdiri di luar rumah, produk di kedua-dua tangan paras dada/perut**: semua teks di bawah produk – `HEAD_Y≈1400`, `HOOK x=40, y≈1220`, `CAPTION_Y≈1640`, `SHADE = True`, CTA `y≈1230` + `photo_y≈1130` supaya gambar CTA tak menutup produk di tangan. Tamatkan pil label sebelum kepala naik.
2. **Langit/baju dah cerah tapi pencerahan auto masih aktif** (YAVG ~100): warna jadi pudar → `BRIGHTEN = dict(shadows=0.25, blacks=0.06)` (bahagian gelap sahaja).
3. **Beberapa pujian pendek berturut-turut, tiada spesifikasi**: satu panel bertajuk pujian pertama ("Sangat **harum.**"), 3 item dari ayat lain (Ada 6 perisa / Senang dibawa / Harga murah). Item 01 jangan ulang tajuk.
4. **Render laju**: `tools/render.sh <hf> <draft|high> <out.mp4>` (4 worker + headless-shell, ~2 fps berbanding ~0.7 fps). Jalankan di latar, jangan serentak dengan `check`.

## Pelajaran (Drain Sink Double Bowl 2 – `projects/drain_double_bowl2.py`)
1. **Berdiri, dinding kosong di atas kepala masa hook**: kad hook kiri atas `HOOK x=40, y≈14` walaupun tajuk di paras dada (`HEAD_Y≈640`) – di y 40 kad kena rambut. Semak snapshot.
2. **Close-up filter, atau hos melintang di dada**: tiada tajuk besar masa itu – pil label ("filter jernih", "salur fleksibel") + kapsyen sahaja supaya produk tak tertutup.
3. **Whisper letak "okay" lewat ~0.6 s** sebelum "anti odour": potongan ikut masa itu membuang "an-" dan meninggalkan "okay" sebenar. Semak RMS (langkah 0.04 s) dari hujung ayat sebelumnya, tamatkan `REMOVE` dalam senyap sebelum perkataan seterusnya, kemudian transkrip semula klip potongan.

## Pelajaran (Drain Sink Double Bowl, valve lutsinar – `projects/drain_double_bowl_valve.py`)
1. **Mencangkung di kiri, ada ruang atas kepala, dinding jubin putih**: `HOOK x=410, y=50` (kanan atas), `HEAD_Y=165`, `SHADE = True`, `CAPTION_Y=1500`.
2. **Kepala naik ke paras tajuk separuh ayat**: tamatkan tajuk + pil label sebelum itu, kapsyen sahaja, sambung label bila kepala turun (dua entri `LABELS`).
3. **Butang CTA < 2 s + bunyi barang di hujung**: senyapkan salinan raw selepas perkataan terakhir (`raw_m.mp4`), `SRC_END` = hujung fail, `TAIL` = hujung fail − hujung suara. Jalankan `--plan` semula pada `raw_m.mp4` sebelum isi masa overlay (potongan auto boleh beranjak ~0.1 s).

## Pelajaran (Sticker Bismillah 3D – `projects/sticker_bismillah_3d.py`)
1. **Dinding kuning/hijau terang di belakang kepala**: kata hijau lime hilang di atasnya → tajuk di dada atas baju gelap `HEAD_Y≈1150`. Semak snapshot supaya tak kena produk bila ia diangkat.
2. **Sticker kecil / produk nipis dipegang di pinggang**: kapsyen di bawah produk `CAPTION_Y≈1780`, blok CTA di atas produk (`y≈975`, `photo_y≈665`, `photo_h≈235`) supaya tulisan produk tak tertutup.
3. **Dinding kosong atas kepala di awal, kepala naik kemudian**: kad hook bucu kiri atas `HOOK x=40, y=40`, ditamatkan sebelum kepala sampai ke kad. Kegunaan pertama masuk `sub`, seterusnya tajuk ✓.
4. **Cover produk nipis di pinggang**: `points=[]` dan blok teks `y≈940–1010` (atas produk) supaya seluruh produk nampak.

## Pelajaran (Tisu Gantung dapur – `projects/tisu_gantung_dapur.py`)
1. **Muka gelap depan dinding cerah**: YAVG tinggi (118) jadi auto-cerah tak hidup → `tools/prep_bright.sh raw.mp4 raw_b.mp4` (cerahkan bahagian gelap sahaja), guna `raw_b.mp4` sebagai RAW untuk build + cover, `BRIGHTEN = None`.
2. **Video 60/120 fps atau render lambat**: sediakan salinan 30 fps dahulu dengan alat yang sama (`--no-bright` kalau cahaya sudah okay). Draf turun daripada 10+ minit kepada ~2 minit.
3. **Tajuk hijau atas baju krim**: `TXT_SHADOW` lebih pekat, bukan `SHADE` (jalur gelap kena dagu semasa hook). Pek cerah di belakang teks CTA → `CTA_DARK = True`.
4. **Berdiri, kepala di kiri atas, produk di kedua-dua tangan**: `HEAD_Y≈720`, `LABEL_Y≈800` (pil bawah tajuk), `HOOK x=40, y≈890`, `CAPTION_Y≈1640`.
5. **Cover, produk di paras pinggang**: teks di dada `y≈500` supaya pek nampak penuh.

## Pelajaran (Fail Daun pelbagai warna – `projects/fail_daun_warna.py`)
1. **`SHADE_END`**: jalur gelap `SHADE` boleh ditamatkan awal (masa selepas potong, cth. dalam panel) supaya close-up produk / kertas label selepas itu tak gelap. Tanpa tetapan ini ia hilang pada mula CTA seperti biasa.
2. **Produk dibuka di dada semasa CTA, ada ruang kosong di kanan kepala**: gambar CTA di tepi kepala `photo_y≈330` – tak tutup produk atau muka.
3. **Berdiri di kiri, kepala di atas frame, produk di pinggang kanan**: tajuk di dada `HEAD_Y≈700`, pil label di bawah tajuk `LABEL_Y≈780`, kad hook `x=40, y≈610` (560 kena dagu), kapsyen `CAPTION_Y≈1640` + `CAPTION_PILL`. `SHADE` dipakai di sini kerana tajuk jatuh atas tingkap terang; kalau tajuk hanya atas baju krim, jangan guna.
4. **Senarai warna** ("warna oren, warna pink…"): satu tajuk ✓ setiap warna, tiada kapsyen semasa senarai, ditutup "Warna **lain** ✓" kalau disebut.

## Pelajaran (Ninjago rumah banglo – `projects/ninjago_banglo.py`)
1. **Produk besar atas meja, orang duduk di belakang**: tajuk di dada `HEAD_Y≈790`, kad hook kiri bawah atas meja `HOOK x=40, y≈1405`, kapsyen di bawah produk `CAPTION_Y≈1745`. Shot produk memenuhi frame → pil label + kapsyen sahaja.
2. **Baju krim + lantai/meja marmar cerah**: `CAPTION_PILL = True`, bukan `SHADE` – jalur gelap SHADE melintang atas produk walaupun tiada tajuk.
3. **Footage gelap sedikit (YAVG ~100), produk berwarna-warni**: `BRIGHTEN = dict(exposure=0.32, shadows=0.12)` – cerah tapi hitam kekal pekat.
4. **Cover ikut kedudukan produk**: produk di bawah frame → teks di dada `y≈610` + satu point pendek; produk di atas + meja kosong di bawah → `y≈1230`.

## Pelajaran (Beg Telefon Waterproof – `projects/beg_telefon.py`)
1. **Berdiri, kepala dekat atas tapi kamera bergerak (dagu sampai ~650), produk di pinggang**: `HEAD_Y≈740`, `LABEL_Y≈850` (pil bawah tajuk), `HOOK x=40, y≈770`, `CAPTION_Y≈1730` (1640 kena produk).
2. **Baju krim**: video ini guna `SHADE = True` dan owner luluskan, tetapi jalur gelap nampak di dada – pilihan pertama kekal tanpa `SHADE` (`TXT_SHADOW` lebih pekat, lihat Tisu Gantung dapur).
3. **Muka gelap di depan dinding terang** (YAVG ≥ 110, pencerahan auto tak jalan): `BRIGHTEN = dict(exposure=0.22, shadows=0.30, blacks=0.05)`.
4. **Produk dipegang di tengah semasa CTA**: `CTA y≈1230` + `photo_y≈560` supaya teks dan kad gambar kurang menutup produk.

## Pelajaran (Pewangi Poket kereta & bilik – `projects/pewangi_poket_kereta.py`)
1. **Berdiri, kepala dekat atas, pek kecil dihulur ke kanan paras dada/pinggang**: semua teks di bawah produk – `HEAD_Y≈1445`, `LABEL_Y≈1335`, `CAPTION_Y≈1610`, `HOOK x=40, y≈1190`, `SHADE = True` (baju pucat). Pada `HEAD_Y 1400` tajuk rapat dengan pek dalam shot punch-in.
2. **Gambar produk CTA**: produk dipegang di dada semasa CTA dan ruang kanan atas kosong → `photo_y≈520`, `y≈1200` supaya pek di tangan tak tertutup.
3. **"Aa" bersambung terus dengan "letak"**: potong di tengah bunyi (di mana jalur "aa" mula turun ke "l" dalam spektrogram), bukan seluruh bunyi – kalau tidak "le-" hilang. Transkrip semula klip selepas potong.

## Pelajaran (Set Sudu Travel – `projects/set_sudu_travel.py`)
1. **Kamera bergerak** (kepala di bucu atas + close-up tangan, kemudian shot lebar): hook di kiri paras dada (`HOOK x=40, y≈690`), tajuk hanya bermula pada shot lebar (`HEAD_Y≈110`); sebelum itu pil label + kapsyen sahaja. Tamatkan pil label sebelum tajuk panjang.
2. **Produk putih + dinding/meja cerah**: `CAPTION_PILL = True`, `SHADE = True`, `CAPTION_Y≈1640`.
3. **Senarai warna terus sebelum CTA**: satu panel "Pelbagai warna." (5 item muat), tiada kapsyen semasa panel.
4. **Produk di pinggang**: CTA `y≈1250`, teks cover `y≈1330–1350` supaya kurang menutup produk.

## Pelajaran (Sticker Bismillah 2 – `projects/sticker_bismillah2.py`)
1. **Khat panjang dipegang rendah** (bawah produk ~1310 px): turunkan teks supaya tak menutup tulisan – `CTA y≈1325`, cover `y≈1290` (bukan 1230 / 1130–1195). Semak frame pertama CTA dan setiap frame cover.
2. **Ayat pujian pendek sebelum CTA** ("Warna sangat menarik. Dia lutsinar. Harga sangat murah."): satu panel "Sangat **menarik.**", satu item setiap ayat, item 01 jangan ulang tajuk ("**Warna** dia" / "Dia **lutsinar**" / "Harga **murah**").
3. **Video pendek, ada bunyi lain selepas "beg kuning"**: jangan potong hujung dengan `SRC_END` (butang CTA jadi < 2 s) – senyapkan bunyi sahaja dalam `raw_m.mp4`, gambar kekal sampai habis.

## Pelajaran (Stiker Hilux video ke-2 – `projects/stiker_hilux_v2.py`)
1. **Ayat penting tenggelam oleh angin / bunyi kertas** (selepas denoise jatuh ~8 dB): kuatkan julat itu sahaja dalam `raw_m.mp4` (highpass 180 Hz + 7 dB + limiter, arahan dalam config), build guna `raw_m.mp4`, kemudian transkrip semula suara yang dah dipotong.
2. **Stiker masih dalam kertas putih** (reka bentuk tak nampak): `PHOTO` = gambar listing yang dah dipasang. Potong keluar logo penjual lain; susun kanan + kiri dalam satu crop ~4:3. Simpan dalam `assets/products/<produk>/`.
3. **Batu / stiker putih di belakang teks**: `CAPTION_PILL = True` + `CTA_DARK = True`.
4. **Hujung perkataan perlahan terpotong** ("Hilu-**x**"): potongan auto anggap desis itu senyap → `MIN_SILENCE = 0.6` dan buang jeda sebenar secara manual dalam `REMOVE`; semak spektrogram video ASAL.

## Pelajaran (Gris Sintetik – `projects/gris_sintetik.py`)
1. **"Haa" rapat dengan "sapu"** ("haa, sapu tu saja"): cari mula bunyi "s" pada tenaga frekuensi tinggi (3.5–7 kHz, langkah 0.02 s) dalam audio ASAL dan tamatkan `REMOVE` tepat sebelumnya – ikut RMS biasa, "s" yang perlahan nampak macam senyap dan "sapu" hilang huruf awal (Whisper tulis "tunggu").
2. **Produk disapu pada kereta (muka hanya di awal dan akhir)**: `HEAD_Y 165`, `CAPTION_Y 1480`, `SHADE = True` (langit / kaca cerah), kad hook kiri paras dada `HOOK x=40, y≈770`. Shot yang ada muka di atas → tiada tajuk, kapsyen sahaja.
3. **Plat kereta hanya nampak semasa berjalan ke tempat lain** (ayat "nanti dulu"): buang terus bahagian itu dalam `REMOVE`, tak perlu kaburkan. Semak frame (5 fps) bahagian yang disimpan di kiri kanan potongan.
4. **Cover dengan botol kecil dipegang di paras pinggang** (y ~1310): naikkan blok teks ke `y≈740` dalam dict `COVERS` (bawah dagu) supaya botol tak tertutup.

## Pelajaran (Seluar Trek sekolah – `projects/seluar_trek_sekolah.py`)
1. **Baju berbelang kuning/hijau di dada, seluar gelap dipegang di pinggang**: teks hijau hilang di atas belang → semua teks di atas kain seluar: `HEAD_Y≈1400`, `LABEL_Y≈1310` (pil atas tajuk), `CAPTION_Y≈1580`, `HOOK x=40, y≈1040`; cover `y≈1180`. Semak snapshot.
2. **Seluar panjang / produk tinggi dalam kad gambar 500×380**: tunjuk seluruh produk, tambah ruang putih di kiri kanan (ffmpeg `pad`, nisbah 500:380). Potong di lutut → nampak macam seluar pendek.
3. **"Aa" pendek melekat pada perkataan** ("aa warna", "aa tak macam"): Whisper gabungkan dengan perkataan. Spektrogram ASAL: "aa" = blok vokal rata, perkataan bermula bila jalur itu berubah → tamatkan `REMOVE` di situ, transkrip semula. Letusan pendek sebelum k/t boleh jadi suku kata ("a-ku") – kekalkan.
4. **Render**: sentiasa guna `tools/render.sh` untuk draf dan akhir. `render` biasa 1 worker ambil 10+ minit untuk video 27 s. Tarik `main` terbaru sebelum mula supaya alat terbaru ada.

## Pelajaran (Tai Chi Wellness Patch, langit biru – `projects/taichi_patch_langit.py`)
1. **"Lelaki, okey"**: suku kata "-ki" datang selepas jeda kecil (~0.15 s) dan nampak macam permulaan "okey" → jangan potong. Mula `REMOVE` selepas "-ki" tamat, kemudian semak spektrogram klip POTONGAN (Whisper tetap tulis "lelaki" walaupun "-ki" hilang).
2. **Berdiri, kepala dekat atas frame, produk dipegang di dada** (~560–1070 semasa punch-in): tajuk di perut `HEAD_Y≈1110`, kapsyen `CAPTION_Y≈1450` – produk tak tertutup.
3. **Berdiri di kiri, langit kosong di kanan pada awal video**: kad hook kanan atas `HOOK x≈530, y≈80` (tajuk pendek sahaja).

## Pelajaran (Pelekat Lipas – `projects/pelekat_lipas_semut.py`)
1. **Duduk, kepala dekat atas, produk dikipas di dada, seluar gelap**: semua teks di bawah produk – `HEAD_Y≈1465`, pil label tepat di atas tajuk `LABEL_Y≈1375`, `CAPTION_Y≈1650`, kad hook `HOOK x=40, y≈1290`, teks cover `y≈1290`. Tajuk pendek supaya tak bertindih barang di tangan sebelah lagi (paket umpan).
2. **Langkah penggunaan disebut berturut-turut**: satu panel "cara guna" – tajuk = langkah utama ("Tabur **umpan.**"), item 01/02/03 = langkah + hasil yang disebut (Buka seal / Tabur umpan ni / Cicak, lipas akan datang).

## Pelajaran (Tikar Kemping dua warna – `projects/tikar_kemping.py`)
1. **Kain/tikar besar dibentang, kepala dekat atas frame**: semua teks diletak atas kain – `HOOK x=40, y≈900`, `LABEL_Y≈1170`, `HEAD_Y≈1290`, `CAPTION_Y≈1510`, dengan `SHADE = True` dan `CTA_DARK = True`. Semak snapshot.
2. **Harga disebut sebelum "Berminat…"**: mulakan CTA pada ayat harga (kicker "HARGA BERBALOI"), butang muncul sebelum "Berminat…" supaya kelihatan ≥ 2 s.

## Pelajaran (Stand Roller – `projects/stand_roller.py`)
1. **Duduk di lantai, kepala di kiri atas, produk panjang atas lantai** (~1230–1800): tajuk di dada `HEAD_Y≈720`, kapsyen atas seluar gelap `CAPTION_Y≈1080`, kad hook kanan atas `HOOK x=560, y≈60` (tajuk pendek), pil label hanya semasa close-up tanpa muka, CTA `y≈1230` + `photo_y≈330` (kanan kepala).
2. **Lantai cerah atau tangan di belakang kapsyen**: `CAPTION_PILL = True` + `CTA_DARK = True` dari draf pertama.
3. **Ayat sampingan ("Kalau tak nak,")**: buang kalau ayat sebelum dan selepasnya masih bersambung.

## Pelajaran (Paip Sinki Berkembar – `projects/paip_sinki_berkembar.py`)
1. **Botol/bekas hijau berjenama di latar + kamera banyak bergerak**: `tools/blur_green.py raw.mp4 raw_b.mp4` (cari ikut warna, tanpa jejak; tangan dan penutup botol kekal tajam). Jangan guna kalau produk sendiri hijau. Semak pada saiz penuh, termasuk tub kecil di sebelah botol.
2. **Demo sinki/paip (muka kiri atas, paip di tengah, close-up air)**: semua teks di bawah – `HEAD_Y≈1400`, `LABEL_Y≈1290`, `CAPTION_Y≈1580`, `SHADE = True`, `HOOK x=430, y=36`, CTA `y≈1200`, `photo_y≈330`.
3. **Muka gelap depan jubin putih**: `tools/prep_bright.sh … --soft` (kecerahan penuh jadikan dinding pudar).

## Pelajaran (T-shirt microfiber – `projects/baju_microfiber.py`)
1. **Baju dibentang depan dinding kuning cerah** (hijau lime tak nampak pada dinding): semua teks atas kain – `HOOK x=40, y≈960`, `LABEL_Y≈1225`, `HEAD_Y≈1330`, `CAPTION_Y≈1530`, cover `y≈1290`, dengan `SHADE = True` dan `CTA_DARK = True`.
2. **Dinding kosong di kanan kepala semasa CTA**: `photo_y≈330`, `CTA y≈1200` – gambar produk di dinding, muka dan baju tak tertutup.
3. **"Apa lagi? Sementara stok masih ada, dapatkan di beg kuning"**: CTA mula pada "Apa lagi?" (kicker "STOK MASIH ADA"), butang ~1 s kemudian supaya kelihatan ≥ 2 s.

## Pelajaran (Slipper Viral – `projects/slipper_viral.py`)
1. **Berdiri, produk di pinggang, kemudian close-up tanpa muka**: kad hook di bawah produk `HOOK x=40, y≈1370`, `CAPTION_Y≈1720`, tajuk `HEAD_Y≈165` + pil label hanya masa muka tiada dalam frame; bila muka nampak → kapsyen atau panel sahaja.
2. **CTA, produk di pinggang**: gambar produk di dinding kosong tepi kepala `photo_y≈300`, teks `y≈1290`, `CTA_DARK = False`.
3. **"Okay, nah" antara setiap ayat** (Whisper selalu tak tulis): "okay" = letusan "k" ~0.1 s bersendirian, "nah" = blok vokal rata ~0.2 s. Buang dari senyap sebelum "okay" hingga lekuk tenaga selepas "nah". Letusan "k" juga boleh jadi suku kata ("ya-**kin**") → uji klip pendek dahulu.

## Pelajaran (Paip Singki boleh bengkuk – `projects/paip_singki_bengkuk.py`)
1. **Awal video gelap, bahagian lain cerah**: cerahkan setiap bahagian berasingan dalam `raw_b.mp4` (dua `curves` dengan `enable` ikut masa, pertukaran tepat di tempat potongan), `BRIGHTEN = None`.
2. **Produk di pinggang sampai bawah frame, muka di atas**: pil label di dada (`LABEL_Y≈1010`), tiada kapsyen pada ayat pendek itu.
3. **Close-up produk tanpa muka**: tajuk atas sahaja (`HEAD_Y≈165`), tiada kapsyen; tajuk tamat sebelum muka masuk ke frame.
4. **Paip dipegang di dada/pinggang semasa CTA**: `CTA y≈1325`, `photo_y≈790` – muka dan kepala paip kekal nampak.

## Pelajaran (Koyok Halia – `projects/koyok_halia.py`)
1. **Baju biru kehijauan cerah, kepala di atas frame, pek dipegang di pinggang**: tajuk putih di dada `HEAD_Y≈720` (✓ sahaja hijau), pil label di bawah tajuk `LABEL_Y≈800`, kad hook `HOOK x=40, y≈745` (655 kena dagu), kapsyen di bawah produk `CAPTION_Y≈1700` dengan `CAPTION_PILL = True`, `CTA_DARK = True`.
2. **Tempat tampal disebut berturut-turut** (bahu / betis / tapak kaki / sebelum tidur): satu panel "Cuba **tampal.**" berlabel "bila lenguh", satu item setiap tempat.
3. **Ayat diulang**: semak suku kata akhir setiap ambilan pada spektrogram video ASAL – Whisper tetap menulis "betis" walaupun hanya "be–" yang berbunyi. Simpan ambilan yang lengkap.
4. **"Aa / haa / okey" sebelum hampir setiap ayat**: transkrip tak menulis kebanyakannya → semak permulaan setiap ayat (RMS 0.02 s + spektrogram), tamatkan `REMOVE` dalam jeda sebelum perkataan sebenar.

## Pelajaran (Kerusi Lipat coklat – `projects/kerusi_lipat_supertribe.py`)
1. **Kerusi besar dibuka di depan badan**, kepala di kanan atas, dinding kiri atas kosong: kad hook di dinding `HOOK x=40, y=40`; label, tajuk dan kapsyen atas kain kerusi (`LABEL_Y≈1170`, `HEAD_Y≈1290`, `CAPTION_Y≈1510`) dengan `SHADE` + `CTA_DARK = True`. Close-up kaki → pil label + kapsyen sahaja.
2. **Kamera menggelap sendiri di tengah video**: `tools/brighten_ramp.sh` – cari julat gelap (YAVG setiap 0.25 s), kemudian cerahkan julat itu sahaja dengan peralihan lembut.
3. **Kotak berjenama berwarna terang di latar + kamera laju**: `tools/blur_color.py` – kabur ikut warna dalam `--area`, tanpa jejakan. Produk dan tangan mesti di luar kawasan itu atau berlainan warna.

## Pelajaran (Puzzle Matematik – `projects/puzzle_matematik.py`)
1. **Tangan + produk sahaja, produk di atas/tengah frame**: semua teks di bawah produk (`HEAD_Y≈1400`, `LABEL_Y≈1310`, `CAPTION_Y≈1580`, `HOOK x=40, y≈1230`, `SHADE` + `CTA_DARK = True`), cover `y≈1170`.
2. **Footage gelap + kebiruan**: cerahkan dan betulkan warna dalam salinan `raw_b.mp4` sebelum build (arahan di atas config projek), `BRIGHTEN = None`.
3. **"Aa" pendek melekat sebelum perkataan** ("aa bagi", "aa dengan", "aa boleh") tak muncul dalam transkrip → semak spektrogram ASAL di setiap awal ayat.
4. **Senarai operasi matematik**: satu panel dengan simbol (Tambah +, Tolak −, Darab ×, Bahagi ÷, Sama dengan =).
5. **CTA tanpa muka**: gambar produk di bucu kanan atas (`photo_y≈130`, `CTA y≈1190`).

## Pelajaran (Stand Beroda peti sejuk – `projects/stand_peti.py`)
1. **Jenama kecil pada permukaan licin & gelap** (ELBA pada pintu peti sejuk): `tools/blur_logo_flat.py` – logo dicari dalam setiap frame, tangan yang lalu di depannya kekal tajam. Jalankan sekali, kemudian betulkan julat tersasar dengan `--span`. Semak semua petak `check.jpg`.
2. **Berdiri, kepala dekat atas, produk besar dipegang di pinggang, dada kosong**: `HEAD_Y≈640`, `LABEL_Y≈730`, `CAPTION_Y≈1700`, `HOOK x=24, y=40` (tajuk pendek), `CTA y≈1270` tanpa `CTA_DARK` (produk kelabu hilang dalam gelap).
3. **Muka turun semasa CTA** (kamera berundur): gambar produk di bucu kanan atas – `photo_y≈80, photo_right=30, photo_w=310, photo_h=235`. Semak frame awal, tengah dan akhir CTA.
4. **Cover produk besar di pinggang**: teks di dada `y≈440–520`, `points=[]`, supaya seluruh produk nampak.

## Pelajaran (Jaring Tingkap – `projects/jaring_tingkap.py`)
1. **Jaring lutsinar besar dibentang (pinggang–kaki)**: semua teks atas jaring macam tikar kemping – `HOOK x=40, y≈900`, `LABEL_Y≈1170`, `HEAD_Y≈1290`, `CAPTION_Y≈1510`, `SHADE = True`, `CTA_DARK = True`. Muka dan dada tak tertutup.
2. **Gambar produk jaring**: guna gambar gunting (`assets/products/jaring_tingkap/crop/gunting.jpg`), bukan tapak tangan – dalam kad kecil jaringnya tak nampak.
3. **"Mere-put"**: "-put" datang selepas jeda ~0.2 s dan nampak macam "okey" → jangan potong; uji transkrip klip dengan dan tanpa bunyi itu.

## Pelajaran (Tai Chi Wellness Patch di meja – `projects/taichi_patch_meja.py`)
1. **Duduk di meja, produk dipegang di dada, bahagian depan meja kosong**: semua teks atas meja – `HEAD_Y≈1620`, `LABEL_Y≈1530`, `CAPTION_Y≈1760`; kad hook di dinding kosong kanan atas `HOOK x=530, y=80`; CTA `y≈1385`, `photo_y≈330`. Bungkusan cerah di belakang tajuk → `TXT_SHADOW` lebih gelap.
2. **Nama produk panjang (3 baris) pada cover**: `y≈1200` + `points=[]` supaya teks tak terkeluar di bawah.
3. **"Aa" tersembunyi** selepas nama produk / sebelum "Kalau…": semak bunyi ASAL walaupun transkrip tak tunjuk. Kalau yang tinggal hanya "ni" tergantung (~0.2 s), buang sekali dan mula pada "Khas untuk…". Lepas potong, anjak semua masa teks dan semak semula hujung kumpulan kapsyen.

## Pelajaran (Set Penyapu – `projects/penyapu_set.py`)
1. **Alat bertangkai panjang, kamera banyak bergerak**: `HEAD_Y≈700` (dada), `CAPTION_Y≈1640` + `CAPTION_PILL = True`, `HOOK x=40, y≈14` tamat (~2.7 s) sebelum kepala naik ke kad, CTA `y≈1190` + `photo_y≈780` (70 menutup muka), cover `y≈730` dengan `points=[]`.
2. **Gambar produk kelabu/gelap**: ambil frame produk atas lantai cerah, bukan depan almari gelap yang berselerak.
3. **Produk dilipat di paras tajuk**: tiada tajuk, hanya pil label "boleh lipat" + kapsyen.
4. **Kabur jenama semasa kamera laju** (`blur_label.py`): frame rujukan pegun, templat = objek sebelah label (tombol dapur, penutup baldi, hujung hos), `--fix` bila label masuk/keluar frame, dan semak semula selepas setiap potongan – label boleh muncul balik.

## Pelajaran (Mop + baldi berputar – `projects/mop_putar.py`)
1. **Mop / alat lantai, kebanyakan shot lantai + baldi tanpa muka**: `HEAD_Y≈165`, `HOOK x=40, y≈60`, `CAPTION_Y≈1720` (bawah baldi) + `CAPTION_PILL = True`, `CTA_DARK = True`; tiada tajuk semasa muka di atas frame. CTA diambil dari jauh: `photo_y≈100` (kanan atas), `CTA y≈1230`. Cover B: frame baldi tinggi dalam skrin, teks di bawahnya `y≈1290`.
2. **Kepala di bucu atas dalam mana-mana shot + tajuk di atas**: jangan guna `SHADE` (jalur gelap menutup muka) – guna `TXT_SHADOW` pekat.
3. **Label jenama lain, kamera laju/zoom atau label separuh terlindung**: `tools/blur_keys.py` + `BLUR_KEYS` dalam config projek (kotak kunci dijejak optical flow dua arah). Semak juga frame SEBELUM kunci pertama.

## Pelajaran (Scaffolding lipat – `projects/scaffolding_lipat.py`)
1. **Orang berdiri di kanan, dinding kosong di bawah papan scaffolding**: semua teks atas dinding – `HOOK x=40, y≈1060`, `HEAD_Y≈1180`, kapsyen 1380, `CTA y≈1150` + `photo_y≈1130`, cover `y≈1130–1150`. Muka dan papan tak tertutup. Papan turun ke paras tajuk semasa diangkat → pil label sahaja.
2. **Dinding kelabu cerah**: `CAPTION_PILL = True` + `TXT_SHADOW` pekat, bukan `SHADE` (nampak macam jalur gelap melintang).
3. **Baldi cat berjenama keluar masuk frame, kamera bergerak**: `tools/blur_bucket.py` – penutup baldi dicari dalam setiap frame, badan baldi di bawahnya dikabur. Separuh terlindung / di tepi skrin → tambah `--key`.
4. **Muka gelap, dinding cerah**: cerah lembut (`prep_bright.sh --soft`) – versi penuh memudarkan warna baju.
5. **Gambar produk scaffolding**: `assets/products/scaffolding/p6_produk.jpg` (listing tanpa tulisan/orang) untuk `PHOTO`.
