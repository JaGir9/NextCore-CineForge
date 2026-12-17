# Multi-Bahasa Natural Otomatis

Modul ini membuat satu proyek dapat diproduksi dalam satu atau banyak
bahasa target hanya dari perintah bahasa pengguna, misalnya “buat versi
Jepang”, “versi Inggris dan Arab”, atau “multi-bahasa: Indonesia, Korea,
Mandarin”. Skill mengurus lokalisasi naskah, voice casting per karakter,
emosi dan intonasi, timing, subtitle, teks layar, metadata, dan QC
native-like. Tujuannya dialog terdengar seperti ditulis dan diucapkan
penutur asli bahasa target, bukan terjemahan kaku dan bukan suara datar
seperti robot.

Modul ini bekerja di atas
[Audio-First Natural Sync](audio-first-natural-sync.md): voice-over setiap
bahasa dibuat per karakter dan per baris sebelum video versi bahasa itu,
lalu storyboard, segment, ekspresi, gerakan bibir, handle, dan potongan
scene mengikuti timeline suara versi tersebut.

## Prinsip pengendali

1. **Bahasa target adalah perintah produksi.** Pengguna cukup menyebut
   bahasa, audiens/negara, dan dialek bila diinginkan. Agen tidak
   memaksa pengguna mengisi formulir panjang; nilai default modul ini
   dipakai dan dicatat di brief versi bahasa.
2. **Lokalisasi, bukan terjemahan kata per kata.** Dialog ditulis ulang
   seperti naskah asli bahasa target: idiom, sapaan, humor, tingkat
   kesopanan, ritme kalimat, dan cara mengekspresikan emosi disesuaikan
   dengan budaya target sambil mempertahankan makna, beat adegan, dan
   fungsi dramatik setiap baris.
3. **Voice Bible per bahasa × karakter.** Setiap kombinasi bahasa dan
   karakter mempunyai Voice Bible sendiri. Karakter yang sama dalam
   bahasa berbeda mempertahankan identitasnya (kesan usia, warna suara,
   tempo dasar, kebiasaan bicara), tetapi aksen dan cara bicaranya
   natural di setiap bahasa.
4. **Suara datar adalah blocker.** Baris beremosi penting yang terdengar
   datar, generik, atau seperti robot wajib dibuat ulang per baris,
   berapa pun skor totalnya. Suara karakter yang tertukar juga blocker.
5. **Bahasa belum didukung tidak diganti diam-diam.** Agen wajib memberi
   tahu, lalu menawarkan jalur alternatif yang jelas (lihat bagian
   bahasa belum didukung).
6. **Setiap versi bahasa adalah produksi sendiri.** Timing, subtitle,
   metadata, sidik jari ContentGuard, dan QC dihitung per versi, bukan
   disalin dari versi bahasa lain.

## Registry bahasa voice-over Muse

Registry berikut adalah keadaan **17 Desember 2026** dan wajib dicek
ulang saat produksi karena dukungan backend dapat berubah. Jangan
menjanjikan bahasa di luar registry tersedia sebagai voice-over Muse
tanpa verifikasi saat itu.

| Kode | Bahasa | Default dialek/aksen | Arah tulisan |
|---|---|---|---|
| ar | Arab | Arab standar/modern (MSA) | kanan-ke-kiri |
| bn | Bengali | standar | kiri-ke-kanan |
| zh | Chinese/Mandarin | Mandarin | kiri-ke-kanan |
| nl | Belanda | standar | kiri-ke-kanan |
| en | Inggris | Amerika (en-US) | kiri-ke-kanan |
| fr | Prancis | standar | kiri-ke-kanan |
| de | Jerman | standar | kiri-ke-kanan |
| he | Ibrani | standar | kanan-ke-kiri |
| hi | Hindi | standar | kiri-ke-kanan |
| id | Indonesia | Indonesia baku hangat | kiri-ke-kanan |
| it | Italia | standar | kiri-ke-kanan |
| ja | Jepang | standar sopan-natural | kiri-ke-kanan |
| kn | Kannada | standar | kiri-ke-kanan |
| ko | Korea | standar sopan-natural | kiri-ke-kanan |
| ms | Melayu | standar | kiri-ke-kanan |
| mr | Marathi | standar | kiri-ke-kanan |
| pl | Polandia | standar | kiri-ke-kanan |
| pt | Portugis | Brasil (pt-BR) | kiri-ke-kanan |
| es | Spanyol | Amerika Latin netral | kiri-ke-kanan |
| tl | Tagalog | standar | kiri-ke-kanan |
| ta | Tamil | standar | kiri-ke-kanan |
| te | Telugu | standar | kiri-ke-kanan |
| th | Thai | standar | kiri-ke-kanan |
| tr | Turki | standar | kiri-ke-kanan |
| vi | Vietnam | standar | kiri-ke-kanan |

Total registry: **25 bahasa**.

Contoh bahasa yang **belum didukung** voice-over Muse pada tanggal
registry: Rusia, Urdu, Persia/Farsi, Ukraina, Punjabi, Rumania, dan
Swahili. Kanton juga dinyatakan belum terpisah didukung; perintah
“China” atau “Chinese” diarahkan ke Mandarin dan hal itu dinyatakan
terbuka kepada pengguna.

## Default dialek dan aksen

Default berikut dipakai bila pengguna tidak menentukan lain, dan selalu
dapat ditimpa perintah pengguna atau kebutuhan audiens:

- **Inggris:** Amerika (en-US) untuk target global/USA; Inggris Raya
  (en-GB) bila diminta atau audiensnya jelas Inggris Raya.
- **Arab:** Arab standar/modern (MSA) untuk edukasi dan berita; dialek
  Mesir atau Saudi hanya bila diminta dan suara backend mendukung.
- **Chinese:** Mandarin. Kanton belum terpisah didukung.
- **Spanyol:** Amerika Latin netral untuk target luas; Spanyol Eropa
  bila diminta.
- **Portugis:** Brasil (pt-BR) sebagai default luas; Portugal bila
  diminta.
- **Indonesia:** Indonesia baku hangat. Melayu adalah bahasa sendiri
  (ms), bukan varian Indonesia.
- **Jepang dan Korea:** standar sopan-natural sesuai audiens; tingkat
  kesopanan setiap karakter dikunci di Voice Bible dan konsisten
  antaradegan.
- **Hindi dan Urdu:** Hindi didukung, Urdu belum. Keduanya tidak boleh
  dicampur atau dianggap sama.

Dialek yang sangat spesifik dapat kurang sempurna di backend suara.
Pilot baris tersulit menentukan apakah dialek itu layak produksi penuh.

## Mode pemeran

Mode pemeran menentukan siapa yang berbicara. Semua mode dapat dibuat
dalam satu bahasa atau banyak bahasa.

- **Solo satu karakter:** satu karakter berbicara sendiri. Emosi dan
  intonasinya berubah mengikuti adegan; jeda napas dan reaksi wajah
  menjaga monolog tidak monoton.
- **Narator saja:** satu suara menceritakan seluruh video. Narator
  mempunyai Voice Bible sendiri dan tidak berubah identitas antaradegan.
- **Narator + karakter:** narator dan setiap tokoh yang berbicara
  mempunyai suara berbeda dan tidak tertukar.
- **Ensemble banyak karakter:** setiap karakter mempunyai Voice Bible
  sendiri per bahasa. Dalam satu shot close-up sebaiknya hanya satu
  pembicara utama yang bibirnya terlihat jelas; pembicara lain memakai
  reaksi pendengar, over-shoulder, shot lebar, atau suara luar layar.
- **Karakter sama dalam banyak bahasa:** identitas karakter
  dipertahankan lintas bahasa (kesan usia, warna suara, tempo dasar,
  kebiasaan bicara), sedangkan aksen, idiom, dan ritme kalimat natural
  di setiap bahasa. Voice ID berbeda per bahasa, misalnya
  `hamster-id-v1`, `hamster-ja-v1`, `hamster-ar-v1`.
- **Karakter anak dan hewan:** suara disesuaikan dengan kesan usia dan
  ukuran tokoh tanpa terdengar seperti orang dewasa yang dipaksakan.
  Untuk hewan, gerakan mulut sederhana dan sinkronisasi lebih mudah;
  jangan membuat suara anak yang meniru anak nyata tertentu.
- **Dialog tumpang tindih:** hanya dipakai bila adegan memang
  memerlukannya, misalnya terkejut bersamaan atau keramaian yang
  disengaja, dan kata kunci tetap harus jelas. Overlap dicatat di
  ledger timing; overlap yang membuat dialog tidak dapat dipahami
  adalah blocker.
- **Nyanyian:** bahasa, ritme, melodi, dan gerakan bibir mengikuti lagu.
  Musik dikunci sebelum visual dibuat, lirik dilokalkan agar dapat
  dinyanyikan (jumlah suku kata dan tekanan mengikuti melodi), bukan
  sekadar diterjemahkan.

## Alur otomatis per versi bahasa

1. **Parse perintah.** Catat bahasa target, audiens/negara, dialek bila
   disebut, mode pemeran, dan daftar karakter yang berbicara.
2. **Cek registry.** Bahasa didukung dilanjutkan; bahasa belum
   didukung masuk jalur alternatif dan tidak diganti diam-diam. Jalankan
   `scripts/plan_language_versions.py` untuk rencana versi yang dapat
   diaudit.
3. **Brief versi bahasa.** Isi
   [template brief versi bahasa](../templates/language-version-brief.md)
   untuk setiap bahasa: audiens, dialek, mode pemeran, daftar karakter,
   dan keputusan subtitle/metadata.
4. **Lokalisasi naskah.** Tulis ulang dialog seperti penutur asli.
   Pertahankan makna, emosi, informasi penting, dan beat adegan;
   sesuaikan idiom, sapaan, humor, kesopanan, satuan, dan referensi
   budaya. Jangan menerjemahkan kata per kata.
5. **Voice Bible per bahasa × karakter.** Kunci suara, kesan usia,
   aksen, tempo, rentang emosi, kebiasaan bicara, dan Voice ID setiap
   kombinasi bahasa dan karakter dengan
   [template Voice Bible](../templates/voice-bible.md).
6. **Kamus pengucapan.** Kunci cara baca nama tokoh, nama tempat,
   angka, singkatan, dan istilah khusus per bahasa di
   [template kamus pengucapan](../templates/pronunciation-lexicon.md).
7. **Pilot baris tersulit.** Buat dan nilai dulu baris emosi ekstrem,
   nama sulit, dialog cepat, nyanyian, dan close-up bibir terlihat.
   Produksi penuh hanya setelah pilot lulus QC native-like.
8. **Voice-over per karakter per baris.** Buat sebelum video versi
   bahasa itu, dengan emosi, intensitas, jeda, dan napas per baris.
9. **Timing dihitung ulang.** Durasi scene, segment, handle, dan
   potongan mengikuti suara versi bahasa itu. Jangan memaksa dialog
   bahasa lain masuk ke timing bahasa sumber.
10. **Subtitle dan teks layar.** Ikuti aturan RTL dan CJK di bawah.
11. **Metadata dilokalkan.** Judul, deskripsi, hashtag, dan teks
    thumbnail ditulis untuk audiens bahasa itu, bukan diterjemahkan
    harfiah.
12. **QC native-like dan ContentGuard versi bahasa.** Lihat bagian QC
    dan ContentGuard di bawah sebelum versi dinyatakan selesai.

## Subtitle, teks layar, RTL, dan CJK

- **Arab (ar) dan Ibrani (he)** adalah bahasa kanan-ke-kiri (RTL).
  Subtitle, teks layar, dan metadata dirender kanan-ke-kiri dengan font
  yang mendukung aksaranya; angka, nama Latin, dan tanda baca campuran
  diperiksa agar urutannya tidak terbalik secara visual. Jangan
  membalik teks secara manual untuk mengakali renderer.
- **Jepang (ja), Mandarin (zh), dan Korea (ko)** dipotong per frasa
  makna, bukan per kata dan bukan di tengah frasa. Batas karakter per
  baris lebih pendek daripada bahasa Latin karena setiap karakter
  membawa makna lebih padat.
- Batas awal karakter per baris subtitle: bahasa Latin sekitar 42,
  Arab/Ibrani sekitar 38, CJK sekitar 16–20, Thai sekitar 35. Nilai ini
  titik awal yang disesuaikan dengan ukuran font, rasio, dan kecepatan
  baca audiens; subtitle anak lebih pendek dan lebih lambat.
- Subtitle mengikuti awal dan akhir ucapan versi bahasa itu. Nama
  pembicara hanya ditampilkan bila konteks visual tidak cukup.
- Teks di dalam gambar hasil generate tidak diandalkan untuk bahasa
  apa pun; teks penting ditambahkan saat editing agar ejaan dan arah
  tulisan benar.

## Bahasa yang belum didukung

Bila bahasa target tidak ada di registry saat produksi, agen wajib:

1. memberi tahu pengguna bahasa itu belum didukung voice-over Muse;
2. tidak menggantinya diam-diam dengan bahasa lain;
3. menawarkan jalur alternatif yang jelas:
   - subtitle bahasa target dengan voice-over bahasa lain yang dipilih
     pengguna;
   - rekaman suara manusia;
   - layanan TTS eksternal yang mendukung bahasa itu, dengan izin,
     lisensi, dan biaya dinyatakan sebelum dipakai;
   - menunggu dukungan backend;
4. mencatat pilihan pengguna di brief versi bahasa.

Contoh: perintah “buat versi Rusia” menghasilkan status WARN dengan
jalur alternatif di atas, bukan video berbahasa lain yang diklaim
sebagai versi Rusia.

## Produksi banyak versi

- Satu visual dasar boleh dipakai ulang hanya bila timing setiap bahasa
  tetap sinkron. Bila durasi dialog berbeda jauh, scene dipotong atau
  disesuaikan per versi, bukan dipaksa masuk.
- Struktur folder per bahasa memakai kode bahasa, misalnya `id/`,
  `en/`, `ja/`, `ar/`, masing-masing dengan brief versi, Voice Bible,
  kamus pengucapan, ledger timing, subtitle, dan laporan QC sendiri
  agar file tidak tertukar.
- Setiap versi mempunyai pilot baris tersulit sendiri. Lulus pilot
  Bahasa Indonesia tidak membuktikan versi Arab atau Jepang natural.
- Urutan produksi yang disarankan: versi bahasa utama sampai lulus QC,
  lalu versi bahasa berikutnya satu per satu. Jangan menggenerate semua
  bahasa sekaligus sebelum satu versi terbukti natural.

## QC native-like per bahasa

Setiap versi bahasa diperiksa terhadap:

- tata bahasa dan pilihan kata penutur asli;
- idiom, sapaan, humor, dan tingkat kesopanan yang sesuai audiens;
- pengucapan nama, angka, singkatan, dan istilah sesuai kamus
  pengucapan;
- intonasi, emosi, intensitas, jeda, dan napas mengikuti adegan;
- identitas suara setiap karakter konsisten dan tidak tertukar;
- gerakan bibir, ekspresi, dan reaksi pendengar selaras dengan suara;
- subtitle terbaca, arah tulisan benar, dan sinkron dengan ucapan;
- judul, deskripsi, hashtag, dan teks thumbnail natural untuk audiens
  bahasa itu.

Blocker versi bahasa: suara datar/robotik pada emosi penting, suara
karakter tertukar, pengucapan nama penting salah, dialog terpotong di
tengah kata, subtitle RTL terbalik atau tidak terbaca, dan metadata
yang menyesatkan audiens bahasa target. Baris yang gagal dibuat ulang
per baris; kegagalan satu bahasa tidak membatalkan versi bahasa lain
yang sudah lulus.

## ContentGuard versi dubbing dan bahasa

Versi bahasa dapat sah bila audiens, penyajian, dan nilai lokalnya
jelas serta haknya terpenuhi. Namun dubbing atau subtitle massal tanpa
nilai lokal adalah risiko konten berulang, templat, generik, dan
produksi massal. Setiap versi wajib mempunyai:

- judul dan deskripsi yang dilokalkan untuk audiensnya;
- sidik jari konten tercatat dan dibandingkan dengan versi lain serta
  video channel sendiri;
- nilai lokal yang nyata, misalnya contoh, sapaan, referensi, atau
  penyajian yang relevan untuk audiens bahasa itu;
- audit hak suara, musik, dan aset yang sama seperti versi utama.

Mengubah bahasa saja tidak otomatis menjadi nilai tambah dan tidak
otomatis aman dari penilaian berulang. Baca
[ContentGuard Universal](contentguard-universal.md).

## Script perencana versi bahasa

`scripts/plan_language_versions.py` menerima JSON berisi mode pemeran,
daftar karakter, dan daftar versi bahasa, lalu:

- memvalidasi setiap bahasa terhadap registry 25 bahasa;
- menyelesaikan nama bahasa Indonesia/Inggris dan kode bahasa;
- memberi default dialek, arah tulisan, aturan subtitle, folder versi,
  dan Voice ID per bahasa × karakter;
- memberi status PASS untuk versi yang didukung, WARN beserta jalur
  alternatif untuk bahasa yang belum didukung, dan FAIL untuk rencana
  yang tidak dapat dijalankan (tanpa karakter, mode pemeran tidak
  dikenal, atau versi bahasa duplikat);
- mengeluarkan laporan JSON atau Markdown.

Contoh masukan: `examples/sample-multi-language-plan.json`.

## Batas jujur

- Natural untuk narasi, edukasi, drama, dan dialog biasa. Emosi ekstrem
  seperti menangis sungguhan, tertawa panjang, atau berteriak marah
  tetap diuji per baris dan dapat memerlukan suara alternatif atau
  rekaman manusia.
- Dialek yang sangat spesifik dapat kurang sempurna; pilot menentukan.
- Registry 25 bahasa adalah keadaan 17 Desember 2026, bukan janji
  permanen. Cek ulang dukungan backend saat produksi.
- Modul ini mengatur proses dan QC; ia tidak menjamin setiap hasil TTS
  terdengar seperti penutur asli tanpa pilot dan penilaian hasil dengar.

## Checklist

- [ ] Bahasa target, audiens, dialek, dan mode pemeran tercatat.
- [ ] Setiap bahasa dicek terhadap registry saat produksi.
- [ ] Bahasa belum didukung diberi tahu dan jalur alternatifnya dipilih
      pengguna, bukan diganti diam-diam.
- [ ] Naskah dilokalkan seperti penutur asli, bukan kata per kata.
- [ ] Voice Bible per bahasa × karakter dan Voice ID dikunci.
- [ ] Kamus pengucapan per bahasa dikunci.
- [ ] Pilot baris tersulit setiap bahasa lulus QC native-like.
- [ ] Timing, subtitle, teks layar, dan metadata dihitung per versi.
- [ ] RTL Arab/Ibrani dan pemotongan frasa CJK diperiksa.
- [ ] ContentGuard versi bahasa dan sidik jari setiap versi tercatat.
