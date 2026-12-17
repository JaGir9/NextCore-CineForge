# Delivery dan Platform

Delivery adalah tahap mengubah master film menjadi file yang benar-benar siap ditonton, diarsipkan, dan diunggah. Ketentuan platform dapat berubah; periksa ketentuan terbaru sebelum rilis penting.

## 1. Paket master

Simpan paket berikut:

- master video kualitas tertinggi;
- mezzanine/archive master bila ruang memungkinkan;
- stem dialog, ambience, musik, dan SFX;
- subtitle terpisah;
- thumbnail/poster;
- storyboard dan continuity ledger final;
- laporan QC final;
- daftar lisensi aset, musik, font, dan backend;
- ledger sidik jari konten, ledger sumber/hak, izin, dan laporan ContentGuard;
- checksum file master;
- catatan versi dan tanggal render.

Jangan hanya menyimpan file unggahan terkompresi. Turunan platform dapat dibuat ulang dari master, tetapi kualitas yang hilang dari file terkompresi tidak dapat dikembalikan.

## 2. Penamaan file

Gunakan pola yang konsisten, misalnya:

```text
NextCore-CineForge_<judul>_<rasio>_<resolusi>_<fps>fps_v<versi>.mp4
NextCore-CineForge_<judul>_subtitle-id_v<versi>.srt
NextCore-CineForge_<judul>_qc-report_v<versi>.md
```

Hindari nama generik seperti `final-final2.mp4`. Versi master yang sudah diserahkan tidak ditimpa diam-diam.

## 3. Profil umum

| Tujuan | Rasio umum | Catatan |
|---|---|---|
| Film/YouTube landscape | 16:9 | Prioritaskan master tertinggi yang tersedia |
| Shorts/Reels/TikTok | 9:16 | Periksa area aman UI dan subtitle |
| Feed persegi | 1:1 | Komposisi ulang, jangan sekadar crop tengah |
| Feed portrait | 4:5 | Cocok untuk pratinjau dan iklan tertentu |
| Arsip | Rasio master | Kualitas tertinggi dan metadata lengkap |

Crop vertikal dari landscape harus memeriksa wajah, tangan, properti, dan subtitle. Bila subjek penting keluar frame, buat reframing per shot.

## 4. Encode turunan

- Gunakan CFR.
- Pertahankan color metadata yang benar.
- Audio mengikuti sample rate dan channel target.
- Bitrate cukup untuk gerakan cepat, hujan, partikel, dan detail garis.
- Jangan upscale kecil menjadi resolusi besar lalu mengklaim kualitas asli meningkat.
- Periksa hasil encode, bukan hanya master sebelum kompresi.
- Simpan pengaturan encode dalam delivery checklist.

## 5. Loudness dan subtitle

- Target loudness mengikuti platform; patokan awal YouTube sekitar
  -14 LUFS integrated dan true peak maksimal -1 dBTP, diverifikasi ulang
  saat delivery.
- Musik mengikuti peta cue per adegan; volume di bawah narasi/dialog dan
  naik bertahap di jeda/penutup.
- True peak menyisakan headroom untuk encode ulang platform.
- Sediakan subtitle terpisah bila memungkinkan.
- Versi burned-in dibuat untuk platform yang tidak menampilkan subtitle dengan baik.
- Periksa subtitle pada ukuran ponsel dan area UI platform.

## 6. Metadata dan publikasi

Siapkan:

- judul;
- deskripsi;
- thumbnail;
- bahasa dan subtitle;
- kredit kreator/aset bila diwajibkan;
- peringatan konten bila relevan;
- penetapan audiens, termasuk made for kids bila sesuai;
- pengungkapan AI realistis bila konten tampak seperti kejadian/orang nyata;
- pernyataan sponsor, endorsement, produk gratis, dan afiliasi;
- lisensi musik dan aset serta atribusi yang diwajibkan;
- jadwal dan wilayah distribusi.

Jangan memakai judul, thumbnail, musik, atau klaim yang menyesatkan. Kredit atribusi mengikuti lisensi sumber yang benar-benar dipakai.

## 7. Pemeriksaan sebelum unggah

- Tonton file turunan dari awal sampai akhir.
- Periksa awal dan akhir tidak terpotong.
- Periksa subtitle dan area aman.
- Dengarkan dialog pada speaker ponsel.
- Pastikan thumbnail tidak menjanjikan adegan yang tidak ada.
- Jalankan audit ContentGuard pada video dan channel: anti-templat,
  reused, nilai tambah, hak, keselamatan audiens, kelayakan pengiklan,
  spam/clickbait, AI realistis, dan sponsor.
- Periksa skala tokoh antar-klip dan volume musik terhadap narasi/dialog.
- Pastikan file yang diunggah adalah versi yang disetujui.
- Simpan tautan/ID publikasi setelah unggah.
- Catat masalah platform seperti kompresi, copyright claim, atau subtitle hilang.

## 8. Arsip dan pemulihan

- Simpan master dan proyek di lebih dari satu lokasi untuk karya penting.
- Checksum dipakai memastikan salinan tidak rusak.
- Catat backend, model, tanggal generate, dan parameter penting.
- Simpan take terpilih dan keyframe, bukan hanya hasil akhir.
- Dokumentasikan cara render ulang turunan dari master.
