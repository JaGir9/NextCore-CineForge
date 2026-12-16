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

- Musik dipilih berdasarkan fungsi emosi dan ritme, bukan sekadar mengisi kekosongan.
- Potong atau crossfade musik pada beat/frasa.
- Turunkan musik saat dialog penting melalui ducking manual atau sidechain.
- SFX dampak harus sinkron dengan impact frame.
- Jangan menumpuk musik, ambience keras, dan dialog pada frekuensi yang sama.
- Catat lisensi musik/SFX, sumber, tanggal perolehan, dan batas penggunaan.

Musik hasil generate tetap perlu dicatat backend, prompt/parameter penting, dan syarat penggunaan yang berlaku saat dibuat.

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

Target loudness mengikuti platform tujuan. Jangan memakai satu angka untuk semua distribusi tanpa memeriksa ketentuan terbaru platform. True peak harus menyisakan headroom agar encode turunan tidak clipping.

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
