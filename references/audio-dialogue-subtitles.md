# Audio, Dialog, dan Subtitle

Audio diperlakukan sebagai lapisan produksi tersendiri. Jangan mengandalkan audio bawaan klip tanpa memeriksa dialog, ambience, musik, dan kesinambungan antar-cut.

## 1. Stem audio

Pisahkan proyek menjadi stem berikut:

- `dialogue`: dialog karakter dan voice-over;
- `ambience`: room tone, hujan, angin, keramaian, dan latar lokasi;
- `music`: musik utama dan variasi;
- `sfx`: langkah, pukulan, pintu, energi, dan efek khusus;
- `clip_audio`: audio asli hasil generate yang masih layak dipakai.

Stem memungkinkan dialog diganti tanpa merusak musik, ambience dijembatani antar-cut, dan loudness final dikontrol.

## 2. Dialog dan voice-over

Untuk setiap baris dialog catat:

- ID baris dan pembicara;
- teks final;
- emosi dan intensitas;
- waktu mulai/akhir target;
- shot yang menampungnya;
- apakah bibir terlihat;
- kebutuhan J-cut/L-cut;
- file rekaman/TTS dan versi terpilih.

Aturan praktis:

- Satu baris dialog utama per shot lebih mudah dikontrol.
- Beri ruang napas sebelum dan sesudah kalimat penting.
- Jangan memaksa dialog panjang ke shot pendek.
- Bila bibir terlihat jelas, prioritaskan sinkronisasi suku kata dan jeda.
- Bila lip-sync tidak stabil, gunakan shot pendengar, over-shoulder, wide shot, atau voice-over yang termotivasi.
- Nama, istilah, dan pengucapan Bahasa Indonesia harus konsisten antar-scene.
- Suara karakter yang sama memakai referensi suara, kecepatan, dan rentang emosi yang sama.

Voice cloning hanya dipakai untuk suara yang pemiliknya memberi izin. Simpan catatan izin dan sumber suara dalam proyek.

## 3. Ambience dan kesinambungan ruang

- Setiap lokasi memiliki ambience dasar.
- Ambience tidak boleh berhenti mendadak pada hard cut dalam scene yang sama.
- Gunakan room tone untuk menjembatani dialog dari take berbeda.
- Perubahan lokasi dapat ditandai dengan ambience baru melalui J-cut.
- Hujan, angin, dan keramaian harus konsisten dengan visual.
- Efek yang terdengar harus memiliki sumber visual atau alasan off-screen yang jelas.

## 4. Musik dan SFX

Musik disesuaikan di tiga tahap:

1. **Sebelum pembuatan video:** tentukan fungsi, suasana, tempo, energi,
   instrumen, titik aksen, dan kebutuhan kejelasan dialog/narasi. Untuk video
   menyanyi, menari, atau lip-sync, musik dikunci lebih dulu agar bibir dan
   gerakan tubuh mengikuti lagu/ketukan.
2. **Per adegan:** atur emosi, intensitas, jeda, dan aksen. Utamakan satu
   tema utama dengan variasi intensitas/instrumentasi, bukan mengganti lagu
   total setiap klip tanpa alasan cerita.
3. **Saat penggabungan/editing:** potong pada beat/frasa, crossfade antar-klip,
   ducking di bawah dialog/narasi, sinkronisasi SFX, penyamaan volume, dan
   akhir musik yang selesai bersama video.

Gunakan [peta musik per adegan](../templates/music-cue-sheet.md) untuk
mencatat suasana, tempo, intensitas, titik aksen, jeda, ducking, SFX, sumber,
dan lisensi setiap cue.

Contoh edukasi anak: pembuka ceria ringan; saat menebak musik mengecil atau
berhenti sebentar; telur terbuka dengan bunyi pop dan aksen kecil; warna
disebutkan dengan melodi naik; penutup kembali ke tema utama lebih meriah.

Contoh drama: penghinaan dengan musik rendah/tegang; tokoh penting masuk
dengan jeda; identitas terungkap dengan aksen kuat; cliffhanger dengan musik
naik lalu dipotong secara disengaja.

Aturan lain:

- Musik dipilih berdasarkan fungsi emosi dan ritme, bukan sekadar mengisi
  kekosongan.
- Potong atau crossfade musik pada beat/frasa.
- Turunkan musik saat dialog penting melalui ducking manual atau sidechain.
- SFX dampak harus sinkron dengan impact frame.
- Jangan menumpuk musik, ambience keras, dan dialog pada frekuensi yang sama.
- Catat lisensi musik/SFX, sumber, tanggal perolehan, dan batas penggunaan.
- Audio bawaan hasil generate jangan dipakai apa adanya tanpa audit: musik,
  ambience, dan volume antar-klip dapat berbeda serta haknya belum tentu
  jelas. Utamakan visual digabung dulu, lalu narasi, musik orisinal/berlisensi,
  ambience, dan SFX disusun sebagai stem terpisah.

Musik hasil generate tetap perlu dicatat backend, prompt/parameter penting,
syarat penggunaan komersial, dan apakah musik menjadi fokus utama yang
memerlukan pengungkapan AI menurut platform.

### Volume musik terhadap narasi/dialog

Dialog/narasi adalah acuan 100%. Persentase berikut adalah titik awal
amplitudo di editor, bukan persentase keras yang dirasakan telinga:

| Lapisan | Saat ada narasi/dialog | Saat tidak ada narasi/dialog |
|---|---:|---:|
| Musik sederhana tanpa lirik | 15–22% | 25–40% |
| Musik ramai atau berlirik | 10–15% | 20–35% |
| Ambience | 3–8% | 8–15% |
| SFX kecil | 10–20% | 15–30% |
| Aksen penting singkat | 20–35% | 30–45% |

Untuk edukasi anak dengan musik instrumental ceria, mulai sekitar 16–20%
selama narasi, lalu naikkan di jeda dan penutup. Angka 16% bukan berarti
musik terdengar hanya 16% sekeras narasi; itu penurunan amplitudo sekitar
16 dB dan melodi/ritmenya biasanya tetap jelas sebagai latar.

Persentase tidak boleh dipakai membabi buta. Bila musik sumber sudah pelan,
menerapkan 16% lagi dapat membuatnya kekecilan. Bila musik sumber sangat
keras/ramai, 20% dapat tetap menutupi kata. Nilai hasil akhirnya dengan
telinga dan meter:

- bila musik dimatikan lalu suasana hampir tidak berubah, musik kekecilan;
- bila penonton harus berkonsentrasi menangkap kata, musik kebesaran;
- yang benar: musik terasa hadir, kata langsung jelas di speaker ponsel
  pada volume rendah.

Perubahan volume harus bertahap: musik turun sesaat sebelum narasi mulai,
stabil selama narasi, lalu naik perlahan setelah narasi selesai. Hindari
pumping ducking yang terdengar naik-turun setiap kata.

## 5. Mixing

Urutan kerja yang disarankan:

1. Bersihkan dialog dan samakan level antar-take.
2. Susun ambience sebagai fondasi ruang.
3. Tambahkan SFX yang terhubung ke aksi.
4. Tambahkan musik dan ducking.
5. Periksa mono compatibility bila target membutuhkannya.
6. Ukur loudness dan true peak.
7. Render master audio dan stem arsip.

Dialog adalah prioritas utama pada film naratif. Musik yang bagus tidak boleh membuat kata-kata sulit dipahami.

## 6. Loudnorm dua tahap

Untuk master final:

1. Ukur integrated loudness, loudness range, true peak, dan threshold.
2. Terapkan normalisasi linear bila memungkinkan.
3. Bila target memaksa limiter bekerja terlalu keras, perbaiki mix terlebih dahulu.
4. Ukur ulang file hasil render, bukan hanya timeline.
5. Catat target platform dalam delivery checklist.

Target loudness mengikuti platform tujuan. Jangan memakai satu angka untuk
semua distribusi tanpa memeriksa ketentuan terbaru platform. Sebagai patokan
awal master YouTube, gunakan sekitar **-14 LUFS integrated** dan true peak
maksimal **-1 dBTP**, lalu verifikasi ketentuan platform saat delivery.
Master -16 LUFS aman dari clipping tetapi dapat terdengar sedikit lebih
pelan; naikkan keseluruhan mix sekitar 2 dB hanya setelah keseimbangan
narasi-musik benar, bukan dengan menaikkan musik saja. True peak harus
menyisakan headroom agar encode turunan tidak clipping.

## 7. Subtitle

Subtitle dibuat setelah picture lock.

### Aturan keterbacaan

- Maksimal dua baris per cue kecuali format proyek menentukan lain.
- Pecah baris pada frasa alami, bukan di tengah nama/istilah penting.
- Durasi cue cukup untuk dibaca tanpa terburu-buru.
- Hindari subtitle yang hanya berkedip sangat singkat.
- Gunakan tanda baca untuk menunjukkan jeda dan interupsi.
- Bedakan pembicara hanya bila konteks visual tidak cukup.
- Jangan menutupi wajah, tangan penting, atau teks dalam gambar.
- Periksa area aman untuk rasio vertikal dan UI platform.

### Sinkronisasi

- Cue mulai dekat dengan awal ucapan.
- Cue berakhir setelah ucapan selesai, dengan sedikit ruang baca.
- Bila dialog melintasi cut, subtitle dapat bertahan selama masih terbaca dan tidak membingungkan.
- Periksa nama karakter, istilah kultivasi, angka, dan ejaan Bahasa Indonesia.
- Simpan file subtitle terpisah selain versi burned-in bila platform mendukung.

## 8. QC audio

Periksa:

- dialog dapat dipahami pada speaker kecil dan headphone;
- tidak ada clipping, noise mendadak, atau perubahan room tone;
- lip-sync dan impact SFX sinkron;
- musik tidak menutupi dialog;
- ambience konsisten dengan lokasi;
- silence yang disengaja terasa sebagai jeda, bukan file rusak;
- loudness antar-scene tidak melompat;
- subtitle sinkron dan terbaca;
- stem dan master memiliki durasi yang sama dengan picture lock.

Masalah audio dicatat dengan kode failure dan timestamp dalam laporan QC.

## Audio-First Natural Sync

Untuk narator, dialog karakter, nyanyian, dan lip-sync, ikuti
[Audio-First Natural Sync](audio-first-natural-sync.md): Voice Bible tiap
karakter dikunci, voice-over dibuat per karakter/per baris sebelum video,
timing dialog menjadi patokan storyboard dan segment, handle dipotong
mengikuti suara, dan QC memeriksa intonasi, ekspresi, serta gerakan bibir.
Jangan mengandalkan audio bawaan generate sebagai dialog utama.

## Multi-bahasa, RTL, dan CJK

Subtitle dan teks layar dibuat per versi bahasa mengikuti ucapan versi
itu. Arab dan Ibrani dirender kanan-ke-kiri (RTL) dengan font yang
mendukung aksaranya; urutan angka, nama Latin, dan tanda baca campuran
diperiksa agar tidak terbalik visual. Jepang, Mandarin, dan Korea
dipotong per frasa makna dengan batas karakter per baris lebih pendek.
Nama dan istilah mengikuti kamus pengucapan versi bahasa itu, bukan ejaan
bahasa sumber. Routing lengkapnya ada di
[Multi-Bahasa Natural Otomatis](multi-language-natural.md).
