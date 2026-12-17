# Stitching dan Editing

Modul ini mengatur penyambungan shot, segment, dan scene agar hasil akhir terasa sebagai satu film, bukan kumpulan klip. Prinsip utamanya: **kontinuitas dirancang sebelum generate; editing memilih dan menyelaraskan, bukan menambal identitas yang sudah rusak.**

## 1. Istilah produksi

- **Scene**: kesatuan lokasi, waktu, dan keadaan cerita.
- **Shot/cut**: satu sudut kamera dengan fungsi visual tertentu.
- **Segment generate**: satu hasil generate dari backend; dapat berisi satu atau beberapa shot.
- **Take**: versi hasil generate untuk shot/segment yang sama.
- **Handle**: materi ekstra di awal/akhir klip untuk memilih titik potong.
- **Mezzanine**: file perantara berkualitas tinggi dengan parameter seragam sebelum edit final.
- **EDL**: daftar keputusan edit berisi urutan klip, in/out point, transisi, audio, dan subtitle.

Jangan menyamakan scene dengan segment. Scene dapat terdiri dari banyak segment; segment dapat memuat beberapa cut. Continuity ledger bekerja pada scene dan shot, sedangkan batas durasi backend bekerja pada segment.

## 2. Kontrak sambungan

Setiap shot wajib memiliki:

1. `entry_state`: posisi, pose, arah pandang, pakaian, properti, cahaya, dan emosi saat shot mulai.
2. `action`: perubahan yang benar-benar terjadi.
3. `exit_state`: keadaan akhir yang dapat diverifikasi dari frame terakhir.
4. `transition_intent`: hubungan ke shot/scene berikutnya.
5. `audio_bridge`: dialog, ambience, musik, atau efek yang menjembatani cut.

Untuk sambungan langsung, `exit_state` shot N harus sama dengan `entry_state` shot N+1. Bila berbeda, perbedaan itu harus merupakan perubahan cerita yang disengaja dan dicatat di ledger.

## 3. Memilih transisi berdasarkan hubungan scene

| Hubungan | Transisi utama | Syarat |
|---|---|---|
| Gerakan berlanjut, kamera sama | Hard cut / match-cut | Frame bersama atau pose/gerakan yang benar-benar menyambung |
| Ganti sudut dalam scene sama | Hard cut | Eyeline, arah layar, posisi, dan cahaya konsisten |
| Dialog shot–reverse-shot | Hard cut | Sumbu 180 derajat dan arah pandang berlawanan secara logis |
| Lompatan waktu kecil | Hard cut, J-cut, atau L-cut | Perubahan keadaan terbaca dari visual/audio |
| Pindah lokasi/waktu besar | Dissolve, fade, wipe termotivasi | Transisi membantu orientasi penonton |
| Montase | Hard cut mengikuti beat | Ritme dan fungsi tiap shot jelas |
| Mimpi, ingatan, dunia batin | Dissolve/efek gaya terkontrol | Aturan visual dibedakan dari realitas |
| Dampak aksi | Hard cut pada impact frame | Gerakan sebelum/sesudah cut saling melengkapi |

Crossfade bukan alat menyembunyikan wajah berubah. Crossfade pada dua wajah berbeda menimbulkan ghosting dan tetap gagal QC. Gunakan crossfade hanya bila hubungan scene memang membutuhkannya.

## 4. Keyframe bersama dan match-cut

Untuk dua shot yang menyambung langsung:

- Buat keyframe `K` sebagai frame akhir shot N sekaligus frame awal shot N+1.
- Gunakan file yang sama, bukan dua gambar yang “mirip”.
- Kirim character sheet sebelum keyframe bila backend memakai urutan referensi.
- Kunci rasio aspek semua referensi sejak awal.
- Setelah generate, bandingkan frame akhir N dan frame awal N+1 berdampingan.
- Bila frame bersama terduplikasi terlalu lama, buang satu frame duplikat atau geser in-point shot berikutnya.

Match-cut tidak harus berarti gambar identik bila sudut kamera berubah. Pada perubahan sudut, yang dicocokkan adalah pose, arah gerakan, eyeline, posisi properti, dan fase aksi.

## 5. Handle dan titik potong

Bila backend mendukung, generate handle sekitar 0,5–1 detik di awal dan akhir segment. Handle memberi ruang untuk:

- membuang frame awal yang belum stabil;
- memilih fase gerakan terbaik;
- menghindari frame duplikat;
- membuat J-cut/L-cut;
- menyelaraskan dialog dan ambience;
- memotong sebelum morphing mulai terlihat.

Titik potong yang baik biasanya berada pada:

- awal gerakan yang jelas;
- kedipan atau perubahan eyeline;
- impact frame;
- objek melewati kamera;
- akhir kalimat atau napas dialog;
- beat musik;
- perubahan fokus yang termotivasi.

Hindari memotong di tengah gerakan tangan/properti bila fase gerakannya tidak dapat dicocokkan.

## 6. Normalisasi mezzanine

Sebelum stitching, ubah semua klip terpilih ke standar perantara yang sama. Contoh profil proyek harus ditetapkan sekali, misalnya:

- resolusi mengikuti master proyek;
- constant frame rate (CFR), bukan variable frame rate;
- timebase seragam;
- sample aspect ratio 1:1;
- pixel format seragam;
- color primaries, transfer, matrix, dan range dinyatakan eksplisit;
- timestamp mulai dari nol;
- durasi dihitung dalam frame;
- audio 48 kHz, channel layout seragam;
- codec perantara berkualitas tinggi atau H.264/H.265 dengan bitrate tinggi/CRF rendah.

Jangan melakukan banyak encode lossy berurutan. Simpan hasil generate asli, buat mezzanine sekali, edit dari mezzanine, lalu encode master final sekali.

### Keputusan concat

- **Stream copy** hanya bila codec, resolusi, fps, timebase, pixel format, color metadata, sample rate, channel layout, dan struktur stream benar-benar sama.
- **Concat filter + re-encode** bila parameter berbeda, perlu trim presisi frame, transisi, overlay subtitle, atau penyesuaian audio.
- **Xfade/acrossfade** hanya setelah semua input dinormalisasi ke resolusi, pixel format, CFR, dan timebase yang sama.
- Jangan memaksa concat bila durasi audio dan video dalam segment berbeda tanpa keputusan sinkronisasi yang dicatat.

## 7. Urutan kerja editing

1. Kunci daftar take yang lulus QC klip.
2. Buat mezzanine untuk take terpilih.
3. Susun rough cut berdasarkan EDL.
4. Periksa semua boundary frame.
5. Rapikan ritme dan durasi shot.
6. Tambahkan transisi hanya sesuai hubungan scene.
7. Susun stem dialog, ambience, musik, dan SFX.
8. Tambahkan subtitle setelah picture lock.
9. Lakukan color matching antarshot.
10. Render master dan turunan platform.
11. Jalankan QC sequence dan QC final.

Picture lock berarti urutan dan durasi gambar tidak lagi berubah. Subtitle, mix final, dan color grade final dilakukan setelah picture lock agar tidak mengulang pekerjaan.

## 8. Ritme dan durasi

- Shot dipertahankan selama informasi, emosi, atau gerakan pentingnya masih berkembang.
- Shot yang hanya “terlihat bagus” tanpa fungsi cerita harus dipersingkat atau dihapus.
- Dialog membutuhkan ruang napas; jangan memotong tepat pada akhir kata bila emosi belum selesai.
- Aksi cepat dapat memakai cut pendek, tetapi geografi ruang harus tetap terbaca.
- Scene tenang dapat memakai shot lebih panjang bila perubahan ekspresi atau atmosfer menjadi isi shot.
- Periksa apakah semua shot memiliki durasi yang sama secara tidak sengaja; ritme datar sering menandakan storyboard belum disutradarai.

## 9. Color matching antarshot

Samakan secara berurutan:

1. exposure;
2. white balance/temperatur warna;
3. kontras dan black point;
4. saturasi;
5. warna kulit/wajah karakter;
6. warna pakaian dan properti kunci;
7. grain/sharpening.

Jangan menutupi perubahan identitas dengan color grade. Bila wajah, rambut, atau pakaian berubah bentuk, klip kembali ke QC dan repair, bukan sekadar digrade.

## 10. Verifikasi setelah stitching

Untuk setiap sambungan, simpan dan periksa:

- frame terakhir sebelum cut;
- frame pertama sesudah cut;
- frame sekitar 0,5 detik sebelum dan sesudah cut;
- waveform audio di sekitar cut;
- subtitle yang melintasi cut;
- durasi segment dalam frame.

Hasil akhir harus ditonton penuh tanpa berhenti, lalu sambungan yang bermasalah diperiksa lambat. Laporan QC mencatat timestamp, shot, masalah, tingkat keparahan, dan keputusan: terima, trim, ganti take, repair, atau generate ulang.

## Memotong mengikuti timeline suara

Pada Audio-First Natural Sync, timeline dialog adalah patokan editing.
Handle 0,5–1 detik dipotong pada jeda, napas, kedipan, gerakan, perubahan
ekspresi, SFX, atau beat musik. Jangan memotong di tengah kata. Klip terlalu
panjang dibuang handle/bagian diamnya; klip terlalu pendek ditambah reaksi,
insert, shot lebar, atau jeda visual termotivasi. J-cut, L-cut, dan voice
bridge dipakai agar suara dan gambar terasa menyambung natural.
